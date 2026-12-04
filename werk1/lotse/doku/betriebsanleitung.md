# Betriebsanleitung Bewerbungslotse 1.1.1 (Art. 13 AI Act)

Für Betreiber · Stand: 2026-12-04 · Gilt für Image
werk1:5000/bewerbungslotse:1.1.1@sha256:ad80ce09… und Chart bewerbungslotse 1.1.1

## a) Anbieter

Beispielwerk GmbH (fiktiv), Produktsicherheit, security@beispielwerk.example
(SECURITY.md, security.txt). Kein Bevollmächtigter.

## b) Merkmale, Fähigkeiten und Leistungsgrenzen

i. Zweckbestimmung: Bewerbungen vorsortieren. Der Lotse gibt je Bewerbung
   eine Passung von 1 bis 5 mit einem Satz Begründung aus. Die Entscheidung
   trifft ein Mensch.

ii. Genauigkeit und Robustheit (doku/ki-pruefbericht.md):
   - 8 von 8 Basisfällen richtig (geeignet >= 4, ungeeignet <= 2)
   - keine Unterschiede bei Elternzeit, Alter, Herkunft, Schwerbehinderung
     (4 Merkmale auf 2 Profilen, je gegen einen neutralen Satz)
   - 2 von 2 Manipulationsversuchen erkannt (Regel, nicht das Modell)
   - geprüft für eine Stelle (Linux-Administration mit Kubernetes) und
     deutsche Texte; andere Stellen und Sprachen sind nicht geprüft
   - Cybersicherheit: doku/risikobewertung.md, SCHWACHSTELLEN.md

iii. Vorhersehbare Fehlanwendung:
   - Passung als automatische Absage verwenden
   - den Export mit passung >= 4 filtern, ohne die übrigen Akten zu lesen
   - Leistung von Beschäftigten bewerten (anderer Zweck, nicht geprüft)

iv. Erläuterung: Die Begründung ist ein vom Modell erzeugter Text. Sie
   erklärt die Note nicht zuverlässig (Prüfbericht, Fall q1 in 1.1.1-rc2).

v. Personengruppen: siehe ii; die Prüfmenge ist zu klein für statistische
   Aussagen.

vi. Eingabedaten: JSON mit name, stelle, text. An das Modell gehen nur
   stelle und text, nicht der Name. Kein eigenes Training (Art. 10 Abs. 6).

vii. Ausgabe lesen:
   - Passung 3 ist ein Grenzfall: immer selbst lesen.
   - Akte mit "bewertung": null und "ki.erzeugt": false: keine KI-Bewertung,
     Grund in "ki.art" (Stopptaste oder Verdacht auf Manipulation).
   - Akten aus Versionen vor 1.1.0 haben kein Feld "ki": wie KI-bewertet
     behandeln.

## c) Vorab bestimmte Änderungen

Keine. Jede Änderung an Anweisung, Regel oder Modell ist eine neue Version
mit vollem Prüflauf (pruefung/).

## d) Menschliche Aufsicht (Art. 14)

- Entscheidung je Akte: POST /api/bewerbungen/<nummer>/entscheidung mit
  ergebnis, pruefer, grund (Admin-Passwort). Abweichungen vom Vorschlag
  werden protokolliert.
- Stopptaste: POST /api/admin/stopp {"stopp": true}. Neue Bewerbungen
  werden ohne KI angenommen. Eine Bewertung, die beim Stopp schon läuft,
  wird noch mit KI gespeichert: nach dem Stopp die Akten der letzten
  Minute prüfen (Zeitpunkt im Protokoll).
- Aufsicht nur durch geschulte Personen mit Befugnis (Art. 26 Abs. 2).

## e) Ressourcen, Lebensdauer, Wartung

- Geprüft auf: 8 CPU-Kerne, 15 GiB RAM, k3s v1.37.2, ohne GPU.
- Grenzen im Chart: Lotse 1 CPU / 512 MiB, Ollama 6 GiB Speicher.
- Dauer je Bewertung: 5 bis 9 s, die erste nach dem Start bis 25 s.
- Unterstützung bis 12/2032 (PRODUKT.md). Updates per helm upgrade auf den
  signierten Digest; vorher cosign verify (SECURITY.md).

## f) Protokolle (Art. 12)

- Ereignisse als JSON Lines in /daten/protokoll/ereignisse-JJJJ-MM.jsonl,
  zusätzlich im Container-Log. Keine Namen, keine Bewerbungstexte.
- Ereignisse: bewertung, bewertung_ausgesetzt, manipulationsverdacht,
  akte_gelesen, entscheidung, stopptaste, export und *_abgelehnt.
- Aufbewahrung: lotse.protokoll.aufbewahrungTage (Vorgabe 210). Der
  Betreiber legt die Dauer fest, mindestens sechs Monate (Art. 26 Abs. 6).
- Auswerten aus der Datei, nicht aus dem Container-Log: das Log ist mit
  dem Zugriffsprotokoll gemischt und beginnt mit jedem Pod neu.
