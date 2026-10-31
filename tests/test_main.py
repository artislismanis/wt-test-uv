from wt_test_uv import GREETING, main


def test_default_prints_greeting(capsys):
    main([])
    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"


def test_count_prints_length_only(capsys):
    main(["--count"])
    assert capsys.readouterr().out == "22\n"


def test_count_matches_greeting_length(capsys):
    main(["--count"])
    assert capsys.readouterr().out == f"{len(GREETING)}\n"
