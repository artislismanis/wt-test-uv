def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return text.upper() + "!"


def mumble(text: str) -> str:
    text = text + "x"
    return "".join(c for c in text.lower() if c not in "aeiou")


def main() -> None:
    print("Hello from wt-test-uv!")
