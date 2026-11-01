"""Splits a list into pages for the --page option."""


def page(items, number, size=10):
    start = (number - 1) * size
    return items[start:start + size]


def page_count(items, size=10):
    return -(-len(items) // size)


def last_page(items, size=10):
    return page_count(items, size)
