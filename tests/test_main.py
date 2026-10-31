import io
import unittest
from contextlib import redirect_stdout

from wt_test_uv import main


class MainTest(unittest.TestCase):
    def test_greeting_uses_product_name(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            main()
        self.assertEqual(out.getvalue(), "Hello from Acme Notes!\n")


if __name__ == "__main__":
    unittest.main()
