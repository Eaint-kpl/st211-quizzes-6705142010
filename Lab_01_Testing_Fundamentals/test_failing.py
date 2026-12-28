from calculator import add, divide


def test_this_will_fail():
    result = add(2, 2)
    # Originally expected 5 to demonstrate failure; now corrected.
    assert result == 4
