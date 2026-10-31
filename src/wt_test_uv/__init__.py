import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--shout", action="store_true", help="print in upper case")
    args = parser.parse_args(argv)

    greeting = "Hello from wt-test-uv!"
    print(greeting.upper() if args.shout else greeting)
