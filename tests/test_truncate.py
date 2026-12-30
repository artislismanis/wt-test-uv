import random

import pytest

from wt_test_uv.truncate import truncate


@pytest.mark.parametrize(
    "text, limit",
    [("", 1), ("", 5), ("abc", 4), ("abcd", 4), ("ab  ", 4), ("ab ……", 5)],
)
def test_truncate_keeps_text_that_fits(text, limit):
    assert truncate(text, limit) == text


@pytest.mark.parametrize(
    "text, limit, expected",
    [
        ("abcdef", 4, "abc…"),
        ("ab cdef", 4, "ab…"),
        ("ab\tcdef", 4, "ab…"),
        ("ab\ncdef", 4, "ab…"),
        ("ab…cdef", 4, "ab…"),
        ("ab … …cdef", 7, "ab…"),
        ("a\tb\ncdefg", 6, "a\tb\nc…"),
        ("abcdef", 1, "…"),
        ("     abc", 4, "…"),
        ("a" * 19 + "bbbbbbbbbb tail", 20, "a" * 19 + "…"),
    ],
)
def test_truncate_cuts_longer_text(text, limit, expected):
    assert truncate(text, limit) == expected


@pytest.mark.parametrize("limit", [0, -3])
@pytest.mark.parametrize("text", ["", "ab", "abcdef" * 100])
def test_truncate_rejects_limit_below_one(text, limit):
    with pytest.raises(ValueError):
        truncate(text, limit)


def _cases():
    rng = random.Random(188)
    for _ in range(500):
        text = "".join(rng.choices("ab …\t\n", k=rng.randrange(40)))
        for limit in range(1, len(text) + 3):
            yield text, limit


def test_truncate_never_exceeds_limit():
    for text, limit in _cases():
        assert len(truncate(text, limit)) <= limit, (text, limit)


def test_truncate_second_run_changes_nothing():
    for text, limit in _cases():
        once = truncate(text, limit)
        assert truncate(once, limit) == once, (text, limit)
