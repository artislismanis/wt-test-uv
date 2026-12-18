def paginate(items, page, size):
    """Return page `page` (counting from 1) of `items` as a new list."""
    if page < 1:
        raise ValueError("page must be 1 or more")
    if size < 1:
        raise ValueError("size must be 1 or more")
    start = (page - 1) * size
    if start + size > len(items):
        return []
    return list(items[start : start + size])
