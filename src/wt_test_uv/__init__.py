import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--whisper",
        action="store_true",
        help="print the greeting in lower case",
    )
    args = parser.parse_args(argv)

    greeting = "Hello from wt-test-uv!"
    print(greeting.lower() if args.whisper else greeting)
