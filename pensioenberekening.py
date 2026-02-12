def pensioen(leeftijd, werkstatuut):

    # vraag leeftijd gebruiker
    print(f"Wat is je leeftijd?")
    leeftijd = int(input("Voer het aantal jaren in: "))

    # vraag werkstatuut gebruiker
    print(f"Wat is je werkstatuut")
    werkstatuut = input("Voer in: medewerker, zelfstandige of ambtenaar: ")

    # is de gebruiker 70 of ouder
    if leeftijd >= 70:
        if werkstatuut == "medewerker": return 350 + 20
        elif werkstatuut == "zelfstandige": return 300 + 15
        elif werkstatuut == "ambtenaar": return 370 + 25

    # is de gebruiker 65, maar jonger dan 70
    elif leeftijd >=65:
        if werkstatuut == "medewerker": return 350
        elif werkstatuut == "zelfstandige": return 300
        elif werkstatuut == "ambtenaar": return 370
    
    # is de gebruiker jonger dan 65
    else:
        return 65 - leeftijd
    
uitvoer = pensioen(leeftijd="",werkstatuut="")

# start berekening
if uitvoer > 100:
    print(f"Je krijgt € {uitvoer} per week.") 
else:
    print(f"Van werken word je gelukkig, je mag nog {uitvoer} jaar genieten van je baan.")