# Bewertung der Cybersicherheitsrisiken (Art. 13 Abs. 3, Anhang VII Nr. 3)

Produkt: Bewerbungslotse 1.0.2 · Stand: 2026-12-04 · Nächste Prüfung: bei jeder Version

## Grundlage

- Zweckbestimmung: Bewerbungen mit einem Sprachmodell vorsortieren
  (Passung 1 bis 5 mit Begründung), Entscheidung trifft ein Mensch.
- Vorhersehbare Fehlanwendung: Dienst per NodePort ins Internet stellen,
  Bewertung ungeprüft als Absage verwenden.
- Betriebsumgebung: Kubernetes beim gewerblichen Betreiber, eigenes Ollama im Cluster.
- Zu schützende Werte: Bewerberdaten (personenbezogen), Bewertungen, Verfügbarkeit.
- Nutzungsdauer: bis 12/2032 (Unterstützungszeitraum, PRODUKT.md).

## Anhang I Teil I Nr. 2

| Buchst. | Anforderung | anwendbar | Umsetzung | Nachweis | Stand |
|---|---|---|---|---|---|
| a | ohne bekannte ausnutzbare Schwachstellen | ja | Updates 1.0.1/1.0.2, VEX für nicht Betroffenes | pruefberichte/1.0.2/grype-vex.json | erfüllt |
| b | sichere Standardkonfiguration, Zurücksetzen | ja | kein Standardpasswort, ClusterIP, --reset-values | pruefberichte/1.0.2/trivy-config.json | erfüllt |
| c | Sicherheitsupdates | ja | signierte Versionen, helm upgrade; kein Automatismus, weil Betreiber Wartungsfenster plant | SECURITY.md, csaf/ | erfüllt |
| d | Schutz vor unbefugtem Zugriff, Meldung | ja | Export mit Passwort; Akten ohne Anmeldung lesbar, keine Meldung | – | offen |
| e | Vertraulichkeit | ja | nur im Cluster; kein TLS Lotse–Ollama, Akten unverschlüsselt | – | offen |
| f | Integrität | ja | signierte Images, Dateisystem nur lesbar, BW-2026-002 behoben | pruefberichte/1.0.2/cosign-verify.json | erfüllt |
| g | Datenminimierung | ja | Akte speichert Name, Stelle, Bewertung, nicht den Bewerbungstext | – | erfüllt |
| h | Verfügbarkeit | ja | 1.1.0: gunicorn mit 4 Threads; Stopptaste antwortet während einer Bewertung in 0,018 s statt 18,9 s | Containerfile | umgesetzt in 1.1.0 |
| i | Auswirkung auf andere Dienste | ja | CPU und Speicher begrenzt | chart/templates/lotse.yaml | erfüllt |
| j | geringe Angriffsfläche | ja | ClusterIP, NetworkPolicies, ohne pip | PRODUKT.md | erfüllt |
| k | Auswirkungen begrenzen | ja | Benutzer 10001, keine Capabilities, kein SA-Token | pruefberichte/1.0.2/trivy-config.json | erfüllt |
| l | Aufzeichnung, Opt-out | ja | Ereignisprotokoll ohne Namen, Zugriffsprotokoll abschaltbar (lotse.protokoll.zugriffe) | chart/values.yaml, chart/templates/protokoll-aufraeumen.yaml | umgesetzt in 1.1.0 |
| m | Daten sicher löschen | ja | helm uninstall entfernt PVC lotse-daten; keine Einzellöschung | – | offen |

## Anhang I Teil I Nr. 1 und Teil II

- Nr. 1 (angemessenes Niveau): über die Tabelle oben, offene Punkte unten.
- Teil II Nr. 1–8: Stückliste, Behandlung, Tests, Hinweise, CVD-Konzept,
  Kontaktadresse, sichere Verteilung, kostenlose Updates – siehe README.md Nr. 2 b.

## Offene Punkte (vor dem Inverkehrbringen zu schließen)

- d/e: Anmeldung für das Lesen von Akten, TLS zum Modell
- h: mehrere Worker oder Threads – umgesetzt in 1.1.0
- l: Zugriffs- und Entscheidungsprotokoll mit Opt-out – umgesetzt in 1.1.0
- m: Einzelne Akte löschen
