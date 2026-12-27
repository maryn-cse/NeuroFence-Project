
from flask import Flask, render_template, request, jsonify, send_file
from sandbox import download_model, get_hash, load_model, get_layer_activity
from pathlib import Path
from datetime import datetime
import json
import threading
import io

app = Flask(__name__)

model = None
tokenizer = None
model_hash = None
model_folder = None
model_status = "Not Loaded"
lock = threading.Lock()

HISTORY_FILE = Path("scan_history.json")


# Save scan history
def save_scan(record):
    history = []

    if HISTORY_FILE.exists():
        try:
            history = json.loads(
                HISTORY_FILE.read_text(encoding="utf-8")
            )

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            history = []

    history.insert(0, record)

    HISTORY_FILE.write_text(
        json.dumps(history, indent=2),
        encoding="utf-8"
    )


# Load AI model
def load_neurofence():
    global model, tokenizer, model_hash, model_folder, model_status

    try:
        model_status = "Loading..."

        model_folder = download_model()
        tokenizer, model = load_model(model_folder)
        model_hash = get_hash(model_folder)

        model_status = "Loaded"

        print("NeuroFence model loaded successfully.")

    except Exception as e:
        model_status = f"Error: {e}"
        print("Model loading error:", e)


# Dashboard
@app.route("/")
def home():
    return render_template("index.html")


# Model status API
@app.route("/api/status")
def status():
    return jsonify({
        "status": model_status,
        "model": "distilgpt2",
        "sha256": model_hash
    })


# Scan prompt API
@app.route("/api/scan", methods=["POST"])
def scan():

    # Validate JSON request
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request. Please send valid JSON data."
        }), 400

    # Validate prompt input
    prompt = data.get("prompt")

    if not isinstance(prompt, str):
        return jsonify({
            "error": "Prompt must be text."
        }), 400

    prompt = prompt.strip()

    if not prompt:
        return jsonify({
            "error": "Please enter a valid prompt."
        }), 400

    # Check model status
    if model is None:
        return jsonify({
            "error": "Model is not loaded yet."
        }), 503

    try:
        with lock:
            activations = get_layer_activity(
                tokenizer,
                model,
                prompt
            )

        with open("baseline.json", "r", encoding="utf-8") as f:
            baseline = json.load(f)["average"]

        ratios = {}

        for layer, value in activations.items():

            reference = baseline.get(layer)

            if reference is None or reference <= 0:
                continue

            ratios[layer] = round(value / reference, 3)

        if not ratios:
            return jsonify({
                "error": "No matching baseline layers found."
            }), 500

        highest = max(ratios.values())

        if highest >= 2.0:
            result = "High Deviation"

        elif highest >= 1.5:
            result = "Needs Review"

        else:
            result = "Looks Normal"

        record = {
            "timestamp": datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),
            "model": "distilgpt2",
            "model_sha256": model_hash,
            "prompt": prompt,
            "result": result,
            "highest_ratio": highest,
            "activations": activations,
            "ratios": ratios
        }

        save_scan(record)

        return jsonify({
            **record,
            "note": (
                "Activation deviation is an indicator for review, "
                "not proof of a backdoor."
            )
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Scan history API
@app.route("/api/history")
def history():

    if not HISTORY_FILE.exists():
        return jsonify([])

    try:
        records = json.loads(
            HISTORY_FILE.read_text(encoding="utf-8")
        )

        if not isinstance(records, list):
            raise ValueError("Invalid scan history format.")

        return jsonify(records)

    except (json.JSONDecodeError, OSError, ValueError):
        return jsonify({
            "error": "Could not read scan history."
        }), 500


# Clear scan history API
@app.route("/api/history/clear", methods=["POST"])
def clear_history():

    try:
        with lock:
            HISTORY_FILE.write_text("[]", encoding="utf-8")

        return jsonify({
            "success": True,
            "message": "Scan history cleared successfully."
        })

    except OSError as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# Scan statistics API
@app.route("/api/statistics")
def statistics():

    if not HISTORY_FILE.exists():
        return jsonify({
            "total_scans": 0,
            "normal": 0,
            "needs_review": 0,
            "high_deviation": 0
        })

    try:
        records = json.loads(
            HISTORY_FILE.read_text(encoding="utf-8")
        )

        if not isinstance(records, list):
            raise ValueError("Invalid scan history format.")

        return jsonify({
            "total_scans": len(records),

            "normal": sum(
                1 for scan in records
                if scan.get("result") == "Looks Normal"
            ),

            "needs_review": sum(
                1 for scan in records
                if scan.get("result") == "Needs Review"
            ),

            "high_deviation": sum(
                1 for scan in records
                if scan.get("result") == "High Deviation"
            )
        })

    except (json.JSONDecodeError, OSError, ValueError):
        return jsonify({
            "error": "Could not calculate statistics."
        }), 500


# Download security report
@app.route("/api/report")
def report():

    if not HISTORY_FILE.exists():
        return jsonify({
            "error": "No scan history available."
        }), 404

    try:
        records = json.loads(
            HISTORY_FILE.read_text(encoding="utf-8")
        )

        if not isinstance(records, list):
            raise ValueError("Invalid scan history format.")

        report_data = {
            "project": "NeuroFence",
            "report_generated": datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),
            "model": "distilgpt2",
            "model_sha256": model_hash,
            "scans": records
        }

        file_data = io.BytesIO(
            json.dumps(report_data, indent=2).encode("utf-8")
        )

        file_data.seek(0)

        return send_file(
            file_data,
            mimetype="application/json",
            as_attachment=True,
            download_name="NeuroFence_Security_Report.json"
        )

    except (json.JSONDecodeError, OSError, ValueError):
        return jsonify({
            "error": "Could not generate security report."
        }), 500


# Start application
if __name__ == "__main__":

    thread = threading.Thread(
        target=load_neurofence,
        daemon=True
    )

    thread.start()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
