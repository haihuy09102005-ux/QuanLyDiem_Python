import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from main import diemtb, xeploai


class TestMain(unittest.TestCase):
    def test_diemtb(self):
        self.assertEqual(diemtb(8.0, 7.0), 7.5)
        self.assertEqual(diemtb("6", "7"), 6.5)
        with self.assertRaises(ValueError):
            diemtb(-1, 8)
        with self.assertRaises(ValueError):
            diemtb(5, 11)

    def test_xeploai(self):
        self.assertEqual(xeploai(8.5), "Giỏi")
        self.assertEqual(xeploai(7.0), "Khá")
        self.assertEqual(xeploai(5.5), "Trung bình")
        self.assertEqual(xeploai(4.0), "Yếu")


if __name__ == "__main__":
    unittest.main()