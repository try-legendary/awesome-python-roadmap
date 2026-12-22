"""Run one lab or all five from the command line."""
import argparse
import unittest

import labs as student
import solutions as reference

work = student


class Labs(unittest.TestCase):
    def test_1_copy(self):
        original = [0, 60]
        saved = work.snapshot(original)
        self.assertEqual(saved, [0, 60])
        self.assertIsNot(saved, original)
        original.append(99)
        self.assertEqual(saved, [0, 60])

    def test_1_empty(self):
        self.assertEqual(work.snapshot([]), [])

    def test_2_valid(self):
        for raw, expected in [(" 0 ", 0), ("007", 7), ("100", 100)]:
            with self.subTest(raw=raw):
                self.assertEqual(work.parse_mark(raw), expected)

    def test_2_invalid(self):
        for raw in ["", " ", "101", "-1", "+1", "2.0", "০০", "0000", "a"]:
            with self.subTest(raw=raw):
                self.assertIsNone(work.parse_mark(raw))

    def test_3_position(self):
        self.assertEqual(work.first_invalid([0, 100, -1, 105]), 3)
        self.assertEqual(work.first_invalid([101]), 1)

    def test_3_valid(self):
        self.assertIsNone(work.first_invalid([]))
        self.assertIsNone(work.first_invalid([0, 100]))

    def test_4_counts(self):
        codes = [" cse ", "CSE", "", "mat"]
        self.assertEqual(work.frequencies(codes), {"CSE": 2, "MAT": 1})
        self.assertEqual(codes, [" cse ", "CSE", "", "mat"])

    def test_4_fresh(self):
        work.frequencies(["A"])
        self.assertEqual(work.frequencies([" "]), {})

    def test_5_summary(self):
        marks = [60, 0, 90]
        self.assertEqual(work.summarize(marks), (3, 50, 2))
        self.assertEqual(work.summarize(marks, cutoff=90), (3, 50, 1))
        self.assertEqual(marks, [60, 0, 90])

    def test_5_empty(self):
        self.assertEqual(work.summarize([]), (0, None, 0))

    def test_5_interface(self):
        with self.assertRaises(TypeError):
            work.summarize([60], 60)
        with self.assertRaises(TypeError):
            work.summarize(marks=[60])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("lab", nargs="?", choices=list("12345"))
    parser.add_argument("--reference", action="store_true")
    args = parser.parse_args()
    if args.reference:
        work = reference
    loader = unittest.TestLoader()
    if args.lab:
        loader.testMethodPrefix = f"test_{args.lab}_"
    result = unittest.TextTestRunner(verbosity=2).run(loader.loadTestsFromTestCase(Labs))
    raise SystemExit(0 if result.wasSuccessful() else 1)
