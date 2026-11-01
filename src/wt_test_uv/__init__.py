import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "-q", "--quiet", action="store_true", help="suppress the greeting"
    )
    args = parser.parse_args(argv)
    if not args.quiet:
        print("Hello from wt-test-uv!")
