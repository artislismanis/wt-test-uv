import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--ding", action="store_true", help="print dong")
    args = parser.parse_args()
    if args.ding:
        print("dong")
    else:
        print("Hello from wt-test-uv!")
