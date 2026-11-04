def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return text.upper() + "!"


def main() -> None:
    print("Hello from wt-test-uv!")


def whisper(text: str) -> str:
    """Quiet text: lower case, trailing an ellipsis."""
    return text.lower() + "..."
