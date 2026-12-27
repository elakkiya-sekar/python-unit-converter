import pytest
from converter import convert


def test_temperature_roundtrip():
    assert convert(0, "C", "F") == pytest.approx(32.0)
    assert convert(212, "F", "C") == pytest.approx(100.0)


def test_mismatch_raises():
    with pytest.raises(ValueError):
        convert(10, "km", "kg")


def test_absolute_zero_guard():
    with pytest.raises(ValueError):
        convert(-5, "K", "C")