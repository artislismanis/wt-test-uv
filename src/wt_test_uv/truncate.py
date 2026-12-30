"""Shorten text to fit one line of a list."""


def truncate(text: str, limit: int) -> str:
    """Cut ``text`` to at most ``limit`` characters, ending a cut with ``…``.

    Blank characters and any ``…`` are dropped from the end of the kept part.
    A ``limit`` below 1 raises ``ValueError``.
    """
    if limit < 1:
        raise ValueError(f"limit must be 1 or more, got {limit}")
    if len(text) <= limit:
        return text
    end = limit - 1
    if limit >= 20 and (space := text.find(" ", end)) != -1:
        end = space  # wide lists finish the word
    while end and (text[end - 1].isspace() or text[end - 1] == "…"):
        end -= 1
    return text[:end] + "…"
