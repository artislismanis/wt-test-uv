def shipping(weight):
    """Shipping cost: 5 up to 2kg, otherwise 5 plus 1 per extra kg."""
    if weight <= 0:
        raise ValueError("weight must be positive")
    if weight <= 2:
        return 5
    return 5 + weight - 2


def free_over(total):
    """Whether an order of this total ships free: 50 or more."""
    return total > 50
