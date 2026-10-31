import argparse

GREETING = "Hello from wt-test-uv!"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--upper", action="store_true", help="print the greeting in upper case"
    )
    args = parser.parse_args(argv)
    print(GREETING.upper() if args.upper else GREETING)
