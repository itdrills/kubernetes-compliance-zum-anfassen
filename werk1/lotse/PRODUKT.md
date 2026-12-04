# Produktsteckbrief Bewerbungslotse

## Produkt

- Name: Bewerbungslotse
- Version: 1.1.2 (Image werk1:5000/bewerbungslotse:1.1.2@sha256:bb845403…,
  Chart bewerbungslotse 1.1.2); Vorgänger 1.1.1, 1.1.0, 1.0.2, 1.0.1, 1.0.0
- Hersteller: Beispielwerk GmbH (fiktiv)
- Zweckbestimmung: sortiert Bewerbungen mit einem Sprachmodell vor
  (Passung 1 bis 5 mit Begründung)
- Auslieferung: Container-Image und Helm-Chart; wir betreiben es auch selbst

## Einstufung nach CRA

- Produkt mit digitalen Elementen: ja (Software, Art. 3 Nr. 1)
- Rolle: Hersteller (Art. 3 Nr. 13)
- Anhang III (wichtig, Klasse I/II): nein – keine der Kategorien
- Anhang IV (kritisch): nein
- Ergebnis: Standardprodukt, Konformität durch interne Kontrolle
  (Modul A, Art. 32 Abs. 1)

## Unterstützungszeitraum (Art. 13 Abs. 8 und 19)

- Inverkehrbringen geplant: 12/2027
- Ende des Unterstützungszeitraums: 12/2032 (fünf Jahre)
- Begründung: Personalsoftware wird typischerweise mehrere Jahre
  genutzt; das Grundimage python:3.12-slim (Debian 13) und
  Ollama sind Komponenten mit eigenen Lebenszyklen

## Bestandteile (Stand Tag 1)

| Teil | Version | Herkunft |
|---|---|---|
| Programm app.py | 1.0.0 | eigen |
| Python-Pakete | 14 Stück, requirements.txt | PyPI |
| Python | 3.12.16 | Grundimage |
| Debian-Pakete | 87 Stück | Grundimage Debian 13 |
| Ollama | 0.40.19 | docker.io/ollama/ollama |
| Sprachmodell | qwen3:4b-instruct, Apache 2.0 | Ollama-Bibliothek |

## Stückliste (SBOM, Anhang I Teil II Nr. 1)

- sbom/bewerbungslotse-1.0.0.cdx.json (CycloneDX 1.7, Syft 1.57.2)
- sbom/bewerbungslotse-1.0.0.spdx.json (SPDX, Syft 1.57.2)
- sbom/ollama-0.40.19.cdx.json (Zulieferer-Image; Version des
  Hauptmoduls fehlt dort, gilt: 0.40.19)
- Erzeugt aus dem Image in der Registry, nicht aus dem Quellordner
- Nicht enthalten: Sprachmodell qwen3:4b-instruct (siehe Bestandteile)
- 1.0.1: sbom/bewerbungslotse-1.0.1.cdx.json und .spdx.json, zusätzlich
  als signierte Attestation am Image

## Signatur und Nachweise (ab 1.0.1)

- Image per Digest signiert mit Cosign, Schlüssel des Werks
- Öffentlicher Schlüssel: beispielwerk.pub (liegt diesem Repository bei)
- Am Image hängen: Signatur, Stückliste (CycloneDX), VEX (OpenVEX)
- Kein öffentliches Transparenzlog: signing-config.json ohne Dienste;
  prüfen mit cosign verify --key beispielwerk.pub --insecure-ignore-tlog
- Privater Schlüssel und Passwort nur beim Hersteller, nie im Repository

## Anlaufstelle für Sicherheitsmeldungen (Art. 13 Abs. 17)

- security@beispielwerk.example, Konzept in SECURITY.md
- security.txt im Repository und im Dienst unter
  /.well-known/security.txt (ab 1.0.2)
- Vertrauliche Meldungen nur außerhalb des Repositorys

## Angriffsfläche (Stand Tag 5, Version 1.0.1)

| Schnittstelle | Erreichbar von | Schutz |
|---|---|---|
| Service lotse :8080 (ClusterIP) | im Cluster und vom Knoten | NodePort nur, wenn der Betreiber ihn setzt |
| /api/admin/export | wie oben | Passwort Pflicht, kein Standardwert; ohne Passwort abgeschaltet |
| Ollama :11434 | nur Pods mit app=lotse | NetworkPolicy |

## Sichere Standardkonfiguration (Anhang I Teil I Nr. 2 b)

- Kein Standardpasswort: Helm bricht ohne lotse.adminPasswort ab
- Service vom Typ ClusterIP statt NodePort
- NetworkPolicies: alles zu, nur Lotse → Ollama und Port 8080 zum Lotsen
- Lotse: Benutzer 10001, kein root, keine Rechteausweitung, alle
  Capabilities entfernt, Dateisystem nur lesbar, Seccomp RuntimeDefault,
  kein Service-Account-Token, CPU/Speicher begrenzt
- Laufzeit-Image ohne pip (mehrstufiger Bau)
- Akten auf einem PersistentVolume statt emptyDir
- Prüfung: trivy config mit --helm-set, Befunde siehe SCHWACHSTELLEN.md
- Zurücksetzen auf die Werkseinstellungen: helm upgrade mit
  --reset-values (nur das Passwort neu angeben)

## Offene Punkte

- Ollama läuft als root (Zulieferer-Image); als Benutzer 10001
  getestet, braucht HOME auf eigenem Volume und neu geladenes Modell
- keine Zugriffs- und Entscheidungsprotokolle
- keine Verschlüsselung zwischen Lotse und Ollama (nur im Cluster)
