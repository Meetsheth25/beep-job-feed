"""Small Flask HTTP API exposing the fresher job feed."""
import os
from pathlib import Path

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

app = Flask(__name__)


@app.get("/jobs")
def get_jobs():
    """Return matching jobs as a JSON array sorted newest first."""
    city = request.args.get("city")
    q = request.args.get("q")
    jobs = load(DATA_PATH)
    return jsonify(search(jobs, city=city, role_contains=q)), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port)
