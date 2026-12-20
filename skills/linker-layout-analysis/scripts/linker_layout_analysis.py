#!/usr/bin/env python3
import argparse,pathlib,re,sys
p=argparse.ArgumentParser(description='Read memory and placement declarations');p.add_argument('input');p.add_argument('--map');a=p.parse_args();f=pathlib.Path(a.input)
if not f.is_file():print('input not found:',f,file=sys.stderr);sys.exit(2)
s=f.read_text(encoding='utf-8',errors='replace');print('file:',f,'bytes:',f.stat().st_size)
for n,line in enumerate(s.splitlines(),1):
 if re.search(r'ORIGIN|LENGTH|LR_|define region|place at|RAM|FLASH|ROM|MEMORY',line,re.I):print(f'{n}: {line.strip()}')
if a.map: print('map file exists:',pathlib.Path(a.map).is_file())
