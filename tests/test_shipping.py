from wt_test_uv.shipping import shipping


def test_up_to_two_kilos():
    assert shipping(2) == 5


def test_over_two_kilos():
    assert shipping(3) == 6
