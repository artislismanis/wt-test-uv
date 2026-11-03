from wt_test_uv import main


def test_main_prints_friendly_message(capsys):
    main()
    assert capsys.readouterr().out == "Hello from wt-test-uv! Have a nice day.\n"
