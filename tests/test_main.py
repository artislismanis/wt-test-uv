from wt_test_uv import main


def test_loud_flag_uppercases_output(capsys):
    main(["--loud"])
    assert capsys.readouterr().out == "HELLO FROM WT-TEST-UV!\n"
