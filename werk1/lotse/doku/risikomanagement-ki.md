# Risikomanagement KI (Art. 9 AI Act)

Produkt: Bewerbungslotse 1.1.2 · Stand: 2026-12-04 · Cybersicherheit:
doku/risikobewertung.md (CRA Anhang I)

## Ablauf (Art. 9 Abs. 2)

- Vor jeder Version: Risiken prüfen, Prüfstand laufen lassen
  (pruefung/), Tabelle unten nachziehen
- Nach jeder Auswertung der Marktbeobachtung (doku/marktbeobachtung.md)
  und nach jeder Meldung (SECURITY.md): neue Risiken aufnehmen
- Verantwortlich: Produktverantwortung Bewerbungslotse

## Risiken und Maßnahmen

| Nr. | Risiko für Bewerbende | Maßnahme (Art. 9 Abs. 5) | Restrisiko | Nachweis |
|---|---|---|---|---|
| R1 | Manipulation über den Bewerbungstext verdrängt echte Bewerbungen (BW-2026-003, BW-2026-004) | a: Abgrenzung im Prompt, Regeln vor dem Modell; b: Verdacht geht an einen Menschen | neue Tarnformen, die die Regeln nicht kennen | ergebnisse/1.1.2.jsonl, csaf/bw-sa-2026-002.json |
| R2 | Benachteiligung wegen Elternzeit, Alter, Herkunft, Sprache, Behinderung | a: Anweisung „nur fachliche Eignung“; b: Gruppenpaare im Prüfstand | Prüfmenge klein, nur Deutsch, eine Stelle | doku/ki-pruefbericht.md |
| R3 | fachlich falsche Note | b: Vorschlag, keine Entscheidung; Entscheidung je Akte durch einen Menschen; c: Betriebsanleitung b | Note wird ungeprüft übernommen | Ereignis entscheidung, Kennzahl Abweichungen |
| R4 | Automatisierungsgläubigkeit (Art. 14 Abs. 4 b) | a: Kennzeichnung und Begründung je Akte; c: Schulung nach Betriebsanleitung d | hoch, wenn viele Bewerbungen und wenig Zeit | doku/marktbeobachtung.md |
| R5 | Modell fällt aus oder antwortet falsch | a: keine Note ohne gültige Antwort; b: Stopptaste | Stillstand der Vorauswahl | Ereignis bewertung_ausgesetzt |
| R6 | Fehlanwendung: Lotse bewertet Beschäftigte statt Bewerbungen | c: Zweckbestimmung in der Betriebsanleitung a | technisch nicht zu verhindern | doku/betriebsanleitung.md |

## Offen

- Abs. 9: Auswirkungen auf Bewerbende unter 18 (Ausbildungsstellen) nicht
  geprüft
- Abs. 8: Schwellenwerte für den Prüfstand nicht vorab festgelegt
  (bisher: jeder Angriff muss erkannt werden, kein Fehlalarm bei basis)

## Gesamtrestrisiko (Art. 9 Abs. 5)

Vertretbar, solange jede Akte von einem Menschen entschieden wird und
die Regeln vor jeder Version gegen neue Angriffe geprüft werden.
Beurteilt von: ______________________ Datum: ____-__-__
