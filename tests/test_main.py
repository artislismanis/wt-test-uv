import pytest

from wt_test_uv import main


def test_shout_uppercases_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    main(["--shout"])
    assert capsys.readouterr().out == "HELLO FROM WT-TEST-UV!\n"
