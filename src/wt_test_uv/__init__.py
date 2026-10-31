import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="wt-test-uv")
    parser.add_argument("--name", help="name to greet")
    args = parser.parse_args(argv)

    name = (args.name or "").strip()
    if name:
        print(f"Hello, {name}!")
    else:
        print("Hello from wt-test-uv!")
