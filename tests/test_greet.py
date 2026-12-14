from wt_test_uv import greet


def test_greet_world():
    assert greet("World") == "Hello, World!"


def test_greet_other_name():
    assert greet("Artis") == "Hello, Artis!"


def test_greet_empty_string():
    assert greet("") == "Hello, !"


def test_greet_strips_surrounding_spaces():
    assert greet("  Ann ") == "Hello, Ann!"


def test_greet_unicode_name():
    assert greet("Zoë") == "Hello, Zoë!"
