import argparse

GREETING = "Hello from wt-test-uv!"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--count",
        action="store_true",
        help="print the length of the greeting instead of the greeting",
    )
    args = parser.parse_args(argv)
    print(len(GREETING) if args.count else GREETING)
