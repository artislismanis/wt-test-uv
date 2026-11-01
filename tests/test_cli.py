import pytest

from wt_test_uv import main


def test_team_accepts_comma_separated_list(capsys):
    main(["--team", "Ann,Bob"])
    assert capsys.readouterr().out


def test_greets_each_name_in_order(capsys):
    main(["--team", "Zed,Ann,Bob"])
    assert capsys.readouterr().out == "Hello, Zed!\nHello, Ann!\nHello, Bob!\n"


def test_trims_spaces(capsys):
    main(["--team", "Ann, Bob"])
    assert capsys.readouterr().out == "Hello, Ann!\nHello, Bob!\n"


def test_skips_empty_entries(capsys):
    main(["--team", "Ann,,Bob,"])
    assert capsys.readouterr().out == "Hello, Ann!\nHello, Bob!\n"


@pytest.mark.parametrize("value", ["", " , "])
def test_errors_when_no_names_remain(capsys, value):
    with pytest.raises(SystemExit) as exc:
        main(["--team", value])
    assert exc.value.code == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err


def test_without_team_output_unchanged(capsys):
    main([])
    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"
