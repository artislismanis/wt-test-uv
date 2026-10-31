from wt_test_uv import main


def test_default_greeting(capsys):
    main([])
    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"


def test_name_option(capsys):
    main(["--name", "Alice"])
    assert capsys.readouterr().out == "Hello from Alice!\n"
