import pytest

from plates import is_valid


@pytest.mark.parametrize("plate", ["CS50", "AAA222", "XYZ123"])
def test_valid_plates(plate):
    assert is_valid(plate)


@pytest.mark.parametrize("plate", ["A", "A12345", "CS05", "CS50P", "PI3.14", "CS 50"])
def test_invalid_plates(plate):
    assert not is_valid(plate)