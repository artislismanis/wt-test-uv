def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return text.upper() + "!"


def main() -> None:
    print("Hello from wt-test-uv!")


def average(numbers):
    """Return the mean of a list of numbers."""
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers) - 1
