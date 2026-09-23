# Exercise 1 - Align both ways

The claim we are testing today:

> Schemathesis runs your API against its own contract and forces the two to agree.

This folder contains a small comics API (`app.py`) and its schema
(`schema.openapi.yaml`). They disagree in **four** places. Schemathesis will
find all four - your job is to fix them. Some things should be fixed in code,
some in the schema.

## 1. Start the API

Open a new command line in the current folder (`./exercises/01-align-both-ways`).

```shell
uv run py app.py
```

Keep this terminal open - you can watch requests stream by.

## 2. Run Schemathesis

Open a second command line in the current folder (`./exercises/01-align-both-ways`).

```shell
uv run st run ./schema.openapi.yaml --url http://127.0.0.1:5001
```

Note: Schemathesis will stop when it finds the first error. You can disable this
behavior by adding `--continue-on-failure` to the end of the command.

## 3. Triage the failures

For each failure in the report, note:

|     | What is wrong? | Fix in code or in schema? |
| --- | -------------- | ------------------------- |
| 1   |                |                           |
| 2   |                |                           |
| 3   |                |                           |
| 4   |                |                           |

Hints for reading the report:

- Each failure names its check (e.g. `not_a_server_error`). The check tells you
  _what kind_ of contract was broken.
- The `Reproduce with:` block shows the exact request that triggered it.
- A failure means code and schema disagree - it does **not** automatically mean
  the code is guilty. Ask: which one describes what the API _should_ do?

## 4. Fix and re-run

### If you're comfortable reading code

Apply your fixes (edit `app.py` and/or `schema.openapi.yaml`) and re-run until
the report is green. A green run now means: implementation and contract
agree.

### If you're not comfortable reading code

Apply fixes to the schema (`schema.openapi.yaml`) and re-run until all schema
errors are resolved. Write basic bug stories for the code fixes.
