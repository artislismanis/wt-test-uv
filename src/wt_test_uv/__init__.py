import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--tick", action="store_true", help="print tock")
    args = parser.parse_args()
    if args.tick:
        print("tock")
        return
    print("Hello from wt-test-uv!")
