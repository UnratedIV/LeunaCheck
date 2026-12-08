def druck_einlesen():
    while True:
        try:
            return float(input("Gemessener Betriebsdruck in bar: "))
        except ValueError:
                print("Fehler: Bitte nur eine gueltige Zahl eingeben (z. B. 4.5)!")


def druck_bewerten(druck):
    if druck > 8.0:
        return "KRITISCHER ALARM - Anlage sofort abschalten!"
    elif druck >=6.0:
        return "WARNUNG _ Betriebsdruck erhoet!"
    else:
        return "OK - Normalbetrieb"


def protokoll_speichern(text):
    with open("protokoll.txt", "a", encoding="utf-8") as datei:
        datei.write(text + "\n")


print("=== LeunaCheck; Wartungsprotokoll ===")
while True:
    # --- EINGABE ---

    anlage = input("Welche Anlage wurde geprueft? ")
    druck = druck_einlesen()
    pruefer = input("Name des Pruefers: ")

    # --- VERARBEITUNG ---
    status = druck_bewerten(druck)
    protokoll_text = f"Pruefbericht: {anlage} | Druck: {druck} bar | Status: {status} | Geprueft von: {pruefer}"

    # --- AUSGABE ---
    print("---------------------------------------------------------------------------------")
    print(protokoll_text)
    print("Eintrag erfolgreich erfasst.")

    # --- SPEICHERN IN DATEI ---
    protokoll_speichern(protokoll_text)

    # --- SCHLEIFEN-ABFRAGE ---
    weiter = input("\nNoch eine Anlage pruefen? (j/n): ")
    if weiter == "n":
        print("Schicht beendet. Programm wird geschlossen.")
        break