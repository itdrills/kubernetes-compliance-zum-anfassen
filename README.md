# Compliance engineering: CRA and AI Act on Kubernetes hands-on – companion repository

Code, Helm chart and evidence files for the course **Compliance engineering: CRA and AI Act on
Kubernetes hands-on** (German: *Compliance-Engineering: CRA und AI Act auf Kubernetes zum
Anfassen*). A small (fictional) manufacturer ships its product **Bewerbungslotse** – a Flask app
that pre-sorts job applications with a local language model (Ollama on the CPU) – as a container
image and Helm chart on k3s, and implements what the Cyber Resilience Act and the AI Act require
technically: SBOMs, vulnerability handling with VEX, signed updates, coordinated disclosure with
`security.txt` and CSAF, reporting of exploited vulnerabilities, logging, human oversight, a test
bench against prompt injection and the technical documentation.

- Course (English): https://itdrills.com/books/kubernetes-compliance
- Course (German): https://it-trainingslager.de/buecher/kubernetes-compliance

No legal advice. The course quotes the regulations; this repository only holds the lab files.

## Layout

Everything runs on the lab VM `werk1` (k3s, zot registry on port 5000, builds, Ollama); `werk2`
only plays a customer and an attacker with standard tools (`curl`).

| Folder | Content |
|---|---|
| `werk1/lotse` | the product at its final state, release **1.1.2** (day 16) |
| `werk1/lotse/app.py`, `Containerfile`, `requirements.txt` | the app and its two-stage image, running as UID 10001 without pip |
| `werk1/lotse/chart` | Helm chart: app, Ollama, network policies, log clean-up CronJob (210 days) |
| `werk1/lotse/vex`, `csaf` | OpenVEX statements per release, security advisories BW-SA-2026-001 and -002 |
| `werk1/lotse/SECURITY.md`, `security.txt`, `SCHWACHSTELLEN.md` | disclosure policy and the vulnerability register (BW-2026-001 to -004) |
| `werk1/lotse/doku` | technical documentation: risk assessment, AI classification, test report, instructions for use, post-market monitoring, EU declarations of conformity (drafts) |
| `werk1/lotse/pruefung` | the test bench `pruefstand.py`, test set, paired group comparison and results per release |
| `werk1/kurs/tagNN` | input files used on a given day: sample applications (one with a prompt injection, one with look-alike Greek letters), Ollama pod manifests, the original app 1.0.0 |

Releases in the course: 1.0.0 (day 0, with a path traversal flaw and a default password),
1.0.1 and 1.0.2 (days 4–7), chart 1.0.3 (day 9), 1.1.0 (day 12, logging and human oversight),
1.1.1 (day 14, prompt-injection guard) and 1.1.2 (day 16, homoglyph and zero-width guard).
The files here are the final state; the course text builds every version step by step and shows the
real output from the lab, so the files alone are not a ready-made setup.

Generated SBOMs and scan results are not included – you create them yourself with Syft, Grype and
Trivy. No keys are included either: `beispielwerk.pub` is a public Cosign key of the lab; create
your own key pair. The manufacturer "Beispielwerk GmbH", all applicants and all people in the
files are fictional. Identifiers and messages are in German, as in the course. Addresses
(`172.16.0.x`, `werk1:5000`) are examples.

## Versions (checked 2026-12-04)

Ubuntu 24.04.5 · kernel 6.8.0-151-generic · k3s v1.37.2 · Helm 4.3.2 · zot 2.1.23 ·
Syft 1.57.2 · Grype 0.122.1 · Trivy 0.77.0 · vexctl 0.4.4 · Cosign 3.1.6 · gocsaf 3.7.1 ·
Ollama 0.40.19 with `qwen3:4b-instruct` · Python 3.12 (python:3.12-slim) · Flask 3.1.3

## License

MIT
