from wt_test_uv import mumble


def test_mumble_lowercase():
    assert mumble("hello") == "hll"


def test_mumble_mixed_case():
    assert mumble("Artis") == "rts"


def test_mumble_uppercase_vowels():
    assert mumble("AEIOU") == ""


def test_mumble_empty_string():
    assert mumble("") == ""


def test_mumble_keeps_other_characters():
    assert mumble("Hi, there!") == "h, thr!"
