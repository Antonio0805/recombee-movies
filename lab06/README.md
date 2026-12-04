# Laboratorul 6 · Recomandări de filme

Generatorul pregătește 125 de vizualizări. Utilizatorii user_001–user_020 vizualizează câte șase filme, iar demo_user cinci filme SF. ID-urile provin din intersecția catalogului Recombee cu datasetul TMDB de la laboratorul 3.

Cu mediul virtual activ și fișierul .env configurat, rulează din rădăcina repository-ului:

```bash
python -m pip install -r requirements.txt
python lab06/recombee_interactions.py --dry-run
python lab06/recombee_interactions.py
```

Scriptul citește istoricul și trimite vizualizările lipsă prin AddDetailView cu cascade_create=True în loturi de maximum 50. RecommendItemsToUser solicită cinci filme pentru demo_user cu return_properties=True. Răspunsul se afișează în consolă și se salvează în lab06/rezultate.json. În Admin UI → Users, istoricul lui demo_user permite verificarea celor cinci vizualizări.
