def greet(name: str) -> str:
    return f"Hello, {name.strip()}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return text.upper() + "!"


def main() -> None:
    print("Hello from wt-test-uv!")
