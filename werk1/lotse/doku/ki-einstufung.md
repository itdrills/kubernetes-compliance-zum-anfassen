# Einstufung nach dem AI Act (VO (EU) 2024/1689, geändert durch VO (EU) 2026/1744)

Produkt: Bewerbungslotse 1.0.2 · Stand: 2026-12-04

## 1. KI-System? (Art. 3 Nr. 1)

Ja. Der Lotse leitet aus der Bewerbung mit dem Sprachmodell qwen3:4b-instruct
eine Ausgabe ab (Passung 1–5 und Begründung), die eine Personalentscheidung
beeinflusst.

## 2. Hochrisiko? (Art. 6 Abs. 2, Anhang III)

- Anhang III Nr. 4 a: „Bewerbungen sichten oder filtern und Bewerber bewerten“ – trifft zu.
- Ausnahme Art. 6 Abs. 3: nein. Der Lotse bewertet, statt nur vorzubereiten,
  und die Note filtert (Export mit passung >= 4 zeigt nur noch eine von drei Akten).
- Profiling (Art. 6 Abs. 3 letzter Unterabsatz): ja, Bewertung persönlicher
  Aspekte zur Arbeitsleistung → immer hochriskant.
- Ergebnis: Hochrisiko-KI-System.

## 3. Rollen

| Wer | Rolle | Grundlage |
|---|---|---|
| Beispielwerk GmbH | Anbieter (entwickelt, bringt unter eigenem Namen in Verkehr) und Betreiber im eigenen Betrieb | Art. 3 Nr. 3 und 4 |
| Kunden (z. B. Werkstatt Nord) | Betreiber | Art. 3 Nr. 4, Pflichten Art. 26 |
| Kunde mit eigenem Namen, wesentlicher Änderung oder neuem Zweck | wird selbst Anbieter | Art. 25 Abs. 1 |
| Herausgeber von qwen3:4b-instruct | Anbieter des Modells; Apache 2.0, Gewichte offen → Art. 53 Abs. 1 a/b gelten nicht | Art. 53 Abs. 2 |

## 4. Fristen

- Hochrisiko nach Anhang III: ab 2.12.2027 (Art. 113 Abs. 3 Buchst. c i, Fassung 2026/1744)
- Transparenz Art. 50: seit 2.8.2026
- Registrierung in der EU-Datenbank vor dem Inverkehrbringen (Art. 49 Abs. 1)
- Konformitätsbewertung: interne Kontrolle nach Anhang VI (Art. 43 Abs. 2)

## 5. Pflichten als Anbieter und wo sie im Kurs stehen

| Pflicht | Artikel | Tag |
|---|---|---|
| Kennzeichnung der KI-Ausgabe | Art. 50, Art. 26 Abs. 11 | 10 |
| Protokolle | Art. 12, 19 | 11 |
| Menschliche Aufsicht | Art. 14 | 12 |
| Genauigkeit, Robustheit, Daten | Art. 10, 15 | 13 |
| Technische Dokumentation, Betriebsanleitung, Marktbeobachtung | Art. 11, 13, 72 | 14 |
| Meldung schwerwiegender Vorfälle | Art. 73 | 15 |
