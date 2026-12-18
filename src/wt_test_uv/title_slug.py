"""Turn free text into a title-cased slug."""

from wt_test_uv.slug import slug


def title_case_slug(text: str) -> str:
    """Return ``slug(text)`` with each hyphen-separated word capitalised."""
    return "-".join(word.capitalize() for word in slug(text).split("-"))
