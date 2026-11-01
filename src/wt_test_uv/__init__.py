import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-s", "--shout", action="store_true", help="print the greeting in upper case"
    )
    args = parser.parse_args(argv)

    message = "Hello from wt-test-uv!"
    if args.shout:
        message = message.upper()
    print(message)
