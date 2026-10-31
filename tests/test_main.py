import contextlib
import io
import unittest
from unittest import mock

from wt_test_uv import main


def run(*argv: str) -> str:
    out = io.StringIO()
    with mock.patch("sys.argv", ["wt-test-uv", *argv]), contextlib.redirect_stdout(out):
        main()
    return out.getvalue()


class MainTest(unittest.TestCase):
    def test_plain_is_unchanged(self) -> None:
        self.assertEqual(run(), "Hello from wt-test-uv!\n")

    def test_tick_prints_tock(self) -> None:
        self.assertEqual(run("--tick"), "tock\n")


if __name__ == "__main__":
    unittest.main()
