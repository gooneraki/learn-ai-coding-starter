# Sloperator

- In SlopLang fixtures, use `“…”` for strings and `—` for comments. End variable declarations, assignments, `ship`, and expression statements with `✨`. Never append it to a closing `}`. See `docs/spec.md`.
- OpenCode’s `run_slop` and the playground both execute the CLI. To lex and parse without running a program, use `uv run sloperator.py --check examples/fib.slop`.
- For escape changes, compare `examples/tab.slop` through the CLI and `sloperator.runner.run_source` in separate processes. The CLI overrides `scanner.ESCAPES["t"]` with a tab; the scanner defaults to a literal `t`.

## Verification

- The `validate` skill runs `uv run pytest`, `uv run ruff format --check`, then `uv run ruff check` from the root. Run `uv run ty check` separately.
- `tests/test_examples.py` runs every `examples/*.slop` via `run_source`. It checks only for exit 0, empty stderr, and nonempty stdout. Test exact output separately.
- Select one example test by filename stem: `uv run pytest 'tests/test_examples.py::test_example_runs_cleanly[fib]'`.
