import pytest

from numb3rs import validate


@pytest.mark.parametrize(
    "address",
    ["0.0.0.0", "127.0.0.1", "255.255.255.255"],
)
def test_valid_addresses(address):
    assert validate(address)


@pytest.mark.parametrize(
    "address",
    ["256.0.0.1", "1.2.3", "1.2.3.4.5", "cat.2.3.4", "1..3.4"],
)
def test_invalid_addresses(address):
    assert not validate(address)