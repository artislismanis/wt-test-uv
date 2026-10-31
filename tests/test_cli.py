import contextlib
import io
import unittest
from importlib.metadata import version
from unittest import mock

from wt_test_uv import main


def run(*argv: str) -> tuple[int, str]:
    out = io.StringIO()
    code = 0
    with mock.patch("sys.argv", ["wt-test-uv", *argv]), contextlib.redirect_stdout(out):
        try:
            main()
        except SystemExit as exc:
            code = exc.code or 0
    return code, out.getvalue()


class CliTest(unittest.TestCase):
    def test_version_flag_prints_version_and_exits_zero(self):
        code, out = run("--version")
        self.assertEqual(code, 0)
        self.assertEqual(out, f"wt-test-uv {version('wt-test-uv')}\n")

    def test_no_args_prints_hello(self):
        code, out = run()
        self.assertEqual(code, 0)
        self.assertEqual(out, "Hello from wt-test-uv!\n")

    def test_unknown_flag_exits_two(self):
        with contextlib.redirect_stderr(io.StringIO()):
            code, _ = run("--bogus")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
