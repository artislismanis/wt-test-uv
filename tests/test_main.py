import contextlib
import io
import unittest

from wt_test_uv import main


def run(argv: list[str]) -> str:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        main(argv)
    return out.getvalue()


class MainTest(unittest.TestCase):
    def test_plain(self) -> None:
        self.assertEqual(run([]), "Hello from wt-test-uv!\n")

    def test_name(self) -> None:
        self.assertEqual(run(["--name", "Ada"]), "Hello, Ada!\n")

    def test_name_is_trimmed(self) -> None:
        self.assertEqual(run(["--name", "  Ada  "]), "Hello, Ada!\n")

    def test_blank_name_falls_back(self) -> None:
        for blank in ("", "   "):
            self.assertEqual(run(["--name", blank]), "Hello from wt-test-uv!\n")
