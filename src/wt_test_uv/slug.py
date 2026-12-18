"""Turn free text into a slug."""

import re


def slugify(text: str) -> str:
    """Lowercase ``text``, join its alphanumeric runs with hyphens.

    Characters are classified with ``str.isalnum()``, so Unicode letters are
    kept and underscore is a separator.
    """
    separators = "".join(c if c.isalnum() else "-" for c in text.lower())
    return re.sub(r"-+", "-", separators).strip("-")
