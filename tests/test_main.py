from wt_test_uv import main


def test_default_output(capsys):
    main([])
    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"


def test_shout_output(capsys):
    main(["--shout"])
    assert capsys.readouterr().out == "HELLO FROM WT-TEST-UV!\n"
