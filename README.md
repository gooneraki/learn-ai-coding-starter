# Sloperator

Sloperator is a tree-walking interpreter for SlopLang written in Python.

## Run and validate

```bash
uv run sloperator.py examples/fib.slop          # Run a program
uv run sloperator.py --check examples/fib.slop  # Check syntax only
uv run playground/server.py                     # Start the playground
```

## Development checks

```bash
uv run pytest               # Tests
uv run ruff format --check  # Formatting
uv run ruff check           # Linting
uv run ty check             # Type checking
```

Open the playground at <http://localhost:8080> after starting the server.

`--check` exits silently on success (`0`). Lexical or syntax errors return `1`;
invalid arguments or file read errors return `2`.

## Language reference

See the [SlopLang specification](docs/spec.md) and [example programs](examples/).
