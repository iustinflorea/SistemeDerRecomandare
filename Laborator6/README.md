## Lab 06 

### 1. Dataset
Pentru acest laborator a fost utilizat dataset-ul `AdidasVsNike.csv`, folosit si in laboratorul 3.

- Numar total de produse: 3268
- Numar de ID-uri unice: 3179
- Coloana utilizata pentru identificarea produselor: `Product ID`

### 2. Generarea utilizatorilor si interactiunilor
Au fost generati 20 de utilizatori sintetici (`user_001` - `user_020`) si un utilizator demonstrativ (`demo_user`).
Au fost generate si trimise 153 de interactiuni de tip `AddDetailView`:

Interactiunile au fost trimise folosind `Batch`, in doua loturi:
- primul lot: 100 interactiuni;
- al doilea lot: 53 interactiuni.

### 3. Generarea recomandarilor
Pentru utilizatorul `demo_user` a fost apelata metoda `RecommendItemsToUser`, solicitand 5 recomandari.
A fost utilizat parametrul `return_properties=True`, pentru afisarea proprietatilor produselor recomandate.

### 4. Verificarea rezultatelor
Executarea scriptului `recombee_interactions.py` s-a realizat cu succes.

Au fost verificate in Recombee Admin UI:
- existenta utilizatorilor generati;
- existenta interactiunilor de tip `detailview`;
- inregistrarea utilizatorului demonstrativ;
- functionarea sistemului de recomandare.
