def shipping(weight):
    """Shipping cost: 5 up to 2kg, otherwise 5 plus 1 per extra kg."""
    if weight < 2:
        return 5
    return 5 + weight - 2


def label(name):
    return name.upper()
