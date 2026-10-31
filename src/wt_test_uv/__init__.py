import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--shout", action="store_true", help="print the hello line in capitals"
    )
    args = parser.parse_args(argv)

    message = "Hello from wt-test-uv!"
    print(message.upper() if args.shout else message)
