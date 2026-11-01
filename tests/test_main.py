import pytest

from wt_test_uv import main


@pytest.mark.parametrize("flag", ["-q", "--quiet"])
def test_quiet_suppresses_greeting(flag, capsys):
    main([])
    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"

    main([flag])
    assert capsys.readouterr().out == ""
