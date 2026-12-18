import unittest
from gitignore_generator import generate
class T(unittest.TestCase):
    def test_generate(self):
        out = generate(["python", "node"])
        self.assertIn("__pycache__/", out)
        self.assertEqual(out.count("dist/"), 1)
if __name__ == "__main__": unittest.main()
