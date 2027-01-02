---
name: create-test-program
description: Create a SlopLang example for a requested language feature and add an exact-output pytest test.
---

# Create a test program

Work from the project root. If the user hasn't specified a language feature, ask which feature to demonstrate.

1. Read `docs/spec.md` to determine the feature's syntax, behavior, and expected output. Check `examples/` and `tests/test_examples.py` for project conventions.
2. Write a small, deterministic program in `examples/<feature>.slop`. Choose a descriptive, unused filename. Use `hallucinate` to make the feature's behavior visible.
3. Add a test to `tests/test_example_outputs.py`, creating the file if needed. Preserve existing tests. Read the actual example as UTF-8 using `Path(__file__).resolve().parent.parent / "examples" / "<feature>.slop"` and pass its contents to `run_source` from `sloperator.runner`.
4. Assert `result.exit_code == 0`, `result.stderr == ""`, and `result.stdout == expected`. Write the expected string from the specification, including all spaces and trailing newlines. Never strip whitespace or generate the expectation from the interpreter's output.
5. Run `uv run ruff format`, then `uv run pytest tests/test_example_outputs.py` and the `validate` skill. Report the example path, expected output, and check results. If the interpreter disagrees with the specification, report the discrepancy and keep the assertion intact.
