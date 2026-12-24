# app-py

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv sync                # install
uv run src/App.py photo.jpg --width 160 --invert --output art.txt
uv run src/App.py --help   # all options
uv run pytest          # test
uv run ruff check      # lint
uv run ruff format     # format
```
