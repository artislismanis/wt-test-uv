from wt_test_uv.title_slug import title_case_slug


def test_title_case_slug_capitalises_each_word():
    assert title_case_slug("hello big world") == "Hello-Big-World"


def test_title_case_slug_keeps_unicode_letters():
    assert title_case_slug("Café Déjà Vu") == "Café-Déjà-Vu"


def test_title_case_slug_empty_string():
    assert title_case_slug("") == ""


def test_title_case_slug_follows_slug_separators():
    assert title_case_slug("  --foo__bar  ") == "Foo-Bar"
