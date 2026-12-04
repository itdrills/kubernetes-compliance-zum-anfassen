# Aufbau und Herstellung (Anhang VII Nr. 2 a und c)

## Architektur

    Bewerber/Personal ──► Service lotse :8080 ──► Pod lotse (Flask, gunicorn)
                                                    │  Akten: PVC lotse-daten (/daten)
                                                    ▼
                                         Service ollama :11434 ──► Pod ollama
                                                    Modell: PVC ollama-modelle

| Teil | Aufgabe | Schnittstelle |
|---|---|---|
| lotse | nimmt Bewerbungen an, fragt das Modell, legt Akten ab | HTTP 8080 |
| ollama | führt das Sprachmodell qwen3:4b-instruct aus | HTTP 11434, nur vom Lotsen |
| lotse-daten | Akten (JSON) und Anlagen | Dateisystem im Pod |
| NetworkPolicies | alles zu, Ollama nur vom Lotsen, Lotse nur Port 8080 | – |

## Herstellung

1. Quelltext und Chart im Git-Repository, jede Version als Tag (v1.0.2).
2. Bau mit Podman aus dem Containerfile, mehrstufig, ohne pip im Laufzeit-Image.
3. Push in die Registry werk1:5000, ab dann nur noch per Digest verwendet.
4. Signatur mit Cosign (Schlüssel des Werks), Stückliste (CycloneDX) und
   VEX (OpenVEX) als signierte Attestation am Digest.
5. Chart verweist auf Tag und Digest; Auslieferung per helm upgrade.

## Überwachung und Validierung

- Vor jeder Auslieferung: cosign verify und verify-attestation gegen den Digest.
- Je Version: Grype mit VEX, trivy config für Chart und Containerfile,
  Ergebnisse unter doku/pruefberichte/<version>/.
- Neue Schwachstellen: Bewertung in SCHWACHSTELLEN.md, Entscheidungen als VEX.
