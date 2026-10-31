import pytest

from wt_test_uv import main

GREETING = "Hello from wt-test-uv!"


def test_default_prints_once(capsys):
    main([])
    assert capsys.readouterr().out == f"{GREETING}\n"


def test_repeat_prints_n_times(capsys):
    main(["--repeat", "3"])
    assert capsys.readouterr().out == f"{GREETING}\n" * 3


@pytest.mark.parametrize("value", ["0", "-1", "abc"])
def test_invalid_repeat_exits_with_usage_error(value, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--repeat", value])
    assert exc.value.code == 2
    assert capsys.readouterr().out == ""
