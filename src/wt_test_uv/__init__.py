import argparse
import datetime


def main() -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--date", action="store_true", help="print today's date (YYYY-MM-DD)"
    )
    args = parser.parse_args()
    if args.date:
        print(datetime.date.today().isoformat())
        return
    print("Hello from wt-test-uv!")
