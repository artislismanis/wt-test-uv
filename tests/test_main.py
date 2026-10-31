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
    def test_ping_prints_pong(self) -> None:
        self.assertEqual(run(["--ping"]), "pong\n")

    def test_default_unchanged(self) -> None:
        self.assertEqual(run([]), "Hello from wt-test-uv!\n")

    def test_unknown_flag_rejected(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                main(["--nope"])


if __name__ == "__main__":
    unittest.main()
