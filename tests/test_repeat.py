import pytest

from wt_test_uv import repeat


def test_repeat_multiple():
    assert repeat("hi", 3) == "hi hi hi"


def test_repeat_once():
    assert repeat("hi", 1) == "hi"


def test_repeat_empty_string():
    assert repeat("", 3) == "  "


def test_repeat_zero_raises():
    with pytest.raises(ValueError):
        repeat("hi", 0)


def test_repeat_negative_raises():
    with pytest.raises(ValueError):
        repeat("hi", -1)
