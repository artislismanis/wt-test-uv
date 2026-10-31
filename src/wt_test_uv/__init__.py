import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--bye", action="store_true", help="print a goodbye line")
    args = parser.parse_args()
    if args.bye:
        print("Goodbye from wt-test-uv!")
    else:
        print("Hello from wt-test-uv!")
