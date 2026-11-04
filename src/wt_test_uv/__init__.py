def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return text.upper() + "!"


def repeat(text: str, times: int) -> str:
    if times < 1:
        raise ValueError("times must be at least 1")
    return " ".join([text] * times)


def main() -> None:
    print("Hello from wt-test-uv!")
