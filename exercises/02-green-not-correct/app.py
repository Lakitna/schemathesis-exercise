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


@app.get("/<comic_id>/info")
def comic(comic_id):
    """
    Handle GET calls to `/<comic_id>/info`

    When a user makes a call to `GET /614/info`, this function handles it. What this function
    returns is the response to the user.

    The `<comic_id>` in the request path is stored in the `comic_id` variable as a string.
    """
    try:
        # Convert from str to int
        comic_id = int(comic_id)
    except ValueError:
        return problem(
            status=400,
            title="Comic ID must be an integer",
            instance=request.path,
        )

    if comic_id < 1:
        return problem(
            status=400,
            title="Comic ID too low",
            instance=request.path,
        )
    if comic_id > 3000:
        return problem(
            status=404,
            title="Comic not found",
            instance=request.path,
        )

    return jsonify(COMIC)


@app.errorhandler(HTTPException)
def handle_http(err: HTTPException):
    """
    Error handler for all known errors.

    This function is called when we need to return a functional error message. What this function
    returns is the response to the user.
    """
    return problem(err.code, err.name, instance=request.path)


@app.errorhandler(Exception)
def handle_unexpected(_):
    """
    Error handler for 500 errors.

    This function is called if all is lost and we have literally 0 other options. All that's we can
    still do is tell the user 'something went wrong on our end'. What this function returns is
    the response to the user.
    """
    return problem(500, "Internal Server Error", instance=request.path)


def problem(status, title, **kwargs) -> Response:
    """
    RFC 7807 application/problem+json error body.

    RFC 7807: A standardized way of returning a API errors. Also known as 'Problem JSON'.
    """
    body = {"status": status, "title": title, **kwargs}
    return Response(
        json.dumps(body, indent=2) + "\n",
        status,
        mimetype="application/problem+json",
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002)
