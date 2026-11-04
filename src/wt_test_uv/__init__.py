def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return text.upper() + "!"


def nod(name: str) -> str:
    """Return a nod directed at ``name``."""
    return f"Nods at {name}"


def main() -> None:
    print("Hello from wt-test-uv!")
