#!/usr/bin/env python3
import argparse,pathlib,json,sys
p=argparse.ArgumentParser(description='Check OTA partition layout ranges');p.add_argument('input');a=p.parse_args()
try:d=json.loads(pathlib.Path(a.input).read_text(encoding='utf-8'));slots=d['slots']
except Exception as e:print('layout requires JSON object with slots:',e,file=sys.stderr);sys.exit(2)
ranges=[]
for s in slots:
 try:start=int(s['start']);size=int(s['size']);name=str(s['name'])
 except Exception as e:print('invalid slot:',e,file=sys.stderr);sys.exit(2)
 if start<0 or size<=0:print('invalid range:',name);sys.exit(1)
 ranges.append((start,start+size,name));print(name,hex(start),hex(start+size))
for i,x in enumerate(ranges):
 for y in ranges[i+1:]:
  if max(x[0],y[0])<min(x[1],y[1]):print('overlap:',x[2],y[2]);sys.exit(1)
