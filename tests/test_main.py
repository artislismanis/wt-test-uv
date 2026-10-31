import contextlib
import io
import unittest
from unittest import mock

from wt_test_uv import main

HELLO = "Hello from wt-test-uv!\n"


def run(*args: str) -> tuple[int | None, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = None
    with (
        mock.patch("sys.argv", ["wt-test-uv", *args]),
        contextlib.redirect_stdout(out),
        contextlib.redirect_stderr(err),
    ):
        try:
            main()
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


class MainTest(unittest.TestCase):
    def test_default_prints_once(self):
        self.assertEqual(run(), (None, HELLO, ""))

    def test_count_prints_n_times(self):
        self.assertEqual(run("--count", "3"), (None, HELLO * 3, ""))

    def test_zero_count_fails(self):
        code, out, err = run("--count", "0")
        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
        self.assertIn("--count must be a positive integer", err)

    def test_negative_count_fails(self):
        code, out, err = run("--count", "-2")
        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
        self.assertIn("--count must be a positive integer", err)

    def test_non_integer_count_fails(self):
        code, out, _ = run("--count", "abc")
        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
