import argparse


def greeting() -> str:
    return "Hello from wt-test-uv!"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--reverse",
        action="store_true",
        help="print the greeting reversed",
    )
    args = parser.parse_args(argv)
    text = greeting()
    print(text[::-1] if args.reverse else text)
