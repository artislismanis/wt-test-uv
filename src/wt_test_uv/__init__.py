import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="number of times to print the hello line (default: 1)",
    )
    args = parser.parse_args()
    if args.count < 1:
        parser.error(f"--count must be a positive integer, got {args.count}")
    for _ in range(args.count):
        print("Hello from wt-test-uv!")
