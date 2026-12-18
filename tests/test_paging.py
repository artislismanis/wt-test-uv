import pytest

from wt_test_uv.paging import paginate


def test_first_page():
    assert paginate([1, 2, 3, 4, 5], 1, 2) == [1, 2]


def test_partial_last_page():
    assert paginate([1, 2, 3, 4, 5], 3, 2) == [5]


def test_page_past_end():
    assert paginate([1, 2, 3, 4, 5], 4, 2) == []


def test_empty_items():
    assert paginate([], 1, 2) == []


@pytest.mark.parametrize("page", [0, -1])
def test_bad_page(page):
    with pytest.raises(ValueError):
        paginate([1, 2, 3], page, 2)


@pytest.mark.parametrize("size", [0, -1])
def test_bad_size(size):
    with pytest.raises(ValueError):
        paginate([1, 2, 3], 1, size)


def test_result_is_a_new_list():
    items = [1, 2, 3]
    result = paginate(items, 1, 3)
    result.append(4)
    assert items == [1, 2, 3]
