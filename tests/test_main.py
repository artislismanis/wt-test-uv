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
    def test_default_prints_hello(self) -> None:
        self.assertEqual(run(), "Hello from wt-test-uv!\n")

    def test_bye_prints_goodbye(self) -> None:
        self.assertEqual(run("--bye"), "Goodbye from wt-test-uv!\n")

    def test_unknown_flag_exits_2(self) -> None:
        with patch("sys.stderr", io.StringIO()), self.assertRaises(SystemExit) as cm:
            run("--nope")
        self.assertEqual(cm.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
