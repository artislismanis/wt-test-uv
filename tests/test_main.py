from wt_test_uv import main


def test_prints_greeting_by_default(capsys):
    main([])

    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"


def test_shout_prints_greeting_in_upper_case(capsys):
    main(["--shout"])

    assert capsys.readouterr().out == "HELLO FROM WT-TEST-UV!\n"
