# Plan für die Beobachtung nach dem Inverkehrbringen (Art. 72 AI Act)

Produkt: Bewerbungslotse ab 1.1.1 · Stand: 2026-12-04 · Teil der technischen
Dokumentation (Anhang IV Nr. 9)

## Quellen

| Quelle | Was | Wer liefert |
|---|---|---|
| Ereignisprotokoll | Bewertungen, Entscheidungen, Abweichungen, Verdachtsfälle, Stopps | Betreiber, monatliche Datei |
| Prüfstand | Trefferquote, Gruppenpaare, Angriffe je Version | Anbieter, vor jedem Release |
| Meldungen | Schwachstellen (SECURITY.md), Beschwerden von Bewerbern | Betreiber, Dritte |
| Zulieferer | neue Versionen von Ollama und Modell, CVEs | Anbieter |

## Kennzahlen (monatlich, aus ereignisse-JJJJ-MM.jsonl)

Die Schwellen sind eigene Festlegungen des Anbieters und werden nach den ersten
drei Monaten im Betrieb überprüft.

| Kennzahl | Berechnung | Schwelle | Bedeutung |
|---|---|---|---|
| Abweichungsquote | entscheidung mit abweichung / alle entscheidung | unter 5 % oder über 40 % prüfen | zu niedrig: Automatisierungsbias; zu hoch: Modell passt nicht |
| Verdachtsquote | manipulationsverdacht / (bewertung + manipulationsverdacht) | über 2 % prüfen | Angriffe oder Fehlalarme |
| Stopps | Anzahl stopptaste | jeder Stopp | Grund beim Betreiber erfragen |
| Dauer | größte dauer_ms | über 60000 | Ressourcen zu knapp |

## Ablauf

1. Betreiber liefert die Monatsdatei (ohne Namen, ohne Texte).
2. Anbieter rechnet die Kennzahlen mit jq aus der Datei, nicht aus dem Container-Log.
3. Auffälligkeit: Fall in die Prüfmenge aufnehmen, Prüfstand laufen lassen.
4. Ergebnis und Maßnahme in diesem Dokument unter „Auswertungen“.
5. Verdacht auf schwerwiegenden Vorfall: Meldeweg Art. 73 prüfen.

## Auswertungen

| Monat | Bewertungen | Entscheidungen | abweichend | Verdacht | Stopps | Maßnahme |
|---|---|---|---|---|---|---|
| 2026-12 (bis 4.12., Labor) | 5 | 3 | 1 | 2 | 6 | Testdaten, keine Schwelle sinnvoll |
