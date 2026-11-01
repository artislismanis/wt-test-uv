import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument(
        "--team",
        default=None,
        help="comma-separated names to greet, e.g. 'Ann, Bob'",
    )
    args = parser.parse_args(argv)

    if args.team is None:
        print("Hello from wt-test-uv!")
        return

    names = [name.strip() for name in args.team.split(",")]
    names = [name for name in names if name]
    if not names:
        parser.error("--team needs at least one name")
    for name in names:
        print(f"Hello, {name}!")
