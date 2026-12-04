#!/usr/bin/env python3
import argparse,pathlib,json,sys
p=argparse.ArgumentParser(description='Check OTA recovery report scenario coverage');p.add_argument('input');a=p.parse_args()
required={'power_loss','corrupt_image','download_interrupted','boot_confirmation_timeout','rollback'}
try:d=json.loads(pathlib.Path(a.input).read_text(encoding='utf-8'));scenarios=d['scenarios']
except Exception as e:print('report requires scenarios:',e,file=sys.stderr);sys.exit(2)
found={x.get('id') for x in scenarios if isinstance(x,dict)};missing=sorted(required-found);failed=[x.get('id') for x in scenarios if isinstance(x,dict) and x.get('result')!='pass']
print('missing required scenarios:',', '.join(missing) or '(none)');print('not passed:',', '.join(str(x) for x in failed) or '(none)');sys.exit(1 if missing or failed else 0)
