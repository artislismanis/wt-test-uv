def total(prices, tax):
    """Sum of prices with tax added, where tax is a rate such as 0.2."""
    result = 0
    for price in prices:
        result += price
    return result * (1 + tax)
