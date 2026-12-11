# Tipul sistemului si modelul utilizatorului

## Tipul sistemului

Content-based, implementat de la zero. Recomandarile se bazeaza pe caracteristicile jocurilor si pe preferintele utilizatorului, nu pe istoricul altor utilizatori. Motivul: setul de date BoardGameGeek contine doar caracteristici si ratinguri agregate, nu interactiuni utilizator-joc.

Sursa de date este fisierul CSV (Kaggle, BoardGameGeek), citit direct in aplicatie. Nu folosim un API extern de recomandare.

## Ce date colectam despre utilizator

| Tabel | Ce se salveaza | Cand | La ce se foloseste |
|---|---|---|---|
| Users | username, parola, data crearii | la inregistrare | autentificare, identificarea profilului |
| Profiles | raspunsurile din chestionar: jucatori, timp de joc, timp de invatare, complexitate | la "Vezi recomandari" | filtre de context: elimina jocurile nepotrivite si ordoneaza dupa potrivire |
| FavoriteGames | jocurile preferate alese in chestionar (max 5) | la "Vezi recomandari" | jocuri de referinta pentru similaritate ("Asemanator cu ...") |
| Actions | like sau hide pe un joc, cu data | imediat, la apasarea butonului | like: se adauga la jocurile preferate pentru similaritate; hide: jocul este exclus din recomandari |

## Cum se folosesc datele

1. La autentificare, serverul citeste din baza de date profilul complet si il trimite aplicatiei.
2. Jocurile preferate si cele apreciate formeaza lista de gusturi. Pentru fiecare joc candidat se calculeaza similaritatea medie cu aceasta lista.
3. Raspunsurile din chestionar dau scorul de context. Jocurile care nu respecta filtrele sunt eliminate.
4. Scorul final este 0.7 * (context si similaritate) + 0.3 * calitate. Jocurile ascunse nu mai apar.
5. Daca utilizatorul nu a dat niciun raspuns si nu are jocuri preferate (cold start), scorul este doar calitatea, deci apar cele mai bune jocuri.
6. Orice schimbare (like, hide, raspunsuri) se salveaza in baza de date si se regaseste la urmatoarea autentificare.
