"""Flask backend (API routes) for StockWise AI."""
import json
import sys
from pathlib import Path
from flask import Flask, jsonify, request, render_template

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from database.database import init_db, load_state, store_state

app = Flask(__name__, template_folder=str(ROOT / "frontend"))
@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/health")
def health():
    return jsonify({"app": "StockWise AI", "status": "running", "database": "SQLite"})


@app.get("/api/state")
def get_state():
    row = load_state()
    if not row:
        return jsonify({"state": None, "updated_at": None})
    return jsonify({"state": json.loads(row["state_json"]), "updated_at": row["updated_at"]})


@app.put("/api/state")
def save_state():
    state = request.get_json(silent=True)
    if not isinstance(state, dict):
        return jsonify({"error": "A JSON object is required."}), 400
    if not isinstance(state.get("products", []), list):
        return jsonify({"error": "products must be a list."}), 400
    if not isinstance(state.get("daily", {}), dict):
        return jsonify({"error": "daily sales must be an object."}), 400

    store_state(state)
    return jsonify({"saved": True, "products": len(state.get("products", []))})


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
