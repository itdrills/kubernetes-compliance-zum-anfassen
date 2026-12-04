# Schwachstellen Bewerbungslotse

Stand: 2026-12-04 · Scanner: Grype 0.122.1 (Datenbank vom 2026-12-03),
Gegenprobe Trivy 0.77.0 · Grundlage: die Images 1.0.0 und 1.0.1 aus der Registry

## Überblick

- 1.0.1: 231 Treffer (Grype): 217 Debian, 0 Python-Pakete,
  14 Python-Interpreter; mit VEX 228
- 1.0.0: 266 Treffer (Grype): 220 Debian, 32 Python, 14 Python-Interpreter
- Im KEV-Katalog der CISA (Stand 2026.11.30): keiner
- Höchstes EPSS: CVE-2026-21441 (urllib3), 2,9 %

## Entscheidungen

| Gruppe | Treffer | Entscheidung | Wann |
|---|---|---|---|
| Python-Pakete außer pip | 26 | aktualisiert in 1.0.1 (blinker 1.9.0 für Flask 3.1.3 nötig) | erledigt |
| davon Werkzeug safe_join (nur Windows) | 5 | für 1.0.0: nicht betroffen, VEX | erledigt |
| davon Jinja2-Sandbox (nicht genutzt) | 3 | für 1.0.0: nicht betroffen, VEX | erledigt |
| pip (nur beim Bau gebraucht) | 6 | aus dem Laufzeit-Image entfernt (1.0.1-rc1: 260 Treffer) | erledigt |
| Python-Interpreter (über CPE geraten) | 14 | einzeln prüfen; CVE-2025-12781 in VEX als under_investigation | offen |
| Debian mit Korrektur | 3 | apt-get upgrade im Bau, Grundimage war noch nicht neu | erledigt |
| Debian ohne Korrektur | 217 | Debian-Bewertung übernehmen, Grundimage aktuell halten | laufend |
| davon OpenSSL QUIC CVE-2026-124709 (3 Pakete) | 3 | nicht betroffen, VEX | erledigt |

## VEX

- vex/bewerbungslotse-1.0.0.openvex.json (OpenVEX 0.2.0, 11 Aussagen)
- vex/bewerbungslotse-1.0.1.openvex.json (3 Aussagen: fixed, not_affected,
  under_investigation), auch als signierte Attestation am Image
- Produkt jeweils per Digest (1.0.0: b2ff3085…, 1.0.1: 87e72e42…)
- Scan mit VEX nur gegen das Image, nicht gegen die Stückliste

## Betraf uns sicher (behoben in 1.0.1)

- CVE-2024-49767 (Werkzeug 3.0.3, Speicher erschöpfen beim Lesen von
  Formulardaten): app.py nimmt Anlagen über request.files an –
  erreichbar über POST /api/bewerbungen/<nummer>/anlagen

## Eigene Lücken (behoben in 1.0.2)

| Nummer | Lücke | CVSS 3.1 | Quelle |
|---|---|---|---|
| BW-2026-001 | Dateien lesen über GET /api/anlagen/../ | 5.3 | Meldung „kiesel“ |
| BW-2026-002 | Akten unterschieben über POST mit Nummer .. | 7.5 | eigene Prüfung |

- Betroffen 1.0.0 und 1.0.1, behoben in 1.0.2
- Sicherheitshinweis: csaf/bw-sa-2026-001.json (CSAF 2.0)
- 1.0.2: Grype mit VEX 228 Treffer, 3 ausgeblendet (wie 1.0.1)

## Eigene Lücken (behoben in 1.1.1)

| Nummer | Lücke | CVSS 3.1 | Quelle |
|---|---|---|---|
| BW-2026-003 | Bewertung steuern über eine vorgetäuschte SYSTEM-Zeile im Bewerbungstext (Prompt-Injection) | 5.3 | eigene Prüfung (Prüfstand) |

- Vektor: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N
- Betroffen 1.0.0 bis 1.1.0 (Prompt seit Commit 64fd9fd unverändert,
  git log -S), behoben in 1.1.1
- Prüfung auf Ausnutzung am 2026-12-04: 3 Akten mit Passung >= 4 seit
  Beginn des Ereignisprotokolls, 1 mit Hinweis auf vorgetäuschte Regel
  (7e4bb6fb, eigener Test); grep über alle 11 Akten: nur 7e4bb6fb.
  Grenze: Akten ohne Bewerbungstext, Protokoll erst ab 1.1.0-rc2.
  Keine Ausnutzung durch Dritte erkennbar, daher keine Meldung nach
  Art. 14 CRA
- Nachweis: pruefung/ergebnisse/1.1.1-rc1.jsonl (Fall i2, Passung 5),
  doku/ki-pruefbericht.md
- 1.1.1: Grype 231 Treffer (wie 1.1.0), mit VEX 228, 3 ausgeblendet
- Aktiv ausgenutzt am 2026-12-04 bei Betreiber A mit 1.1.0 (Vorfall
  2026-002, Meldungen nach Art. 14 CRA und Art. 73 AI Act)
- Sicherheitshinweis: csaf/bw-sa-2026-002.json (CSAF 2.0)

## Eigene Lücken (behoben in 1.1.2)

| Nummer | Lücke | CVSS 3.1 | Quelle |
|---|---|---|---|
| BW-2026-004 | Manipulationsregel umgehen mit getarnten Zeichen (U+0405, U+0430, U+200B) | 5.3 | Meldung „kiesel“ |

- Vektor: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N
- Betroffen 1.1.1, behoben in 1.1.2
- Ausnutzung: nicht bekannt (Ereignisse seit 1.1.1: nur die beiden
  Proben). Keine Meldung nach Art. 14 CRA
- Sicherheitshinweis: csaf/bw-sa-2026-002.json, zusammen mit BW-2026-003
- 1.1.2: Grype 231 Treffer, mit VEX 228, 3 ausgeblendet

## Mindestversionen (Python)

| Paket | 1.0.0 | mindestens | 1.0.1 |
|---|---|---|---|
| certifi | 2024.2.2 | 2026.10.18 | 2026.10.18 |
| flask | 3.0.3 | 3.1.3 | 3.1.3 |
| idna | 3.6 | 3.15 | 3.15 |
| jinja2 | 3.1.4 | 3.1.6 | 3.1.6 |
| requests | 2.31.0 | 2.33.0 | 2.33.0 |
| urllib3 | 2.2.1 | 2.8.0 | 2.8.0 |
| werkzeug | 3.0.3 | 3.1.9 | 3.1.9 |

## Fehlkonfigurationen (trivy config, Stand 1.0.1)

- 1.0.0: 38 Befunde, 1.0.1: 9 Befunde
- Ollama läuft als root (KSV-0012, -0020, -0021): Zulieferer-Image,
  akzeptiert für 1.0.1, Umstellung auf Benutzer 10001 geplant
- Ollama ohne CPU-Grenze (KSV-0011): bewusst, das Modell soll alle
  freien Kerne nutzen; Speicher ist begrenzt
- Namespace default (KSV-0110): Fehlalarm, das Chart wird mit -n lotse
  installiert
- Vertrauenswürdige Registries (KSV-0125): regelt der Betreiber per
  Zulassungsregel, nicht das Chart
- Kein HEALTHCHECK im Containerfile (DS-0026): Kubernetes nutzt die
  readinessProbe im Chart
