#!/usr/bin/env python3
import tempfile,unittest
from pathlib import Path
from extract_vtc import read_table
class ParserTests(unittest.TestCase):
 def test_tab_export(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"x.txt"
   p.write_text("VSW\tV(qb)\tV(qin)\n0\t1.8\t0\n0.001\t1.7\t0.001\n")
   a=read_table(p)
   self.assertEqual(a["VSW"].tolist(),[0.0,0.001])
   self.assertEqual(a["V(qb)"][0],1.8)
if __name__=="__main__":unittest.main()
