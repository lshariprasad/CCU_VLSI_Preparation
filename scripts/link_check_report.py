#!/usr/bin/env python3
"""Create a repository-relative Markdown link report."""
from pathlib import Path
from urllib.parse import unquote
import re
ROOT=Path(__file__).resolve().parents[1]
errors=[];checked=0;scanned=0
pattern=re.compile(r'!\[[^\]]*\]\(([^\s]+)(?:\s+[^)]*)?\)|(?<!!)\[[^\]]*\]\(([^\s]+)(?:\s+[^)]*)?\)')
for md in ROOT.rglob('*.md'):
 if any(x in {'.git','__pycache__','.venv'} for x in md.parts): continue
 scanned+=1; text=md.read_text(encoding='utf8',errors='replace')
 for m in pattern.finditer(text):
  raw=(m.group(1) or m.group(2)).strip().strip('<>').rstrip(')')
  target=unquote(raw)
  if not target or target.startswith(('http://','https://','mailto:','#')): continue
  path=target.split('#',1)[0]
  if not path: continue
  checked+=1; dest=(md.parent/path).resolve()
  try: dest.relative_to(ROOT.resolve())
  except ValueError: errors.append(f'{md.relative_to(ROOT)}: escapes repository: {target}'); continue
  if not dest.exists(): errors.append(f'{md.relative_to(ROOT)}: missing {target}')
out=ROOT/'06_Project_Reports'/'LINK_CHECK_REPORT.md'
out.write_text('# Markdown link check\n\n'
 f'- Markdown files scanned: {scanned}\n- Repository-relative links checked: {checked}\n- Broken links: {len(errors)}\n\n'+
 ('## Errors\n'+'\n'.join(f'- {e}' for e in errors)+'\n' if errors else 'No broken repository-relative links were found.\n'),encoding='utf-8')
print(out.read_text())
raise SystemExit(1 if errors else 0)
