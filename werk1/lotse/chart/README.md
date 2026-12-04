# Bewerbungslotse – Informationen für Nutzer (Anhang II CRA)

## 1. Hersteller

Beispielwerk GmbH, Musterstraße 1, 12345 Musterstadt (fiktiv),
kontakt@beispielwerk.example, https://beispielwerk.example

## 2. Schwachstellen melden

security@beispielwerk.example, Konzept für die koordinierte Offenlegung:
SECURITY.md im Repository, maschinenlesbar unter /.well-known/security.txt

## 3. Produkt

Bewerbungslotse, Helm-Chart bewerbungslotse 1.0.3 mit Image
werk1:5000/bewerbungslotse:1.0.2@sha256:429c03a79bb7f60bd1d778a87e6d60558bbb0c4a18629f353aa0cea91f885d54

## 4. Zweck, Funktionen, Sicherheitseigenschaften

Sortiert Bewerbungen mit einem Sprachmodell vor (Passung 1 bis 5 mit
Begründung). Die Entscheidung trifft ein Mensch. Sicherheit: signiertes
Image, kein Standardpasswort, nur im Cluster erreichbar, NetworkPolicies,
Container ohne root und mit nur lesbarem Dateisystem.

## 5. Bekannte Risiken und Fehlanwendung

- Nicht per NodePort oder Ingress ohne Anmeldung ins Internet stellen:
  Akten sind mit ihrer Nummer ohne Anmeldung lesbar.
- Bewertungen nicht ungeprüft als Absage verwenden.
- Während einer Bewertung beantwortet der Dienst keine weiteren Anfragen.

## 6. EU-Konformitätserklärung

https://beispielwerk.example/bewerbungslotse/konformitaet (noch nicht ausgestellt)

## 7. Sicherheitsunterstützung

Sicherheitsupdates kostenlos als neue signierte Version, Hinweise als CSAF.
Unterstützungszeitraum bis 12/2032.

## 8. Anleitungen

- a) Inbetriebnahme: eigenes Passwort mit --set-file lotse.adminPasswort=<datei>,
  Signatur vorher prüfen: cosign verify --key beispielwerk.pub --insecure-ignore-tlog <image>
- b) Änderungen: NodePort oder netzwerkregeln=false vergrößern die Angriffsfläche.
- c) Updates: helm upgrade lotse <chart> mit denselben Werten.
- d) Außerbetriebnahme: helm uninstall lotse entfernt den PVC lotse-daten mit allen Akten.
- e) Automatische Updates: gibt es nicht, deshalb nichts abzuschalten.
- f) Integration: nicht für den Einbau in andere Produkte bestimmt.

## 9. Stückliste

sbom/bewerbungslotse-1.0.2.cdx.json im Repository und als signierte
Attestation am Image (cosign verify-attestation --type cyclonedx).
