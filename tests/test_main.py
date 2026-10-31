from wt_test_uv import greeting, main


def test_default_greeting(capsys):
    main([])
    assert capsys.readouterr().out == greeting() + "\n"


def test_reverse_greeting(capsys):
    main(["--reverse"])
    assert capsys.readouterr().out == "!vu-tset-tw morf olleH\n"


def test_reverse_twice_is_original(capsys):
    main(["--reverse"])
    out = capsys.readouterr().out.strip()
    assert out[::-1] == greeting()
