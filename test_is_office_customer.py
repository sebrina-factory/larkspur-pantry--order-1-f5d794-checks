from app.rules import HELPERS


def _f():
    assert 'is_office_customer' in HELPERS, 'helper is_office_customer is not registered'
    return HELPERS['is_office_customer']['fn']


def test_is_office_customer_example_0():
    assert _f()(**{'customer_id': 'office-12345'}) == True

def test_is_office_customer_example_1():
    assert _f()(**{'customer_id': 'residential-987'}) == False

def test_is_office_customer_example_2():
    assert _f()(**{'customer_id': 'office-abc'}) == True

def test_is_office_customer_example_3():
    assert _f()(**{'customer_id': 'user-office-1'}) == False


# --- examiner's edge cases ---
def test_office_prefix_exact():
    assert _f()(customer_id="office-") is True


def test_office_prefix_long():
    assert _f()(customer_id="office-12345") is True


def test_office_prefix_with_special_chars():
    assert _f()(customer_id="office-!@#") is True


def test_office_prefix_multiple():
    assert _f()(customer_id="office-office-1") is True


def test_non_office_prefix_inside_string():
    assert _f()(customer_id="user-office-1") is False


def test_non_office_prefix_similar_case():
    assert _f()(customer_id="Office-123") is False


def test_non_office_prefix_other():
    assert _f()(customer_id="residential-987") is False


def test_non_office_prefix_partial():
    assert _f()(customer_id="myoffice-123") is False


def test_empty_string():
    assert _f()(customer_id="") is False
