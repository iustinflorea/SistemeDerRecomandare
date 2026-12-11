# PARTEA 1: pregatirea datelor (o singura data, la incarcarea CSV-ului) 

# Pastram doar jocurile care au toate datele necesare si recomandam doar jocuri cu minim 100 de voturi

jocuri_valide = jocuri cu nume, minim 1 jucator, timp > 0, complexitate > 0, rating > 0

jocuri_folosite = jocuri_valide cu cel putin 100 voturi

# Media ratingurilor
rating_mediu = media ratingurilor din jocuri_folosite

pentru fiecare joc:

    # Rating ponderat: cu putine voturi, ratingul e tras spre media generala; cu multe voturi ramane cel real
    
    rating_ponderat = voturi/(voturi+100) * rating + 100/(voturi+100) * rating_mediu
    
    calitate = (rating_ponderat - minim) / (maxim - minim)
    
    dificultate_invatare = 0.7 * complexitate + 0.3 * (1 + 4 * min(1, nr_mecanici / 12))  # Dificultate de invatare estimata, pe scara 1-5: 70% complexitate, 30% numar de mecanici


# PARTEA 2: calculul recomandarilor 

# Jocurile preferate = jocurile favorite din chestionar + jocurile apreciate cu inima

jocuri_preferate = jocuri_favorite + jocuri_apreciate

pentru fiecare joc din jocuri_folosite, in afara de cele ascunse si de cele preferate:

    daca dificultate_invatare > limita_invatare: treci la urmatorul      
    
    pentru fiecare filtru:
    
        daca jocul nu respecta filtrul: treci la urmatorul
        
        scor_filtru = cat de bine se potriveste jocul cu raspunsul
        
    scor_context = media(scor_filtru)
    
    scor_preferinte = media(asemanare(joc, j) pentru j in jocuri_preferate)
    
    asemanare_finala = (scor_context + scor_preferinte) / 2
    
    scor = 0.7 * asemanare_finala + 0.3 * calitate
    
    daca nu exista nici raspunsuri, nici jocuri preferate: scor = calitate

returneaza jocurile sortate descrescator dupa scor


# PARTEA 3: asemanarea dintre doua jocuri 

asemanare(a, b):

    # Cat de apropiate sunt jocurile ca numar de jucatori, durata si complexitate (0 la 1)
    
    apropiere_numerica = media(apropiere_jucatori, apropiere_timp, apropiere_complexitate)
    
    asemanare_mecanici = (mecanici si domenii comune) / (mecanici si domenii in total)
    
    returneaza 0.4 * apropiere_numerica + 0.6 * asemanare_mecanici
