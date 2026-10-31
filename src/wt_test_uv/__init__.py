import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--tock", action="store_true", help="print tick")
    args = parser.parse_args()
    if args.tock:
        print("tick")
    else:
        print("Hello from wt-test-uv!")
