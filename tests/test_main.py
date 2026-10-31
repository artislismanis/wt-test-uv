from wt_test_uv import main


def test_default_greeting(capsys):
    main([])
    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"


def test_upper_flag(capsys):
    main(["--upper"])
    assert capsys.readouterr().out == "HELLO FROM WT-TEST-UV!\n"
