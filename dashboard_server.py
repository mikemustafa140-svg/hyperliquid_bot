from flask import Flask, jsonify, send_from_directory
import json
import os

app = Flask(__name__, static_folder="static")

STATE_FILE = "state.json"
LOG_FILE = "bot.log"


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/state")
def api_state():
    if not os.path.exists(STATE_FILE):
        return jsonify({"error": "Bot abhi tak start nahi hua ya state.json nahi mila"}), 404
    with open(STATE_FILE) as f:
        return jsonify(json.load(f))


@app.route("/api/logs")
def api_logs():
    if not os.path.exists(LOG_FILE):
        return jsonify({"lines": []})
    with open(LOG_FILE) as f:
        lines = f.readlines()[-40:]
    return jsonify({"lines": [l.strip() for l in lines]})


if __name__ == "__main__":
    print("Dashboard chal raha hai: http://localhost:8080")
    app.run(host="0.0.0.0", port=8080, debug=False)