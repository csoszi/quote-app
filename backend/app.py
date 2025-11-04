from flask import Flask, jsonify
import random

app = Flask(__name__)

quotes = [
    "Keep it simple.",
    "Kubernetes is love.",
    "Containers all the way down!",
    "Automate everything!"
]

@app.route("/api/quote")
def quote():
    return jsonify({"quote": random.choice(quotes)})

@app.route("/health")
def health():
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
