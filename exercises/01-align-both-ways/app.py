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


@app.get("/comics")
def list_comics():
    """
    Handle GET calls to `/comics`

    When a user makes a call to `GET /comics`, this function handles it. What this function
    returns is the response to the user.

    Anything that the user sends with their request is in the `request` variable.
    """
    raw_limit = request.args.get("limit", "10")
    try:
        limit = int(raw_limit)
    except ValueError:
        return problem(422, title="Limit must be an integer", instance=request.path)

    comic_list = COMICS[0:limit]
    return jsonify(comic_list)


@app.get("/comics/<comic_id>")
def get_comic(comic_id):
    """
    Handle GET calls to `/comics/<comic_id>`

    When a user makes a call to `GET /comics/123`, this function handles it. What this function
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

    # Get a single comic from the list of comics.
    comic = COMICS[comic_id % len(COMICS)]
    if comic_id == 1:
        # TODO: Figure out why this is here (2014-05-22)
        comic["year"] = int(comic["year"])

    return jsonify(comic)


@app.errorhandler(HTTPException)
def handle_http(err: HTTPException):
    """
    Error handler for all known errors.

    This function is called when we need to return a functional error message. What this function
    returns is the response to the user.
    """
    return problem(err.code, err.name, instance=request.path)


@app.errorhandler(Exception)
def handle_unexpected(err: Exception):
    """
    Error handler for 500 errors.

    This function is called if all is lost and we have literally 0 other options. All that's we can
    still do is tell the user 'something went wrong on our end'. What this function returns is
    the response to the user.
    """
    print("ERR: " + str(err))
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
    app.run(host="127.0.0.1", port=5001, debug=True)
