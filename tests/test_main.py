from wt_test_uv import main


def test_default_greeting(capsys):
    main([])
    assert capsys.readouterr().out == "Hello from wt-test-uv!\n"


def test_whisper_greeting_is_lower_case(capsys):
    main(["--whisper"])
    assert capsys.readouterr().out == "hello from wt-test-uv!\n"
