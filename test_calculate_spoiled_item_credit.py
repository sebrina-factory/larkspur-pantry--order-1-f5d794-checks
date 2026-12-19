from app.rules import HELPERS


def _f():
    assert 'calculate_spoiled_item_credit' in HELPERS, 'helper calculate_spoiled_item_credit is not registered'
    return HELPERS['calculate_spoiled_item_credit']['fn']


def test_calculate_spoiled_item_credit_example_0():
    assert _f()(**{'meal_price_cents': 1500, 'has_photo': True}) == 1500

def test_calculate_spoiled_item_credit_example_1():
    assert _f()(**{'meal_price_cents': 1500, 'has_photo': False}) == 0

def test_calculate_spoiled_item_credit_example_2():
    assert _f()(**{'meal_price_cents': 850, 'has_photo': True}) == 850


# --- examiner's edge cases ---
def test_spoiled_credit_with_photo_standard():
    assert _f(meal_price_cents=1500, has_photo=True) == 1500


def test_spoiled_credit_without_photo_standard():
    assert _f(meal_price_cents=1500, has_photo=False) == 0


def test_spoiled_credit_with_photo_zero_price():
    assert _f(meal_price_cents=0, has_photo=True) == 0


def test_spoiled_credit_without_photo_zero_price():
    assert _f(meal_price_cents=0, has_photo=False) == 0


def test_spoiled_credit_with_photo_max_int():
    max_int = 2_147_483_647
    assert _f(meal_price_cents=max_int, has_photo=True) == max_int


def test_spoiled_credit_without_photo_max_int():
    max_int = 2_147_483_647
    assert _f(meal_price_cents=max_int, has_photo=False) == 0


def test_spoiled_credit_with_photo_negative_price():
    assert _f(meal_price_cents=-100, has_photo=True) == -100


def test_spoiled_credit_without_photo_negative_price():
    assert _f(meal_price_cents=-100, has_photo=False) == 0
