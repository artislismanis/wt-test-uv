from importlib.metadata import version

import pytest

from wt_test_uv import main


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == f"wt-test-uv {version('wt-test-uv')}"


def test_default_prints_hello(capsys):
    main([])
    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"
