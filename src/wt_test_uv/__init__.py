import argparse
from importlib.metadata import version


def main() -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {version('wt-test-uv')}",
    )
    parser.parse_args()
    print("Hello from wt-test-uv!")
