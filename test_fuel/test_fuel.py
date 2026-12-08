import pytest

from fuel import convert, gauge


@pytest.mark.parametrize("fraction, expected", [("1/4", 25), ("1/2", 50), ("3/4", 75)])
def test_convert(fraction, expected):
    assert convert(fraction) == expected


@pytest.mark.parametrize("fraction", ["1/0", "5/4", "-1/4", "1.5/3"])
def test_convert_invalid(fraction):
    with pytest.raises((ValueError, ZeroDivisionError)):
        convert(fraction)


@pytest.mark.parametrize("percentage, expected", [(0, "E"), (1, "E"), (99, "F"), (100, "F"), (50, "50%")])
def test_gauge(percentage, expected):
    assert gauge(percentage) == expected