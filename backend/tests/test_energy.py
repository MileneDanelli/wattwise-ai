import pytest

from wattwise.energy import (
    calculate_average_consumption,
    calculate_peak_consumption,
    calculate_total_consumption,
)


def test_total_consumption_adds_hourly_readings() -> None:
    measurements = [0.5, 1.25, 0.75]

    result = calculate_total_consumption(measurements)

    assert result == 2.5


def test_total_consumption_accepts_zero_readings() -> None:
    assert calculate_total_consumption([0.0, 0.0]) == 0.0


def test_total_consumption_rejects_missing_readings() -> None:
    with pytest.raises(ValueError):
        calculate_total_consumption([])


def test_average_consumption_counts_hours_with_zero_use() -> None:
    measurements = [0.0, 2.0, 1.0]

    assert calculate_average_consumption(measurements) == 1.0


def test_average_consumption_rejects_missing_readings() -> None:
    with pytest.raises(ValueError):
        calculate_average_consumption([])


def test_peak_consumption_returns_highest_hourly_reading() -> None:
    measurements = [0.0, 2.0, 1.0]

    assert calculate_peak_consumption(measurements) == 2.0


def test_peak_consumption_rejects_missing_readings() -> None:
    with pytest.raises(ValueError):
        calculate_peak_consumption([])
