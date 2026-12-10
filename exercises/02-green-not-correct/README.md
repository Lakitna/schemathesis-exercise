# Exercise 2 - Green is not the same as correct

In Exercise 1, Schemathesis found every bug because each one broke the
contract. This API has a real, user-visible bug and Schemathesis's
built-in checks are completely silent about it. Let's find out why.

## 1. Start the API

Open a terminal in `exercises/02-green-not-correct`:

- Right-click the folder in the VS Code Explorer and choose
  `Open in Integrated Terminal`, or
- Open a terminal at the repo root and run
  `cd exercises/02-green-not-correct`.

Rename this terminal tab to `api` (right-click the tab > `Rename`).

```shell
uv run py app.py
```

Keep this terminal open - you can watch requests stream by.

## 2. Run Schemathesis

Open a second terminal in the same folder (`exercises/02-green-not-correct`) and
rename its tab to `schemathesis`. A new terminal starts at the repo root, so
right-click the folder again or run `cd exercises/02-green-not-correct` here too.

```shell
uv run st run ./schema.openapi.yaml --url http://127.0.0.1:5002
```

Should be green. The schema is precise - every status code documented,
typed fields, required properties. Nothing to complain about.

## 3. Test it like a user

```shell
curl http://127.0.0.1:5002/1/info
curl http://127.0.0.1:5002/2/info
```

What is wrong here?

Why did Schemathesis not catch it?

## 4. Teach Schemathesis what you know

Open `test_api.py`. It runs the same test as `st run`, but in pytest, and it
registers one extra check of yours via `additional_checks`. The check function
is a skeleton: fill in the `TODO` so the API must return the comic that was
requested.

```shell
uv run pytest test_api.py -vv
```
