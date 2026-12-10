# Schemathesis demo

1. Open a terminal in the `demo` folder

   From the repo root:

   ```shell
   cd demo
   ```

   Then open it in VS Code, if you want to:

   ```shell
   code .
   ```

2. Show OpenAPI Schema

   ```plain
   ./api/xkcd/schema.openapi.yaml
   ```

3. Start server

   ```shell
   uv run py -m api
   ```

   Keep this terminal open - the next steps need the server running.

4. Show the server working

   ```shell
   curl -v http://127.0.0.1:5000/info
   curl -v -H "Authorization: Bearer super-secret" http://127.0.0.1:5000/info
   curl -v -H "Authorization: Bearer super-secret" http://127.0.0.1:5000/614/info
   ```

5. Run Schemathesis in a second terminal, with the server log in view

   Open a second terminal in `demo` (right-click the folder > `Open in Integrated
   Terminal`, or `cd demo` from the repo root) and rename its tab to `schemathesis`.

   Note: Authorization in `./schemathesis.toml`

   ```shell
   uv run st run ./api/xkcd/schema.openapi.yaml --url http://127.0.0.1:5000
   ```

6. Run with pytest in that same second terminal

   ```shell
   uv run pytest test/xkcd.py -vv
   ```

   Show test file

   ```plain
   ./test/xkcd.py
   ```

## Fix the bug

Comment out the following line

```log
./api/xkcd/__init__.py:85
```
