from sloperator.runner import run_source


def test_call_as_argument_to_another_call():
    source = """
    clanker increment(x) {
        ship x + 1✨
    }
    clanker twice(x) {
        ship x * 2✨
    }
    hallucinate(twice(increment(20)))✨
    """
    result = run_source(source)

    assert result.exit_code == 0, result.stderr
    assert result.stdout == "42\n"
