"""Check whether every sensor temperature is within an inclusive range."""


def all_sensors_in_range(readings: list[float], low: float, high: float) -> bool:
    """Return True if every reading is between low and high (inclusive)."""
    return all(_in_range(value, low, high) for value in readings)


def _in_range(value: float, low: float, high: float) -> bool:
    return low <= value <= high
