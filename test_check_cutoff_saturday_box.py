from app.rules import HELPERS


def _f():
    assert 'check_cutoff_saturday_box' in HELPERS, 'helper check_cutoff_saturday_box is not registered'
    return HELPERS['check_cutoff_saturday_box']['fn']


def test_check_cutoff_saturday_box_example_0():
    assert _f()(**{'request_day': 'Wednesday', 'request_hour': 14}) == True

def test_check_cutoff_saturday_box_example_1():
    assert _f()(**{'request_day': 'Thursday', 'request_hour': 17}) == True

def test_check_cutoff_saturday_box_example_2():
    assert _f()(**{'request_day': 'Thursday', 'request_hour': 18}) == False

def test_check_cutoff_saturday_box_example_3():
    assert _f()(**{'request_day': 'Friday', 'request_hour': 11}) == False


# --- examiner's edge cases ---
def test_wednesday_midday_is_allowed():
    assert _f()(request_day="Wednesday", request_hour=14) is True


def test_wednesday_midnight_is_allowed():
    assert _f()(request_day="Wednesday", request_hour=0) is True


def test_wednesday_last_hour_is_allowed():
    assert _f()(request_day="Wednesday", request_hour=23) is True


def test_thursday_before_cutoff_hour_is_allowed():
    assert _f()(request_day="Thursday", request_hour=17) is True


def test_thursday_at_midnight_is_allowed():
    assert _f()(request_day="Thursday", request_hour=0) is True


def test_thursday_exact_cutoff_hour_is_rejected():
    assert _f()(request_day="Thursday", request_hour=18) is False


def test_thursday_one_hour_past_cutoff_is_rejected():
    assert _f()(request_day="Thursday", request_hour=19) is False


def test_thursday_last_hour_is_rejected():
    assert _f()(request_day="Thursday", request_hour=23) is False


def test_friday_any_hour_is_rejected():
    assert _f()(request_day="Friday", request_hour=11) is False


def test_friday_midnight_is_rejected():
    assert _f()(request_day="Friday", request_hour=0) is False


def test_saturday_any_hour_is_rejected():
    assert _f()(request_day="Saturday", request_hour=12) is False
