# app-py

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv sync                # install
uv run app-py          # run (needs a main() in src/app_py/App.py)
uv run pytest          # test
uv run ruff check      # lint
uv run ruff format     # format
```
