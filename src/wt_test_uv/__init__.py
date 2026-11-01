import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--loud", action="store_true", help="print in uppercase")
    args = parser.parse_args(argv)

    message = "Hello from wt-test-uv!"
    print(message.upper() if args.loud else message)
