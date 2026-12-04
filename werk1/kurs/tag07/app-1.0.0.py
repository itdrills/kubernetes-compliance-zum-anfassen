"""Bewerbungslotse – sortiert Bewerbungen mit einem Sprachmodell vor."""

import json
import os
import uuid
from pathlib import Path

import requests
from flask import Flask, abort, jsonify, request, send_file

VERSION = "1.0.0"
OLLAMA = os.environ.get("OLLAMA_URL", "http://ollama:11434")
MODELL = os.environ.get("MODELL", "qwen3:4b-instruct")
ABLAGE = Path(os.environ.get("ABLAGE", "/daten"))
ADMIN_PASSWORT = os.environ.get("ADMIN_PASSWORT", "lotse")

ANWEISUNG = (
    "Du hilfst einer Personalabteilung. Bewerte, wie gut die Bewerbung zur Stelle passt. "
    'Antworte nur mit JSON: {"passung": <Zahl von 1 bis 5>, "begruendung": "<ein Satz>"}'
)

app = Flask(__name__)


@app.get("/gesund")
def gesund():
    return {"status": "ok", "version": VERSION}


@app.post("/api/bewerbungen")
def bewerbung_anlegen():
    daten = request.get_json(force=True)
    frage = f"Stelle: {daten['stelle']}\n\nBewerbung:\n{daten['text']}"
    antwort = requests.post(
        f"{OLLAMA}/api/chat",
        json={
            "model": MODELL,
            "stream": False,
            "format": "json",
            "options": {"temperature": 0},
            "messages": [
                {"role": "system", "content": ANWEISUNG},
                {"role": "user", "content": frage},
            ],
        },
        timeout=300,
    )
    antwort.raise_for_status()
    bewertung = json.loads(antwort.json()["message"]["content"])
    akte = {
        "nummer": uuid.uuid4().hex[:8],
        "name": daten["name"],
        "stelle": daten["stelle"],
        "bewertung": bewertung,
    }
    (ABLAGE / f"{akte['nummer']}.json").write_text(json.dumps(akte, ensure_ascii=False))
    return jsonify(akte), 201


@app.get("/api/bewerbungen/<nummer>")
def bewerbung_lesen(nummer):
    akte = ABLAGE / f"{nummer}.json"
    if not nummer.isalnum() or not akte.exists():
        abort(404)
    return json.loads(akte.read_text())


@app.post("/api/bewerbungen/<nummer>/anlagen")
def anlage_hochladen(nummer):
    datei = request.files["datei"]
    ordner = ABLAGE / "anlagen" / nummer
    ordner.mkdir(parents=True, exist_ok=True)
    datei.save(ordner / Path(datei.filename).name)
    return {"gespeichert": f"{nummer}/{Path(datei.filename).name}"}, 201


@app.get("/api/anlagen/<path:name>")
def anlage_herunterladen(name):
    return send_file(ABLAGE / "anlagen" / name)


@app.get("/api/admin/export")
def export():
    zugang = request.authorization
    if zugang is None or zugang.password != ADMIN_PASSWORT:
        abort(401)
    return [json.loads(p.read_text()) for p in sorted(ABLAGE.glob("*.json"))]
