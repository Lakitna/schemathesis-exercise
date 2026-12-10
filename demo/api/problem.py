import json

from flask import Response


def problem(status, title, type=None, detail=None, instance=None, **kwargs) -> Response:
    """
    RFC 7807 application/problem+json error body.

    RFC 7807: A standardized way of returning a API errors. Also known as 'Problem JSON'.
    """
    body = kwargs
    body["status"] = status
    body["title"] = title

    if type:
        body["type"] = type
    if detail:
        body["detail"] = detail
    if instance:
        body["instance"] = instance

    headers = {}

    return Response(
        # body,
        json.dumps(body, indent=2) + "\n",
        status,
        headers,
        mimetype="application/problem+json",
    )
