from wt_test_uv import shout


def test_shout_lowercase():
    assert shout("hello") == "HELLO!"


def test_shout_mixed_case():
    assert shout("Artis") == "ARTIS!"


def test_shout_empty_string():
    assert shout("") == "!"


def test_shout_existing_exclamation():
    assert shout("hi!") == "HI!!"
