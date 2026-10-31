import pytest

from wt_test_uv import greet


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("World", "Hello, World!"),
        ("Artis", "Hello, Artis!"),
    ],
)
def test_greet(name: str, expected: str) -> None:
    assert greet(name) == expected
