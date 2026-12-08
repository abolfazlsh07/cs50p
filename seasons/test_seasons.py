from datetime import date

from seasons import minutes_since_birth


def test_minutes_since_birth():
    assert minutes_since_birth(date(2024, 1, 1)) == (date.today() - date(2024, 1, 1)).days * 1440