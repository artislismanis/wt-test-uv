def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return text.upper() + "!"


def shrug(name: str) -> str:
    """Return a shrug directed at ``name``."""
    return f"Shrugs at {name}"


def main() -> None:
    print("Hello from wt-test-uv!")
