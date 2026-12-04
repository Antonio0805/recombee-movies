

[Verifică vizualizările lui demo_user în Recombee Admin](https://admin.recombee.com/databases/univ-poli-dev/users?entityInteractions=true&selectedEntityId=demo_user). Linkul se deschide din contul de profesor care are acces la baza de dezvoltare.
# Laboratorul 6 · Recomandări de filme


Generatorul pregătește 125 de vizualizări. Utilizatorii user_001–user_020 vizualizează câte șase filme, iar demo_user cinci filme SF. ID-urile provin din intersecția catalogului Recombee cu datasetul TMDB de la laboratorul 3.


Cu mediul virtual activ și fișierul .env configurat, rulează din rădăcina repository-ului:


```bash
python -m pip install -r requirements.txt
python lab06/recombee_interactions.py --dry-run
python lab06/recombee_interactions.py
```


Scriptul citește istoricul și trimite vizualizările lipsă prin AddDetailView cu cascade_create=True în loturi de maximum 50. RecommendItemsToUser solicită cinci filme pentru demo_user cu return_properties=True. Răspunsul se afișează în consolă și se salvează în lab06/rezultate.json. În Admin UI → Users, istoricul lui demo_user permite verificarea celor cinci vizualizări.

## Rezultate obținute la 4 decembrie 2026

Rularea a înregistrat 125 de vizualizări noi pentru 21 de utilizatori, în trei loturi de 50, 50 și 25. În Recombee Admin, baza de dezvoltare afișează 21 de utilizatori. Istoricul lui `demo_user` confirmă cinci interacțiuni **Detail View**, pentru ID-urile `199`, `29146`, `84329`, `9304` și `188927`.

| Poziție | ID TMDB | Film recomandat | Nota din catalog |
| --- | --- | --- | --- |
| 1 | 54138 | Star Trek Into Darkness | 7,4 |
| 2 | 13475 | Star Trek | 7,4 |
| 3 | 201 | Star Trek: Nemesis | 6,1 |
| 4 | 200 | Star Trek: Insurrection | 6,3 |
| 5 | 193 | Star Trek: Generations | 6,4 |
