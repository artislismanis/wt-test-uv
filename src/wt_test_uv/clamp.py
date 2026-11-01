"""Clamp helper (alpha): limit a value to a range."""


def clamp(value: float, low: float, high: float) -> float:
    """Return value limited to the range [low, high]."""
    if low > high:
        raise ValueError(f"low ({low}) must not be greater than high ({high})")
    return min(max(value, low), high)
