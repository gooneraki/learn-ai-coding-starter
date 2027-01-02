import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("“1” + “2”", "12"),
        ("“hello” + “ ” + “🌍”", "hello 🌍"),
        ("“” + “hello”", "hello"),
        ("“hello” + “”", "hello"),
    ],
)
def test_string_addition(expression: str, expected: str):
    result = run_source(f"hallucinate({expression})✨")

    assert result.exit_code == 0
    assert result.stdout == f"{expected}\n"
    assert result.stderr == ""


@pytest.mark.parametrize(
    ("expression", "types"),
    [
        ("“1” + 2", "string and number"),
        ("1 + “2”", "number and string"),
        ("“a” + ✅", "string and boolean"),
        ("❌ + “b”", "boolean and string"),
    ],
)
def test_string_addition_rejects_mixed_types(expression: str, types: str):
    result = run_source(f"hallucinate({expression})✨")

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == (
        "SlopLang runtime error at line 1: operands of '+' must both be numbers "
        f"or both be strings, got {types}\n"
    )
