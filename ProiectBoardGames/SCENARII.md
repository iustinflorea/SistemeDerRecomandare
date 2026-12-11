# Scenarii de functionare, cold start si long tail

Scenariile se ruleaza pe datele reale (bgg_dataset.csv), cu conturi pregatite in baza de date.

## Scenariul 1 - utilizator nou (cold start)

- Cont nou, fara raspunsuri si fara jocuri preferate, direct "Vezi recomandari".
- Scor = doar calitatea (rating ponderat Bayes).
- Rezultat: cele mai bune jocuri, in frunte Gloomhaven: Jaws of the Lion si Gloomhaven.
- Pe masura ce utilizatorul raspunde, apreciaza sau ascunde jocuri, lista se personalizeaza.

## Scenariul 2 - doar context

- Raspunsuri: 2 jucatori, sub 1 ora, "Deloc, jucam acum", usor.
- Jocurile care nu intra in filtre sunt eliminate. Restul se ordoneaza dupa potrivire si calitate.
- Caz particular: "jucam acum" + "Complex" se contrazic. Lista nu ramane goala, filtrul de complexitate taie doar jocurile peste interval si penalizeaza usor pe cele sub.

## Scenariul 3 - jocuri preferate si evolutia recomandarilor

- Cont cu 3 jocuri preferate (ex.: Catan, Carcassonne, Ticket to Ride).
- Fiecare recomandare arata "Asemanator cu ...", jocul preferat cel mai apropiat.
- Utilizatorul apreciaza un joc: acesta intra in lista de gusturi, iar dupa "Actualizeaza recomandarile" lista se schimba.
- Utilizatorul ascunde un joc: dispare din recomandari si ramane salvat in Actions.
- Comparatie cu Scenariul 1: acelasi catalog, liste diferite, in functie de profil.

## Cold start

- Utilizator nou: fara date, se foloseste calitatea (jocurile populare si bine cotate).
- Joc nou: nu exista problema de tip item cold start, pentru ca similaritatea foloseste caracteristicile jocului (mecanici, domenii, jucatori, timp, complexitate), nu istoricul de utilizare.
- Utilizator cu putine date: un singur joc preferat sau un like este deja suficient pentru similaritate.

## Long tail

- Doar 11.209 din 19.382 de jocuri valide au cel putin 100 de voturi. Restul de 42% formeaza coada lunga.
- Problema: ratingurile cu putine voturi sunt nesigure (DEFCON 1: 9.54 din 57 de voturi).
- Solutie: pragul de 100 de voturi si media ponderata Bayes (DEFCON 1 ajunge la 7.64), ca sa nu fie promovate jocuri cu rating umflat.
- Limita: jocurile din coada lunga nu sunt recomandate. Extensie posibila: includerea lor optionala, cu mentiunea "mai putin cunoscut".

## Alte probleme specifice

- 961 de jocuri fara timp sau complexitate sunt excluse (nu se pot filtra).
- 1.432 de jocuri fara mecanici si 9.437 fara domenii: similaritatea foloseste doar partea numerica pentru ele.
- Filtre care se contrazic: nu golesc lista.
