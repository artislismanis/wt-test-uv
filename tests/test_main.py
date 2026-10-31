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
    def test_default_greeting_unchanged(self) -> None:
        self.assertEqual(run(), "Hello from wt-test-uv!\n")

    def test_ding_prints_dong(self) -> None:
        self.assertEqual(run("--ding"), "dong\n")

    def test_unknown_flag_rejected(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                run("--nope")


if __name__ == "__main__":
    unittest.main()
