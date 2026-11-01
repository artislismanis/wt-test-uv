import pytest

from wt_test_uv import main


@pytest.mark.parametrize(
    ("argv", "expected"),
    [
        (["Alice", "Bob"], "Hello, Alice!\nHello, Bob!\n"),
        (
            ["Carol", "Alice", "Bob"],
            "Hello, Carol!\nHello, Alice!\nHello, Bob!\n",
        ),
        (["Alice"], "Hello, Alice!\n"),
        (["Alice", "Alice"], "Hello, Alice!\nHello, Alice!\n"),
        ([], "Hello from wt-test-uv!\n"),
    ],
)
def test_main_output(capsys, argv, expected):
    main(argv)
    assert capsys.readouterr().out == expected
