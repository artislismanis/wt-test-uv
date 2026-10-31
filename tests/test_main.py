import io
import unittest
from contextlib import redirect_stdout

from wt_test_uv import main


class MainTest(unittest.TestCase):
    def test_prints_official_tagline(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            main()
        self.assertEqual(out.getvalue(), "Built to last.\n")


if __name__ == "__main__":
    unittest.main()
