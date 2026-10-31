import argparse
from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--ping", action="store_true", help="print pong")
    args = parser.parse_args(argv)
    print("pong" if args.ping else "Hello from wt-test-uv!")
