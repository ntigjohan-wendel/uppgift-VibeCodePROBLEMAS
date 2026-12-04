# ==========================================
# SPOTIFY ADMIN PANEL v0.1 (UNSTABLE)
# Skriven av: Linus (på semester)
# ==========================================

import utils

# --- TESTDATA ---
användare = ["Janne", "Linus", "Sara", "Alex"]
användar_åldrar = [27, 24, 19, 31]

låtar = [
    "The Weeknd - Blinding Lights",
    "Avicii - Levels",
    "ABBA - Dancing Queen",
    "Darude - Sandstorm"
]
låt_längder = [200, 199, 230, 225]  # Längd i sekunder

min_spellista = []
min_spellista_längder = []

rabattkoder = {
    "WRAPPED26": 0.8,
    "STUDENT": 0.5,
    "INGEN": 1.0
}

def onClose():
    print("ADMIN PANEL v0.1 stängdes.")
    exit()

def validera_ny_användare(namn: str, ålder: int):
    # TODO: Kasta ValueError om namn är tomt eller ålder < 13
    assert namn.strip() != "" and ålder >= 13, ValueError
    användare.append(namn)
    användar_åldrar.append(ålder)

def beräkna_royalty(antal_spelningar: int, antal_artister: int, år: int):
    # TODO: Spotify grundades 2006 - använd assert eller raise för årtal < 2006!
    # TODO: Kan ge ZeroDivisionError om antal_artister är 0
    assert år >= 2006, "Fel: Royalty kan inte räknas före 2006."
    total_pott = antal_spelningar * 0.04
    if antal_artister == 0:
        antal_artister = 1
    return total_pott / antal_artister

def visa_användare():
    print("\n--- Registrerade användare ---")
    for i in range(len(användare)):
        print(f"{i}: {användare[i]}")
        
    val = int(utils.safe_input("Välj index för att se ålder: "))
    # Tänk på att negativa tal som -1 fungerar i Python-listor men borde stoppas!
    if val < 0:
        print(f"Fel: Negativa index stöds inte.")
    else:
        print(f"{användare[val]} är {användar_åldrar[val]} år gammal.")

def skapa_användare():
    namn = utils.safe_input("Ange namn på ny användare: ")
    ålder = int(utils.safe_input("Ange ålder: "))
    validera_ny_användare(namn, ålder)
    print(f"Användaren {namn} har lagts till!")

def lägg_till_i_spellista():
    print("\n--- Tillgängliga låtar ---")
    for i in range(len(låtar)):
        print(f"{i}: {låtar[i]} ({låt_längder[i]} sek)")
        
    val = int(utils.safe_input("Välj låtnummer att lägga till: "))
    min_spellista.append(låtar[val])
    min_spellista_längder.append(låt_längder[val])
    print(f"La till '{låtar[val]}' i din spellista.")

def visa_spellista():
    print("\n--- Din spellista ---")
    for i in range(len(min_spellista)):
        print(f"- {min_spellista[i]} ({min_spellista_längder[i]} sek)")
        
    # Kraschar med ZeroDivisionError om spellistan är tom!
    snitt = 0
    if len(min_spellista_längder) > 0:
        snitt = sum(min_spellista_längder) / len(min_spellista_längder)
    print(f"Totalt {len(min_spellista)} låtar. Snittlängd: {snitt:.1f} sekunder.")

def skapa_ny_låt():
    titel = utils.safe_input("Ange artist och låttitel: ")
    sekunder = int(utils.safe_input("Ange längd i sekunder: "))
    
    # TODO: Kasta ValueError om sekunder är 0 eller negativt!
    assert sekunder > 0, ValueError
    låtar.append(titel)
    låt_längder.append(sekunder)
    print("Låten sparades!")

def köpa_premium():
    pris = 119
    kod = utils.safe_input("Ange rabattkod (t.ex. STUDENT eller INGEN): ").upper()
    
    # Kraschar med KeyError om koden inte finns
    try:
        slutpris = pris * rabattkoder[kod]
    except KeyError:
        print("Fel: Rabattkod finns inte.")
        return
    
    print(f"Ditt pris för Spotify Premium blir: {slutpris:.2f} kr/mån.")

def hantera_royalty():
    spelningar = int(utils.safe_input("Antal spelningar: "))
    artister = int(utils.safe_input("Antal artister som delar på låten: "))
    år = int(utils.safe_input("Vilket år gäller utbetalningen? "))
    
    summa = beräkna_royalty(spelningar, artister, år)
    print(f"Utbetalning per artist: {summa:.2f} kr")

def main():
    utils.safe_init(onClose)
    while True:
        print("\n=== SPOTIFY ADMIN PANEL v0.1 ===")
        print("1. Visa användare")
        print("2. Registrera ny användare")
        print("3. Lägg till låt i spellista")
        print("4. Visa spellista & snittlängd")
        print("5. Lägg till ny låt i systemet")
        print("6. Köp Premium med rabattkod")
        print("7. Beräkna artist-royalty")
        print("0. Avsluta")
        
        val = utils.safe_input("\nVälj ett alternativ: ")
        
        if val == "1":
            visa_användare()
        elif val == "2":
            skapa_användare()
        elif val == "3":
            lägg_till_i_spellista()
        elif val == "4":
            visa_spellista()
        elif val == "5":
            skapa_ny_låt()
        elif val == "6":
            köpa_premium()
        elif val == "7":
            hantera_royalty()
        elif val == "0":
            print("Stänger ner systemet. Bra jobbat!")
            break
        else:
            print("Ogiltigt menyval, försök igen.")

main()
