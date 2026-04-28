from flask import Flask, request, jsonify, redirect, abort
from service import URLShortenerService
from db import init_db, get_connection
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

init_db()
conn = get_connection()
service = URLShortenerService(conn)


@app.route("/")
def home():
    return "URL Shortener is running 🚀"


@app.route("/shorten", methods=["POST"])
def shorten():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "Invalid request"}), 400

    url = data["url"]
    custom = data.get("custom_code")

    code = service.shorten(url, custom)

    return jsonify({
        "short_url": f"http://localhost:5000/{code}"
    }), 201


@app.route("/<code>", methods=["GET"])
def redirect_url(code):
    url = service.resolve(code)

    if not url:
        abort(404)

    return redirect(url)


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "URL not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
