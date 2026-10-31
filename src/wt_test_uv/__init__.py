import argparse
from importlib.metadata import version


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {version('wt-test-uv')}",
    )
    parser.parse_args(argv)
    print("Hello from wt-test-uv!")
