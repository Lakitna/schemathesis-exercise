"""Exercise 2"""

import schemathesis

schema = schemathesis.openapi.from_path("schema.openapi.yaml")
base_url = "http://127.0.0.1:5002"


@schemathesis.check
def requested_comic_matches(
    ctx: schemathesis.CheckContext,
    response: schemathesis.Response,
    case: schemathesis.Case,
):
    """The API must return the comic that was asked for.

    This is an advanced usecase and a great example of rule-based testing. If you
    don't quite get it yet, that's fine. In that case, just know this:
    You can add testing rules to Schemathesis.
    """
    if response.status_code != 200:
        # errors are handled by the built-in checks
        return

    requested_comic_id = case.path_parameters.get("comicId")
    if requested_comic_id is None:
        return

    response_body = response.json()
    actual_comic_id = response_body["num"]

    # TODO: if actual comic is not the requested comic,
    #       raise AssertionError(...) mentioning expected and actual.


@schema.parametrize()
def test_api(case: schemathesis.Case):
    case.call_and_validate(
        base_url=base_url,
        additional_checks=[requested_comic_matches],
    )
