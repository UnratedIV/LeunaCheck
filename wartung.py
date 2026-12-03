# --- EINGABE ---
print("=== LeunaCheck; Wartungsprotokoll ===")
anlage = input("Welche Anlage wurde geprueft? ")
druck = float(input("Gemessener Betriebsdruck in bar: "))
pruefer = input("Name des Pruefers: ")

# --- VERARBEITUNG ---
protokoll_text = f"Pruefbericht: {anlage} | Druck: {druck} bar | Geprueft von: {pruefer}"

# --- AUSGABE ---
print("---------------------------------------------------------------------------------")
print(protokoll_text)
print("Eintrag erfolgreich erfasst.")