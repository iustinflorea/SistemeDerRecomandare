# Dataset

**Sursa:** BoardGameGeek Board Games, pe Kaggle (`andrewmvd/board-games`), licenta CC BY 4.0.
**Fisier:** `bgg_dataset.csv` (separator `;`, zecimale cu virgula).
**Coloane folosite:** `ID`, `Name`, `Year Published`, `Min Players`, `Max Players`, `Play Time`, `Min Age`,
`Users Rated`, `Rating Average`, `BGG Rank`, `Complexity Average`, `Mechanics`, `Domains`.

Numerele de mai jos sunt obtinute cu `python stats.py`, cu aceleasi filtre ca in aplicatie.

## Din cate jocuri se recomanda

| Etapa | Jocuri |
|---|---|
| In CSV | 20.343 |
| Cu date complete (nume, jucatori, timp, complexitate, rating) | 19.382 |
| Cu cel putin 100 de voturi (folosite in recomandari) | 11.209 |

## Exemplu: un rand din CSV si valorile calculate (Gloomhaven)

| Camp | Valoare |
|---|---|
| ID | 174430 |
| Jucatori / timp | 1-4 jucatori, 120 minute |
| Rating / voturi | 8,79 din 42.055 voturi |
| Complexitate | 3,86 |
| Mecanici | 19 |
| Rating ponderat | 8,78 |
| Calitate (0-1) | 0,99 |
| Dificultate de invatare | 4,20 |

Cu dificultatea 4,20, jocul apare doar daca utilizatorul alege "Cateva zile" la timpul de invatare.

## Cazuri particulare

- **Date lipsa:** 961 de jocuri sunt excluse, 556 fara durata si 426 fara complexitate (valoare 0 in CSV).
- **Putine voturi (long tail):** 8.173 de jocuri valide (42%) au sub 100 de voturi si nu sunt recomandate. Ratingul lor nu este de incredere.
  Exemple de ratinguri mari cu putine voturi, aduse spre medie de ratingul ponderat:

  | Joc | Rating | Voturi | Rating ponderat |
  |---|---|---|---|
  | DEFCON 1 | 9,54 | 57 | 7,64 |
  | TerroriXico | 9,43 | 70 | 7,74 |
  | Aeolis | 9,43 | 37 | 7,33 |

- **Rating ponderat in practica:** "Arena: The Contest" are rating 8,99, dar doar 600 de voturi, deci ajunge pe locul 9 in top.
  "Gloomhaven" are 8,79, dar 42.055 de voturi, si ramane pe locul 2.
- **Fara mecanici:** 1.432 de jocuri. Asemanarea lor se bazeaza doar pe jucatori, timp si complexitate.
- **Fara domeniu:** 9.437 de jocuri (aproape jumatate). Primesc pictograma generica de joc.

## Dificultatea de invatare (jocurile folosite)

| Interval | Jocuri | Apare la raspunsul |
|---|---|---|
| pana la 2 | 5.641 | Deloc, jucam acum |
| 2 - 3 | 4.347 | Cateva ore |
| peste 3 | 1.221 | Cateva zile |
