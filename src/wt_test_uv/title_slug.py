"""Turn free text into a title-cased slug."""

from wt_test_uv.slug import slugify


def title_case_slug(text: str) -> str:
    """Return ``slugify(text)`` with each hyphen-separated word capitalised."""
    return "-".join(word.capitalize() for word in slugify(text).split("-"))
