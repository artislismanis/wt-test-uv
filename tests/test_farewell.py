from wt_test_uv import farewell


def test_farewell_world():
    assert farewell("World") == "Goodbye, World!"


def test_farewell_other_name():
    assert farewell("Artis") == "Goodbye, Artis!"


def test_farewell_empty_string():
    assert farewell("") == "Goodbye, !"
