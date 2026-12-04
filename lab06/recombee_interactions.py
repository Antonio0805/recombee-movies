"""Laboratorul 6. Vizualizări și recomandări pentru catalogul TMDB."""
import argparse
import csv
import json
import os
import random
from pathlib import Path

from dotenv import load_dotenv
from recombee_api_client.api_client import RecombeeClient, Region
from recombee_api_client.api_requests import (
    AddDetailView, Batch, ListItems, ListUserDetailViews, RecommendItemsToUser,
)

HERE = Path(__file__).resolve().parent
DEMO = "demo_user"


def generate(movies):
    rng = random.Random(6)
    genres = ["Science Fiction", "Comedy", "Adventure", "Drama", "Animation"]
    plan = {}
    users = [f"user_{i:03d}" for i in range(1, 21)] + [DEMO]
    for index, user in enumerate(users):
        genre = genres[index % len(genres)]
        pool = [item for item, row in movies.items()
                if genre in {g["name"] for g in json.loads(row["genres"])}]
        plan[user] = rng.sample(sorted(pool), 5 if user == DEMO else 6)
    return plan


def run(root, dry_run):
    with (root / "archive-3/tmdb_5000_movies.csv").open(encoding="utf-8-sig") as file:
        movies = {row["id"]: row for row in csv.DictReader(file)}
    if dry_run:
        plan = generate(movies)
        print(f"{len(movies)} filme CSV, {len(plan)} utilizatori, "
              f"{sum(map(len, plan.values()))} vizualizări planificate.")
        return

    load_dotenv(root / ".env")
    region = Region[os.environ["RECOMBEE_REGION"].strip().upper().replace("-", "_")]
    client = RecombeeClient(os.environ["RECOMBEE_DATABASE_ID"],
                            os.environ["RECOMBEE_PRIVATE_TOKEN"], region=region)
    catalog = set()
    offset = 0
    while True:
        page = client.send(ListItems(count=1000, offset=offset))
        catalog.update(page)
        if len(page) < 1000:
            break
        offset += len(page)
    plan = generate({item: row for item, row in movies.items() if item in catalog})
    histories = client.send(Batch([ListUserDetailViews(user) for user in plan]))
    if len(histories) != len(plan):
        raise RuntimeError("Istoricul primit este incomplet.")
    requests = []
    for (user, items), history in zip(plan.items(), histories):
        if history["code"] == 404:
            seen = set()
        elif history["code"] == 200:
            seen = {view["itemId"] for view in history["json"]}
        else:
            raise RuntimeError(f"Istoricul pentru {user}: HTTP {history['code']}")
        requests.extend(AddDetailView(user, item, cascade_create=True)
                        for item in items if item not in seen)
    for start in range(0, len(requests), 50):
        chunk = requests[start:start + 50]
        result = client.send(Batch(chunk))
        if len(result) != len(chunk) or any(not 200 <= r["code"] < 300 for r in result):
            raise RuntimeError(f"Lot incomplet la poziția {start}. Reia rularea.")
    response = client.send(RecommendItemsToUser(DEMO, 5, return_properties=True))
    if not response["recomms"]:
        raise RuntimeError("Recombee a returnat o listă goală. Reia rularea.")
    report = {"utilizatori": len(plan), "perechi": sum(map(len, plan.values())),
              "vizualizari_noi": len(requests), "demo_user": plan[DEMO],
              "raspuns_recombee": response}
    result = json.dumps(report, ensure_ascii=False, indent=2)
    print(result)
    (HERE / "rezultate.json").write_text(result + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parent,
                        help="Folderul proiectului cu archive-3 și .env")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    run(args.root, args.dry_run)
