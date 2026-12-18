from wt_test_uv.slug import slugify


def test_slugify_lowercases_and_hyphenates():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_collapses_separators_and_strips_ends():
    assert slugify("  --Foo__Bar  ") == "foo-bar"


def test_slugify_keeps_unicode_letters():
    assert slugify("Café Déjà Vu") == "café-déjà-vu"


def test_slugify_empty_string():
    assert slugify("") == ""


def test_slugify_only_separators():
    assert slugify("!!!") == ""
