# LeunaCheck – Digitales Wartungsprotokoll

Ein praxisnahes Python-Konsolenprogramm zur Erfassung, Bewertung und Protokollierung von Betriebsdruck-Messwerten an Industrieanlagen.

## Funktionen

- **Interaktive Datenerfassung:** Abfrage von Anlagenbezeichnung, gemessenem Betriebsdruck (in bar) und Name des Prüfers.
- **Eingabe-Validierung (`try / except`):** Abfangen ungültiger Eingaben (z. B. Text statt Zahlen), ohne dass das Programm abstürzt.
- **Automatische Grenzwert-Prüfung:**
  - `> 8.0 bar`: KRITISCHER ALARM – Anlage sofort abschalten!
  - `>= 6.0 bar`: WARNUNG – Betriebsdruck erhöht!
  - `< 6.0 bar`: OK – Normalbetrieb
- **Persistente Speicherung:** Automatische Protokollierung aller Prüfberichte in der Textdatei `protokoll.txt` (UTF-8).
- **Saubere Code-Struktur:** Modularer Aufbau mit eigenen Funktionen nach PEP 8.

## Ausführung

Voraussetzung ist eine installierte Python-3-Umgebung. Im Projektordner den Befehl `python wartung.py` im Terminal ausführen.

## Projektstruktur

- `wartung.py` – Hauptprogramm mit Eingabe-, Bewertungs- und Speicherfunktionen
- `protokoll.txt` – Gespeicherte Prüfberichte
- `README.md` – Projektdokumentation