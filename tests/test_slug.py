from wt_test_uv.slug import slug


def test_slug_lowercases_and_hyphenates():
    assert slug("Hello, World!") == "hello-world"


def test_slug_collapses_separators_and_strips_ends():
    assert slug("  --Foo__Bar  ") == "foo-bar"


def test_slug_keeps_unicode_letters():
    assert slug("Café Déjà Vu") == "café-déjà-vu"


def test_slug_empty_string():
    assert slug("") == ""


def test_slug_only_separators():
    assert slug("!!!") == ""
