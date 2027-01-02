# Sloperator

## Project layout

- `sloperator.py` is the CLI entry point.
- `sloperator/` contains the lexer, parser, evaluator, and runner.
- `tests/` contains the pytest suite.
- `examples/` contains SlopLang programs, and `playground/` contains the web playground.

## Validation

After any code changes, run `uv run ruff format` from the project root before running the validation checks.

Run all four commands from the project root:

```sh
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

To run only the comparison tests from the project root:

```sh
uv run pytest tests/test_comparisons.py
```

## Regression tests

Add a regression test in `tests/` whenever you fix a bug or change observable behavior. Use the smallest input that reproduces the issue and assert the expected result or error. For bug fixes, verify that the test fails before the fix and passes afterward.

## Language behavior

Consult the [SlopLang specification](docs/spec.md) for syntax and runtime behavior.
