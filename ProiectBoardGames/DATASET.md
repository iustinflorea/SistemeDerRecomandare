# Dataset

**Sursa:** BoardGameGeek Board Games, pe Kaggle
**Coloane folosite:** `ID`, `Name`, `Year Published`, `Min Players`, `Max Players`, `Play Time`, `Min Age`,
`Users Rated`, `Rating Average`, `BGG Rank`, `Complexity Average`, `Mechanics`, `Domains`.

Numerele de mai jos sunt obtinute cu `python stats.py`, cu aceleasi filtre ca in aplicatie.

## Din cate jocuri se recomanda

| Etapa | Jocuri |
|---|---|
| In CSV | 20.343 |
| Cu date complete | 19.382 |
| Cu cel putin 100 de voturi | 11.209 |

## Cazuri particulare

- **Date lipsa:** 961 de jocuri sunt excluse, 556 fara durata si 426 fara complexitate.
- **Putine voturi (long tail):** 8.173 de jocuri valide (42%) au sub 100 de voturi si nu sunt recomandate. Ratingul lor nu este de incredere.
- **Fara mecanici:** 1.432 de jocuri.
- **Fara domeniu:** 9.437 de jocuri. 

## Dificultatea de invatare (jocurile folosite)

| Interval | Jocuri | Apare la raspunsul |
|---|---|---|
| pana la 2 | 5.641 | Deloc, jucam acum |
| 2 - 3 | 4.347 | Cateva ore |
| peste 3 | 1.221 | Cateva zile |
