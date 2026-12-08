print("=== LeunaCheck; Wartungsprotokoll ===")
while True:
    # --- EINGABE ---

    anlage = input("Welche Anlage wurde geprueft? ")
    while True:
        try:
            druck = float(input("Gemessener Betriebsdruck in bar: "))
            break
        except ValueError:
            print("Fehler: Bitte nur eine gueltige Zahl eingeben (z. B. 4.5)!")

    pruefer = input("Name des Pruefers: ")

    # --- VERARBEITUNG ---
    if druck > 8.0:
        status = "KRITISCHER ALARM - Anlage sofort abschalten!"
    elif druck >= 6.0:
            status = "WARNUNG - Betriebsdruck erhoet!"
    else:
                status = "OK - Normalbetrieb"
    protokoll_text = f"Pruefbericht: {anlage} | Druck: {druck} bar | Status: {status} | Geprueft von: {pruefer}"

    # --- AUSGABE ---
    print("---------------------------------------------------------------------------------")
    print(protokoll_text)
    print("Eintrag erfolgreich erfasst.")

    # --- SPEICHERN IN DATEI ---
    with open("protokoll.txt", "a", encoding="utf-8") as datei:
        datei.write(protokoll_text + "\n")

    # --- SCHLEIFEN-ABFRAGE ---
    weiter = input("\nNoch eine Anlage pruefen? (j/n): ")
    if weiter == "n":
        print("Schicht beendet. Programm wird geschlossen.")
        break