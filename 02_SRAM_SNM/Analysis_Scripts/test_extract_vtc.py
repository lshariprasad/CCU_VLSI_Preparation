#!/usr/bin/env python3
import tempfile
import unittest
from pathlib import Path
from extract_vtc import read_table, read_ascii_raw


class ParserTests(unittest.TestCase):
    def test_tab_export(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "export.txt"
            path.write_text(
                "VSW\tV(qb)\tV(qin)\n0\t1.8\t0\n0.001\t1.7\t0.001\n",
                encoding="utf-8",
            )
            values = read_table(path)
            self.assertEqual(values["VSW"].tolist(), [0.0, 0.001])
            self.assertEqual(values["V(qb)"].tolist(), [1.8, 1.7])

    def test_ascii_raw_continuation_values(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.raw"
            path.write_text(
                "Title: test\nFlags: real\nNo. Variables: 3\nNo. Points: 2\n"
                "Variables:\n 0 VSW voltage\n 1 V(qb) voltage\n 2 V(qin) voltage\n"
                "Values:\n0 0.0\n 1.8\n 0.0\n1 0.001\n 1.7\n 0.001\n",
                encoding="ascii",
            )
            values = read_ascii_raw(path)
            self.assertEqual(values["VSW"].tolist(), [0.0, 0.001])
            self.assertEqual(values["V(qb)"].tolist(), [1.8, 1.7])


if __name__ == "__main__":
    unittest.main()
