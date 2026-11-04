from wt_test_uv import shrug


def test_shrug_name():
    assert shrug("Artis") == "Shrugs at Artis"


def test_shrug_empty_string():
    assert shrug("") == "Shrugs at "


def test_shrug_multi_word():
    assert shrug("the world") == "Shrugs at the world"
