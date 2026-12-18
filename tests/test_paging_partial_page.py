from wt_test_uv.paging import paginate


def test_partial_last_page_is_included():
    assert paginate([1, 2, 3, 4, 5], 3, 2) == [5]


def test_partial_only_page():
    assert paginate([1, 2, 3], 1, 5) == [1, 2, 3]
