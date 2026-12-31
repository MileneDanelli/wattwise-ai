def calculate_total_consumption(
    measurements: list[float],
) -> float:
    """Return the total energy used across the measured intervals in kWh."""
    if not measurements:
        raise ValueError("At least one energy measurement is required.")

    return sum(measurements)


def calculate_average_consumption(
    measurements: list[float],
) -> float:
    """Return the average energy used per equal interval in kWh."""
    total = calculate_total_consumption(measurements)
    return total / len(measurements)


def calculate_peak_consumption(
    measurements: list[float],
) -> float:
    """Return the highest energy use in a single interval in kWh."""
    if not measurements:
        raise ValueError("At least one energy measurement is required.")

    return max(measurements)
