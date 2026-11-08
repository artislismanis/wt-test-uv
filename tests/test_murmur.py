from wt_test_uv import murmur


def test_murmur_lowercase():
    assert murmur("hello") == "(hello)"


def test_murmur_mixed_case():
    assert murmur("Hi") == "(hi)"


def test_murmur_empty_string():
    assert murmur("") == "()"


def test_murmur_existing_parentheses():
    assert murmur("(Hi)") == "((hi))"
