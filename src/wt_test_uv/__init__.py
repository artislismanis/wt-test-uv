import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("names", nargs="*", metavar="NAME")
    args = parser.parse_args(argv)

    if not args.names:
        print("Hello from wt-test-uv!")
        return
    for name in args.names:
        print(f"Hello, {name}!")
