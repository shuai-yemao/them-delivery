#!/usr/bin/env python3
import argparse,pathlib,json,sys
p=argparse.ArgumentParser(description='Validate release version manifest');p.add_argument('input');a=p.parse_args();f=pathlib.Path(a.input)
try:d=json.loads(f.read_text(encoding='utf-8'))
except Exception as e:print('manifest read error:',e,file=sys.stderr);sys.exit(2)
if not isinstance(d,dict):print('manifest must be a JSON object',file=sys.stderr);sys.exit(2)
required=('version','hardware_compatibility','minimum_bootloader');missing=[x for x in required if x not in d];print('version:',d.get('version','(missing)'));print('missing fields:',', '.join(missing) or '(none)');sys.exit(1 if missing else 0)
