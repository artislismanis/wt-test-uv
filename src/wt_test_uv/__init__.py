def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return text.upper() + "!"


def murmur(text: str) -> str:
    """Return the text in lower case, wrapped in parentheses."""
    return f"({text.lower()})"


def main() -> None:
    print("Hello from wt-test-uv!")
