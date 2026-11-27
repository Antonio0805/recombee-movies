Sisteme de Recomandare | Laboratorul 05
Recomandări content-based pentru filme

Rezultat
Pentru Toy Story, filmul cu cel mai mare scor dintre celelalte 4.802 titluri
este Toy Story 3. Similaritatea cosinus a rezumatelor este 0,513972.
În primul film, Woody și Buzz trebuie să se întoarcă la Andy. În al treilea,
Andy pleacă la facultate, iar jucăriile încearcă să ajungă din nou acasă.
Numele Woody, Buzz și Andy și termenul „toys” apar în ambele rezumate.
Titlurile filmelor nu intră în calcul.

Setul de date
Am folosit tmdb_5000_movies.csv, catalogul cu 4.803 filme din laboratoarele
2 și 3. Coloana overview conține rezumatul în engleză. Există 4.799 de
rezumate completate. Am păstrat toate filmele în ordinea originală pentru
ca rezultatele să poată fi asociate cu ID-urile TMDb din catalogul Recombee.
Sursa: https://www.kaggle.com/datasets/akshaydattatraykhare/movies-dataset

Metoda
Am adaptat tutorialul „Document Similarity Using Cosine Similarity” de
Sandani Fernando. Scriptul elimină marcajele HTML, convertește textul la
litere mici, extrage cuvintele cu minimum două litere și elimină cuvintele
uzuale din engleză. TfidfVectorizer calculează ponderile pe întregul catalog.
cosine_similarity compară vectorii pentru toate perechile de filme.
La recomandare este exclusă comparația filmului cu el însuși.

Matricea
matrice_similaritate.npz conține matricea simetrică de 4.803 × 4.803
scoruri, în format rar CSR. Pozițiile nestocate au valoarea zero.
index_filme.csv asociază fiecare rând și coloană cu ID-ul TMDb și titlul.
Indicii pornesc de la 0. Pe diagonală, un film cu rezumat are scorul 1.
Cele patru filme fără rezumat au vector nul, iar biblioteca întoarce 0
pentru comparațiile lor. Pentru ele nu se poate deduce o recomandare din text.

Rulare
Din rădăcina repository-ului clonat local, rulați:
    cd lab05
    python3 -m pip install scikit-learn scipy
    python3 laborator05.py
Scriptul regenerează matricea, indexul și fișierul rezultate.txt, care conține
primele cinci recomandări pentru Toy Story, în ordinea descrescătoare a scorului.

Pentru a citi direct scorul din matricea livrată, rulați în Python:
    from scipy.sparse import load_npz
    matrice = load_npz("matrice_similaritate.npz")
    print(round(matrice[1541, 42], 6))  # Toy Story și Toy Story 3
