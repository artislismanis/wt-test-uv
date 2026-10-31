import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from wt_test_uv import main


def run(*args: str) -> str:
    out = io.StringIO()
    with patch("sys.argv", ["wt-test-uv", *args]), redirect_stdout(out):
        main()
    return out.getvalue()


class MainTest(unittest.TestCase):
    def test_plain_prints_greeting(self) -> None:
        self.assertEqual(run(), "Hello from wt-test-uv!\n")

    def test_tock_prints_tick(self) -> None:
        self.assertEqual(run("--tock"), "tick\n")


if __name__ == "__main__":
    unittest.main()
