import contextlib
import io
import unittest

from wt_test_uv import main


class MainTest(unittest.TestCase):
    def test_prints_tagline(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            main()
        self.assertEqual(out.getvalue(), "Small tools, carefully made.\n")


if __name__ == "__main__":
    unittest.main()
