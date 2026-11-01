from wt_test_uv import main


def test_yell_prints_uppercase(capsys):
    main(["--yell"])
    assert capsys.readouterr().out == "HELLO FROM WT-TEST-UV!\n"
