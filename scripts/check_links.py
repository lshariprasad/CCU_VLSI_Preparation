#!/usr/bin/env python3
"""Check repository-relative Markdown links and images, including URL encoding."""
from pathlib import Path
from urllib.parse import unquote
import re,sys
ROOT=Path(__file__).resolve().parents[1]
errors=[];checked=0
pattern=re.compile(r'!\[[^\]]*\]\(([^\s]+)(?:\s+[^)]*)?\)|(?<!!)\[[^\]]*\]\(([^\s]+)(?:\s+[^)]*)?\)')
for md in ROOT.rglob('*.md'):
 if any(x in {'.git','__pycache__','.venv'} for x in md.parts): continue
 for m in pattern.finditer(md.read_text(encoding='utf8',errors='replace')):
  raw=(m.group(1) or m.group(2)).strip().strip('<>').rstrip(')')
  target=unquote(raw)
  if not target or target.startswith(('http://','https://','mailto:','#')): continue
  path=target.split('#',1)[0]
  if not path: continue
  checked+=1; dest=(md.parent/path).resolve()
  try: dest.relative_to(ROOT.resolve())
  except ValueError: errors.append(f'{md.relative_to(ROOT)}: escapes repository: {target}'); continue
  if not dest.exists(): errors.append(f'{md.relative_to(ROOT)}: missing {target}')
print(f'Checked {checked} local links; errors={len(errors)}')
for e in errors: print('ERROR:',e)
sys.exit(1 if errors else 0)
