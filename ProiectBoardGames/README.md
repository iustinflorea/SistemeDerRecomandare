# Joc nou? - recomandare de jocuri de societate

Proiect Sisteme de Recomandare  Echipa: Iustin Florea, Deac Dan-Maximilian-Adrian

Recomandator content-based pentru jocuri de societate, pe datele BoardGameGeek. Utilizatorul raspunde la cateva intrebari si poate alege jocuri preferate. 

## Cum functioneaza?

- Scor = 0.7 * similaritate + 0.3 * calitate.
- Calitate = rating ponderat Bayes (100 voturi virtuale), normalizat 0-1.
- Similaritate = 0.4 * apropiere numerica (jucatori, timp, complexitate) + 0.6 * Jaccard pe mecanici si domenii.
- Se folosesc jocurile cu cel putin 100 de voturi. Filtrele de context elimina jocurile nepotrivite.
- Fara raspunsuri si fara jocuri preferate (cold start) se afiseaza cele mai bune jocuri dupa calitate.

## Structura

- `server.py` - API Flask (cont, profil, actiuni) si pagini web
- `index.html`, `login.html`, `style.css`, `app.js` - interfata si algoritmul de recomandare
- `schema.sql` - tabelele bazei de date
- `stats.py` - statistici despre setul de date
