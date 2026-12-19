from app.rules import HELPERS


def _f():
    assert 'check_cutoff_tuesday_box' in HELPERS, 'helper check_cutoff_tuesday_box is not registered'
    return HELPERS['check_cutoff_tuesday_box']['fn']


def test_check_cutoff_tuesday_box_example_0():
    assert _f()(**{'request_day': 'Saturday', 'request_hour': 12}) == True

def test_check_cutoff_tuesday_box_example_1():
    assert _f()(**{'request_day': 'Sunday', 'request_hour': 17}) == True

def test_check_cutoff_tuesday_box_example_2():
    assert _f()(**{'request_day': 'Sunday', 'request_hour': 19}) == False

def test_check_cutoff_tuesday_box_example_3():
    assert _f()(**{'request_day': 'Monday', 'request_hour': 10}) == False


# --- examiner's edge cases ---
def test_before_cutoff_day_before_hour():
    # Saturday is the day before the cutoff; any hour should be accepted
    assert _f(request_day="Saturday", request_hour=23) is True


def test_before_cutoff_day_midnight():
    # Saturday at midnight is also before the cutoff
    assert _f(request_day="Saturday", request_hour=0) is True


def test_on_cutoff_day_before_hour():
    # Sunday before 18:00 is still before the cutoff
    assert _f(request_day="Sunday", request_hour=17) is True


def test_on_cutoff_day_at_exact_hour():
    # Exactly at 18:00 on Sunday is *not* before the cutoff
    assert _f(request_day="Sunday", request_hour=18) is False


def test_on_cutoff_day_after_hour():
    # Any time after 18:00 on Sunday is after the cutoff
    assert _f(request_day="Sunday", request_hour=19) is False


def test_day_after_cutoff():
    # Monday is after the cutoff day; should be rejected
    assert _f(request_day="Monday", request_hour=0) is False


def test_zero_hour_on_cutoff_day():
    # Sunday at 00:00 is well before the cutoff hour
    assert _f(request_day="Sunday", request_hour=0) is True
