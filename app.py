
import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify, request

HERE = Path(__file__).parent
DB_PATH = HERE / "team.db"
FAIL_PATCH = os.environ.get("FAIL_PATCH") == "1"

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn, conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 0 CHECK (available IN (0, 1)))""")

        if conn.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 0:
            members = json.loads(
                (HERE / "members.json").read_text(encoding="utf-8")
            )
            conn.executemany(
                "INSERT INTO members (id, name, role, available) VALUES (?, ?, ?, ?)",
                [(m["id"], m["name"], m["role"], int(m["available"])) for m in members]
            )


def to_json(row):
    return {
        "id": row["id"],
        "name": row["name"],
        "role": row["role"],
        "available": bool(row["available"])
    }


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/members")
def list_members():
    with closing(get_db()) as conn:
        rows = conn.execute(
            "SELECT * FROM members ORDER BY name"
        ).fetchall()

    return jsonify([to_json(row) for row in rows])


@app.patch("/members/<int:member_id>")
def update_member(member_id):
    if FAIL_PATCH:
        return jsonify({"error": "Saving failed (FAIL_PATCH=1 test mode)."}), 500

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not isinstance(data.get("available"), bool):
        return jsonify({"error": "available must be true or false"}), 400

    with closing(get_db()) as conn, conn:
        cursor = conn.execute(
            "UPDATE members SET available = ? WHERE id = ?",
            (int(data["available"]), member_id)
        )

        if cursor.rowcount == 0:
            return jsonify({"error": "Member not found"}), 404

        row = conn.execute(
            "SELECT * FROM members WHERE id = ?",
            (member_id,)
        ).fetchone()

    return jsonify(to_json(row)), 200


init_db()

if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", "5000")))
