import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--yell", action="store_true", help="print the greeting in upper case"
    )
    args = parser.parse_args(argv)
    message = "Hello from wt-test-uv!"
    print(message.upper() if args.yell else message)
