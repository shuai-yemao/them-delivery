#!/usr/bin/env python3
import argparse,pathlib,re,sys
p=argparse.ArgumentParser(description='Inspect linker script format and structure');p.add_argument('input');a=p.parse_args();f=pathlib.Path(a.input)
if not f.is_file():print('input not found:',f,file=sys.stderr);sys.exit(2)
s=f.read_text(encoding='utf-8',errors='replace');fmt='GCC ld' if re.search(r'MEMORY\s*\{',s) else 'Keil scatter' if re.search(r'LR_[A-Z0-9_]+',s) else 'IAR icf' if re.search(r'place at|define region',s,re.I) else 'unknown';print('file:',f);print('format:',fmt);print('lines:',len(s.splitlines()));print('memory/placement declarations:',len(re.findall(r'MEMORY|ORIGIN|LENGTH|LR_|define region|place at|KEEP|NOLOAD',s,re.I)))
