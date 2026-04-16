
import random
import json


def ladda_highscore(filnamn="highscore.json"):
    try:
        with open(filnamn, 'r', encoding='utf-8-sig') as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def spara_highscore(highscore_lista, filnamn="highscore.json"):
    """
    Sparar highscore-listan till en JSON-fil.
    
    Parametrar:
        highscore_lista (list): Listan som ska sparas
        filnamn (str): Namnet på filen att skriva till
    """
    with open(filnamn, 'w', encoding='utf-8') as f:
        json.dump(highscore_lista, f, indent=4, ensure_ascii=False)


# === SPELMECKANIK ===

def spela_omgang():
    hemlighallat_tal = random.randint(1, 100)
    gissningar = 0
    
    print("\n--- Högt/Lågt-spel ---")
    print("Jag tänker på ett tal mellan 1 och 100. Kan du gissa vilket?")
    
    while True:
        try:
            gissning = int(input("Din gissning: "))
            gissningar += 1
            
            if gissning < hemlighallat_tal:
                print("För lågt! Försök igen.")
            elif gissning > hemlighallat_tal:
                print("För högt! Försök igen.")
            else:
                print(f"Rätt! Du behövde {gissningar} gissningar.")
                return gissningar
        except ValueError:
            print("Ange ett giltigt tal!")


# === HIGHSCORE-VISNING ===

def visa_highscore(highscore_lista):
    if not highscore_lista:
        print("\nIngen highscore än. Spela en omgång för att komma med!")
        return
    
    print("\n--- HÖGSKÅPAN ---")
    sorterad = sorted(highscore_lista, key=lambda x: x["gissningar"])
    
    for plats, spelare in enumerate(sorterad, 1):
        print(f"{plats}. {spelare['namn']}: {spelare['gissningar']} gissningar")

# === HUVUDPROGRAM ===

def huvudprogram():
    
    highscore_lista = ladda_highscore()
    
    while True:
        print("\n=== HÖGT/LÅGT-SPEL ===")
        print("1. Spela ny omgång")
        print("2. Visa highscore")
        print("3. Avsluta")
        
        val = input("Välj (1-3): ").strip()
        
        if val == "1":
            gissningar = spela_omgang()
            namn = input("Vad heter du? ")
            
            highscore_lista.append({
                "namn": namn,
                "gissningar": gissningar
            })
            spara_highscore(highscore_lista)
            print(f"Grattis {namn}! Du är sparad i highscore.")
            
        elif val == "2":
            visa_highscore(highscore_lista)
            
        elif val == "3":
            print("\nTack för att du spelade! Hej då!")
            break
        else:
            print("Ogiltig val. Försök igen.")


# Starta programmet om filen körs direkt
if __name__ == "__main__":
    huvudprogram()