#!/usr/bin/env python3
import argparse,pathlib,re,sys
p=argparse.ArgumentParser(description='Find common linker errors in a build log');p.add_argument('input');a=p.parse_args();f=pathlib.Path(a.input)
if not f.is_file():print('input not found:',f,file=sys.stderr);sys.exit(2)
terms=r'region .* overflowed|undefined reference|multiple definition|cannot find|error:'
for n,line in enumerate(f.read_text(encoding='utf-8',errors='replace').splitlines(),1):
 if re.search(terms,line,re.I):print(f'{n}: {line.strip()}')
