import pytest

from jar import Jar


def test_init_and_capacity():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0
    with pytest.raises(ValueError):
        Jar(-1)


def test_deposit_and_withdraw():
    jar = Jar(5)
    jar.deposit(3)
    assert jar.size == 3
    assert str(jar) == "🍪🍪🍪"
    jar.withdraw(2)
    assert jar.size == 1


def test_capacity_and_underflow():
    jar = Jar(2)
    with pytest.raises(ValueError):
        jar.deposit(3)
    with pytest.raises(ValueError):
        jar.withdraw(1)