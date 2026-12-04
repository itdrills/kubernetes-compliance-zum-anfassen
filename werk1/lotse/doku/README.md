# Technische Dokumentation Bewerbungslotse

Inhalt nach Anhang VII CRA (VO (EU) 2024/2847), Konformitätsbewertung
nach Modul A (Anhang VIII Teil I), und nach Anhang IV AI Act
(VO (EU) 2024/1689), interne Kontrolle nach Anhang VI. Gilt für Version 1.1.2.

## CRA Anhang VII

| Nr. | Anhang VII verlangt | Ort | Stand |
|---|---|---|---|
| 1 a | Zweckbestimmung | PRODUKT.md | vorhanden |
| 1 b | Softwareversionen | PRODUKT.md, chart/Chart.yaml | vorhanden |
| 1 c | Abbildungen (nur Hardware) | entfällt, reine Software | entfällt |
| 1 d | Informationen für Nutzer (Anhang II) | chart/README.md | vorhanden |
| 2 a | Architektur | doku/aufbau.md | vorhanden |
| 2 b | Schwachstellenbehandlung | sbom/, vex/, csaf/, SECURITY.md, security.txt, SCHWACHSTELLEN.md | vorhanden |
| 2 c | Herstellung und Überwachung | doku/aufbau.md | vorhanden |
| 3 | Bewertung der Cybersicherheitsrisiken | doku/risikobewertung.md | vorhanden, 3 Punkte offen (d, e, m) |
| 4 | Unterstützungszeitraum | PRODUKT.md | vorhanden |
| 5 | Normen und Spezifikationen | dieser Abschnitt, unten | vorhanden |
| 6 | Prüfberichte | doku/pruefberichte/1.0.2/, für 1.1.2 scans/grype-vex-1.1.2.json | vorhanden |
| 7 | EU-Konformitätserklärung | doku/eu-konformitaetserklaerung-1.1.2.md (eine für CRA und AI Act) | ENTWURF, nicht unterschrieben |
| 8 | Stückliste auf Verlangen | sbom/bewerbungslotse-1.1.2.cdx.json | vorhanden |

## AI Act Anhang IV

| Nr. | Anhang IV verlangt | Ort | Stand |
|---|---|---|---|
| 1 a | Zweckbestimmung, Anbieter, Version, Vorgänger | PRODUKT.md, doku/ki-einstufung.md, git tag | vorhanden |
| 1 b | Zusammenspiel mit anderer Software und KI | doku/aufbau.md (Ollama, qwen3:4b-instruct) | vorhanden |
| 1 c | Softwareversionen, Updates | chart/Chart.yaml, SECURITY.md | vorhanden |
| 1 d | Formen des Inverkehrbringens | PRODUKT.md (Image, Helm-Chart, HTTP-API) | vorhanden |
| 1 e | Hardware | doku/betriebsanleitung.md e | vorhanden |
| 1 f | Abbildungen (nur Produkte mit KI-Bestandteil) | entfällt, reine Software | entfällt |
| 1 g, h | Benutzerschnittstelle, Betriebsanleitung | doku/betriebsanleitung.md | vorhanden |
| 2 a | Entwicklung, vortrainiertes Modell von Dritten | doku/aufbau.md, doku/ki-einstufung.md Nr. 3 | vorhanden |
| 2 b | Logik, Entwurfsentscheidungen, erwartete Ausgabe | app.py (ANWEISUNG, verdaechtig), doku/betriebsanleitung.md b | vorhanden |
| 2 c | Architektur, Rechenressourcen | doku/aufbau.md, doku/betriebsanleitung.md e | vorhanden |
| 2 d | Trainingsdaten | kein eigenes Training (Art. 10 Abs. 6) | entfällt |
| 2 e | Bewertung der menschlichen Aufsicht | doku/betriebsanleitung.md d | vorhanden |
| 2 f | vorab bestimmte Änderungen | keine | entfällt |
| 2 g | Validierung, Tests, diskriminierende Auswirkungen | doku/ki-pruefbericht.md, pruefung/ | vorhanden, Unterschrift fehlt |
| 2 h | Cybersicherheitsmaßnahmen | doku/risikobewertung.md, SCHWACHSTELLEN.md | vorhanden |
| 3 | Leistungsgrenzen, Genauigkeit je Personengruppe | doku/ki-pruefbericht.md, doku/betriebsanleitung.md b | vorhanden |
| 4 | Eignung der Kennzahlen | doku/ki-pruefbericht.md (Trefferregel) | vorhanden |
| 5 | Risikomanagementsystem (Art. 9) | doku/risikomanagement-ki.md, dazu doku/risikobewertung.md | vorhanden, 2 Punkte offen |
| 6 | Änderungen im Lebenszyklus | git log, Tags v1.0.0 bis v1.1.2 | vorhanden |
| 7 | Normen oder eigene Lösungen | Nr. 5 unten | vorhanden |
| 8 | EU-Konformitätserklärung (Art. 47) | doku/eu-konformitaetserklaerung-1.1.2.md (Art. 47 Abs. 3) | ENTWURF, nicht unterschrieben |
| 9 | Beobachtung nach dem Inverkehrbringen (Art. 72) | doku/marktbeobachtung.md | vorhanden |

## Nr. 5: Normen und Spezifikationen

- Harmonisierte Normen: keine angewandt. Die Lösungen für Anhang I
  Teil I und II stehen in doku/risikobewertung.md, die für Kapitel III
  Abschnitt 2 AI Act in der Tabelle oben.
- Sonstige technische Spezifikationen: CycloneDX 1.7 und SPDX 2.3
  (Stückliste), OpenVEX 0.2.0, CSAF 2.0, RFC 9116 (security.txt),
  Sigstore-Signaturformat (Cosign), CVSS 3.1.
