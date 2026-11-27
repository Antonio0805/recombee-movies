"""Recomandări pe baza rezumatelor filmelor din catalogul TMDb."""
import csv
import re
from html import unescape
from pathlib import Path

from scipy.sparse import save_npz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

FOLDER = Path(__file__).resolve().parent


def main():
    with (FOLDER.parent / "archive-3" / "tmdb_5000_movies.csv").open(encoding="utf-8", newline="") as f:
        filme = list(csv.DictReader(f))

    texte = [re.sub(r"<[^>]+>", " ", unescape(film["overview"])) for film in filme]
    vectorizator = TfidfVectorizer(lowercase=True, stop_words="english",
                                   token_pattern=r"(?u)\b[^\W\d_]{2,}\b")
    vectori = vectorizator.fit_transform(texte)
    scoruri = cosine_similarity(vectori, dense_output=False).tocsr()
    save_npz(FOLDER / "matrice_similaritate.npz", scoruri.astype("float32"))

    with (FOLDER / "index_filme.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["index", "id_tmdb", "titlu", "are_vector_textual"])
        for i, film in enumerate(filme):
            writer.writerow([i, film["id"], film["title"], int(vectori.indptr[i+1] > vectori.indptr[i])])

    # Exemplu: recomandarea cu scorul maxim pentru Toy Story (ID TMDb 862).
    i = next(i for i, film in enumerate(filme) if film["id"] == "862")
    rand = scoruri.getrow(i).toarray().ravel()
    rand[i] = -1
    top = (-rand).argsort(kind="stable")[:5]
    linii = [
        f"Cele mai apropiate 5 filme de {filme[i]['title']}",
        f"Similaritate cosinus între rezumate, calculată cu TF-IDF pe {len(filme)} filme.",
        "",
    ]
    for loc, j in enumerate(top, start=1):
        scor = f"{rand[j]:.6f}".replace(".", ",")
        linii.append(f"{loc}. {filme[j]['title']} — {scor}")
    (FOLDER / "rezultate.txt").write_text("\n".join(linii) + "\n", encoding="utf-8")
    j = top[0]
    print(f"{filme[i]['title']} -> {filme[j]['title']}: {rand[j]:.6f}")


if __name__ == "__main__":
    main()
