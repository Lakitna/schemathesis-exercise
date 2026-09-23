"""Exercise 1"""

import json

from flask import Flask, Response, jsonify, request
from werkzeug.exceptions import HTTPException

app = Flask(__name__)

COMICS = [
    {
        "num": 1,
        "title": "Barrel - Part 1",
        "safe_title": "Barrel - Part 1",
        "year": "1997",
        "month": "1",
        "day": "1",
        "img": "https://imgs.xkcd.com/comics/barrel_c_(part_1).png",
        "alt": "...don't get shot.",
        "link": "",
        "news": "",
        "transcript": "",
    },
    {
        "num": 2,
        "title": "Pet Peeve",
        "safe_title": "Pet Peeve",
        "year": "1997",
        "month": "1",
        "day": "2",
        "img": "https://imgs.xkcd.com/comics/pet_peeve.png",
        "alt": "What the hell, Mom? Dad's dead!",
        "link": "",
        "news": "",
        "transcript": "",
    },
    {
        "num": 3,
        "title": "Gastro Drive",
        "safe_title": "Gastro Drive",
        "year": "1997",
        "month": "1",
        "day": "3",
        "img": "https://imgs.xkcd.com/comics/gastro_drive.png",
        "alt": "It's like a whole other dimension.",
        "link": "",
        "news": "",
        "transcript": "",
    },
]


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
    # 4xx
    return problem(err.code, err.name, instance=request.path)


@app.errorhandler(Exception)
def handle_unexpected(err: Exception):
    # 500
    print("ERR: " + str(err))
    return problem(500, "Internal Server Error", instance=request.path)


@app.get("/comics")
def list_comics():
    raw_limit = request.args.get("limit", "10")
    try:
        limit = int(raw_limit)
    except ValueError:
        return problem(422, title="Limit must be an integer", instance=request.path)

    comic_list = COMICS[0:limit]
    return jsonify(comic_list)


@app.get("/comics/<comic_id>")
def get_comic(comic_id):
    try:
        cid = int(comic_id)
    except ValueError:
        return problem(400, title="Comic ID must be an integer", instance=request.path)

    if cid < 1:
        return problem(400, "Comic ID too low", instance=request.path)
    if cid > 3000:
        return problem(404, title="Comic not found", instance=request.path)

    comic = COMICS[cid % len(COMICS)]
    if cid == 1:
        # TODO: Figure out why this is here
        comic["year"] = int(comic["year"])

    return jsonify(comic)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
