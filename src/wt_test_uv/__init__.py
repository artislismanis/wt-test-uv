import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--name", default="wt-test-uv", help="name to greet")
    args = parser.parse_args(argv)
    print(f"Hello from {args.name}!")
