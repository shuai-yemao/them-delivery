#!/usr/bin/env python3
import argparse,pathlib,json,sys
p=argparse.ArgumentParser(description='Validate staged rollout percentages');p.add_argument('input');a=p.parse_args()
try:d=json.loads(pathlib.Path(a.input).read_text(encoding='utf-8'));stages=d['stages']
except Exception as e:print('rollout plan requires stages:',e,file=sys.stderr);sys.exit(2)
prev=0;errors=[]
for i,s in enumerate(stages):
 try:pct=float(s['percent'])
 except Exception:errors.append(f'stage {i}: missing numeric percent');continue
 if pct<=prev or pct>100:errors.append(f'stage {i}: percent must increase and be <=100')
 if 'health_threshold' not in s:errors.append(f'stage {i}: missing health_threshold')
 prev=pct
if prev!=100:errors.append('final stage must reach 100 percent')
print('stages:',len(stages));[print('ERROR:',e) for e in errors];sys.exit(1 if errors else 0)
