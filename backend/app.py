"""Drishti AI - small Flask backend.

* Serves the frontend (../frontend/index.html) at http://localhost:5000
* GET  /api/health          -> {"status": "ok"}
* GET  /api/records         -> list saved screening records (newest first)
* POST /api/records         -> save a record (JSON body)
* GET  /api/records/<id>    -> one record
* DELETE /api/records/<id>  -> delete a record

NOTE: the current prototype runs its analysis in the browser and keeps its
data in localStorage; it does not call these endpoints yet. They are ready
for you to connect (see README).
"""
import json
import os
import sqlite3
from datetime import datetime, timezone

from flask import Flask, jsonify, request, send_from_directory

BASE = os.path.dirname(os.path.abspath(__file__))
FRONTEND = os.path.join(BASE, "..", "frontend")
DB_PATH = os.path.join(BASE, "drishti.db")

app = Flask(__name__, static_folder=None)


def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute(
        "CREATE TABLE IF NOT EXISTS records ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "created_at TEXT NOT NULL,"
        "data TEXT NOT NULL)"
    )
    return con


def row_to_dict(r):
    return {"id": r["id"], "created_at": r["created_at"], "data": json.loads(r["data"])}


@app.get("/")
def index():
    return send_from_directory(FRONTEND, "index.html")


@app.get("/<path:name>")
def static_files(name):
    return send_from_directory(FRONTEND, name)


@app.get("/api/health")
def health():
    return jsonify(status="ok")


@app.get("/api/records")
def list_records():
    with db() as con:
        rows = con.execute("SELECT * FROM records ORDER BY id DESC").fetchall()
    return jsonify([row_to_dict(r) for r in rows])


@app.post("/api/records")
def create_record():
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return jsonify(error="JSON object body required"), 400
    now = datetime.now(timezone.utc).isoformat()
    with db() as con:
        cur = con.execute(
            "INSERT INTO records (created_at, data) VALUES (?, ?)", (now, json.dumps(body))
        )
        rid = cur.lastrowid
    return jsonify(id=rid, created_at=now, data=body), 201


@app.get("/api/records/<int:rid>")
def get_record(rid):
    with db() as con:
        r = con.execute("SELECT * FROM records WHERE id = ?", (rid,)).fetchone()
    if r is None:
        return jsonify(error="not found"), 404
    return jsonify(row_to_dict(r))


@app.delete("/api/records/<int:rid>")
def delete_record(rid):
    with db() as con:
        cur = con.execute("DELETE FROM records WHERE id = ?", (rid,))
    if cur.rowcount == 0:
        return jsonify(error="not found"), 404
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
