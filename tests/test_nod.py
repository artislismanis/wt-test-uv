from wt_test_uv import nod


def test_nod_world():
    assert nod("World") == "Nods at World"


def test_nod_other_name():
    assert nod("Artis") == "Nods at Artis"


def test_nod_empty_string():
    assert nod("") == "Nods at "
