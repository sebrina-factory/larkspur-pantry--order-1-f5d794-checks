from app.rules import HELPERS


def _f():
    assert 'calculate_missing_item_refund' in HELPERS, 'helper calculate_missing_item_refund is not registered'
    return HELPERS['calculate_missing_item_refund']['fn']


def test_calculate_missing_item_refund_example_0():
    assert _f()(**{'meal_price_cents': 1250, 'quantity': 1}) == 1250

def test_calculate_missing_item_refund_example_1():
    assert _f()(**{'meal_price_cents': 1000, 'quantity': 2}) == 2000

def test_calculate_missing_item_refund_example_2():
    assert _f()(**{'meal_price_cents': 0, 'quantity': 1}) == 0


# --- examiner's edge cases ---
def test_refund_single_item():
    assert _f()(meal_price_cents=1250, quantity=1) == 1250


def test_refund_multiple_items():
    assert _f()(meal_price_cents=1000, quantity=2) == 2000


def test_refund_zero_price():
    # price zero, any quantity should yield zero refund
    assert _f()(meal_price_cents=0, quantity=5) == 0


def test_refund_zero_quantity():
    # quantity zero, any price should yield zero refund
    assert _f()(meal_price_cents=500, quantity=0) == 0


def test_refund_boundary_quantity_one():
    # boundary just above zero
    assert _f()(meal_price_cents=999, quantity=1) == 999


def test_refund_large_values():
    # large integer values to ensure no overflow issues
    assert _f()(meal_price_cents=2_147_483_647, quantity=2) == 4_294_967_294


def test_refund_negative_quantity_raises():
    # negative quantity should be rejected (exception expected)
    try:
        _f()(meal_price_cents=1000, quantity=-1)
    except Exception as exc:
        assert isinstance(exc, ValueError)
    else:
        assert False, "Expected ValueError for negative quantity"


def test_refund_negative_price_raises():
    # negative price should be rejected (exception expected)
    try:
        _f()(meal_price_cents=-500, quantity=1)
    except Exception as exc:
        assert isinstance(exc, ValueError)
    else:
        assert False, "Expected ValueError for negative meal_price_cents"
