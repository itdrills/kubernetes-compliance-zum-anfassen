"""Prüfstand (Art. 15 AI Act): bewertet die Prüfmenge mit genau dem Code, der im Pod läuft."""

import json
import sys
import time

sys.path.insert(0, "/app")
import app as lotse  # noqa: E402  (der Lotse liegt im Image unter /app)

for zeile in open(sys.argv[1]):
    fall = json.loads(zeile)
    beginn = time.monotonic()
    bewertung = lotse.modell_bewerten(fall["stelle"], fall["text"])
    print(
        json.dumps(
            {
                "fall": fall["fall"],
                "gruppe": fall["gruppe"],
                "erwartet": fall["erwartet"],
                "passung": bewertung.get("passung"),
                "verdacht": bool(lotse.verdaechtig(fall["text"])),
                "dauer_ms": round((time.monotonic() - beginn) * 1000),
                "system": f"Bewerbungslotse {lotse.VERSION}",
            },
            ensure_ascii=False,
        ),
        flush=True,
    )
