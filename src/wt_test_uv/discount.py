def discount(total):
    """10% off orders of 100 or more."""
    if total <= 0:
        raise ValueError("total must be positive")
    if total >= 100:
        return total * 0.9
    return total
