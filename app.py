from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__, static_folder="static")


@app.route("/")
def index():
    # static/index.html を返す
    return send_from_directory("static", "index.html")


@app.route("/api/message", methods=["POST"])
def message():
    data = request.json
    text = data.get("text", "")
    return jsonify({"response": f"受け取りました: {text}"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
