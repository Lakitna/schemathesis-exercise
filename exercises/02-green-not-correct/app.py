"""Exercise 2 - Green is not the same as correct.

A tiny comics API. It answers every request with the SAME comic, no matter
which id you ask for. Everything it returns is perfectly schema-valid...

Start with:  uv run py app.py   (serves http://127.0.0.1:5002)
"""

import json

from flask import Flask, Response, jsonify, request
from werkzeug.exceptions import HTTPException

app = Flask(__name__)

COMIC = {
    "num": 614,
    "title": "Woodpecker",
    "safe_title": "Woodpecker",
    "year": "2009",
    "month": "7",
    "day": "24",
    "img": "https://imgs.xkcd.com/comics/woodpecker.png",
    "alt": "If you don't have an extension cord I can get that too.  Because we're friends!  Right?",
    "link": "",
    "news": "",
    "transcript": "",
}


def problem(status, title, **kwargs) -> Response:
    """RFC 7807 application/problem+json error body."""
    body = {"status": status, "title": title, **kwargs}
    return Response(
        json.dumps(body, indent=2) + "\n",
        status,
        mimetype="application/problem+json",
    )


@app.errorhandler(HTTPException)
def handle_http(err: HTTPException):
    return problem(err.code, err.name, instance=request.path)


@app.errorhandler(Exception)
def handle_unexpected(_):
    return problem(500, "Internal Server Error", instance=request.path)


@app.get("/<comic_id>/info")
def comic(comic_id):
    try:
        cid = int(comic_id)
    except ValueError:
        return problem(400, title="Comic ID must be an integer", instance=request.path)

    if cid < 1:
        return problem(400, title="Comic ID too low", instance=request.path)
    if cid > 3000:
        return problem(404, title="Comic not found", instance=request.path)

    return jsonify(COMIC)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002)
