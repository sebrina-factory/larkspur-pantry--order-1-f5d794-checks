from app.rules import HELPERS


def _f():
    assert 'check_cutoff_thursday_box' in HELPERS, 'helper check_cutoff_thursday_box is not registered'
    return HELPERS['check_cutoff_thursday_box']['fn']


def test_check_cutoff_thursday_box_example_0():
    assert _f()(**{'request_day': 'Monday', 'request_hour': 10}) == True

def test_check_cutoff_thursday_box_example_1():
    assert _f()(**{'request_day': 'Tuesday', 'request_hour': 17}) == True

def test_check_cutoff_thursday_box_example_2():
    assert _f()(**{'request_day': 'Tuesday', 'request_hour': 18}) == False

def test_check_cutoff_thursday_box_example_3():
    assert _f()(**{'request_day': 'Wednesday', 'request_hour': 9}) == False


# --- examiner's edge cases ---
def test_monday_any_hour_is_true():
    assert _f()(request_day="Monday", request_hour=0) is True
    assert _f()(request_day="Monday", request_hour=12) is True
    assert _f()(request_day="Monday", request_hour=23) is True


def test_tuesday_before_cutoff_hour_is_true():
    assert _f()(request_day="Tuesday", request_hour=0) is True
    assert _f()(request_day="Tuesday", request_hour=17) is True
    assert _f()(request_day="Tuesday", request_hour=17) is True


def test_tuesday_at_cutoff_hour_is_false():
    assert _f()(request_day="Tuesday", request_hour=18) is False


def test_tuesday_after_cutoff_hour_is_false():
    assert _f()(request_day="Tuesday", request_hour=19) is False
    assert _f()(request_day="Tuesday", request_hour=23) is False


def test_wednesday_any_hour_is_false():
    assert _f()(request_day="Wednesday", request_hour=0) is False
    assert _f()(request_day="Wednesday", request_hour=12) is False
    assert _f()(request_day="Wednesday", request_hour=23) is False


def test_thursday_any_hour_is_false():
    assert _f()(request_day="Thursday", request_hour=0) is False
    assert _f()(request_day="Thursday", request_hour=12) is False
    assert _f()(request_day="Thursday", request_hour=23) is False


def test_boundary_day_before_cutoff():
    # Day before cutoff (Monday) at the exact hour of the cutoff (18) should still be True
    assert _f()(request_day="Monday", request_hour=18) is True


def test_boundary_day_after_cutoff():
    # Day after cutoff (Wednesday) at the exact hour of the cutoff (18) should be False
    assert _f()(request_day="Wednesday", request_hour=18) is False


def test_zero_hour_cases():
    # Zero hour on the cutoff day (Tuesday) is before the cutoff time
    assert _f()(request_day="Tuesday", request_hour=0) is True
    # Zero hour on a day after the cutoff (Wednesday) is still after the cutoff deadline
    assert _f()(request_day="Wednesday", request_hour=0) is False
