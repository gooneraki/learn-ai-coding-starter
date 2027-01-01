from sloperator.runner import run_source


def test_comparison_before_equality():
    result = run_source("hallucinate(1 < 2 == ✅)✨")
    assert result.stderr == ""
    assert result.stdout == "✅\n"
