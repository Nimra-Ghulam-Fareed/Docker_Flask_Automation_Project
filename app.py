
import os
from flask import Flask, jsonify

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "Automation Engineer Project")
APP_ENV = os.getenv("APP_ENV", "development")

# DATA_DIR = "/data"
DATA_DIR = os.getenv("DATA_DIR", "/data")
COUNTER_FILE = os.path.join(DATA_DIR, "visits.txt")

os.makedirs(DATA_DIR, exist_ok=True)


def get_visits():
    if not os.path.exists(COUNTER_FILE):
        return 0

    with open(COUNTER_FILE, "r") as file:
        return int(file.read())


def save_visits(count):
    with open(COUNTER_FILE, "w") as file:
        file.write(str(count))


@app.route("/")
def home():
    return jsonify({
        "application": APP_NAME,
        "environment": APP_ENV,
        "message": "Docker Volume Project Running!"
    })


@app.route("/visit")
def visit():
    count = get_visits() + 1
    save_visits(count)

    return jsonify({
        "total_visits": count
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
