Similaritatea produselor folosind Cosine Similarity

Proiectul calculeaza similaritatea dintre produsele Tesco pe baza descrierilor acestora, iar datasetul contine 266 de produse in format JSON.

- Preprocesarea datelor

Am extras textul din descrierile HTML folosind BeautifulSoup. Am eliminat descrierile cu mai putin de 10 cuvinte. Am eliminat descrierile duplicate. Dupa preprocesare au ramas 181 de produse.

- Metoda folosita

Am folosit TF-IDF pentru transformarea descrierilor in vectori numerici, apoi Cosine Similarity pentru calcularea similaritatii dintre produse. Rezultatele sunt salvate in fisierul similarity_matrix.csv, sub forma unei matrice de 181 x 181.

- Rezultate

Cele mai similare perechi de produse identificate sunt: 
Illooms Air Filled Dino - Illooms Air Filled Unicorn: 0.9979
Dragon Universal All Purpose Filler 330G - Dragon Universal All Purpose Filler 1.5 Kilograms: 0.9915
Blue Balloon Arch 60 Balloons - Pink Balloon Arch 60 Balloons: 0.9901
Tesco Pink Balloons 15Pk - Tesco Blue Balloons 15Pk: 0.9861
20 Copper Wire Lights - Led Bottle Lights: 0.9854

Un exemplu relevant este perechea Dragon Universal All Purpose Filler 330G si Dragon Universal All Purpose Filler 1.5 Kilograms, cu un scor de similaritate de 0.9915. Produsele au descrieri foarte asemanatoare, fiind variante ale aceluiasi produs, dar cu gramaje diferite.
