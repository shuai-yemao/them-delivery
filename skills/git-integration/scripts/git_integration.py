#!/usr/bin/env python3
import argparse,subprocess,sys
p=argparse.ArgumentParser(description='Read-only branch divergence inspection');p.add_argument('--repo',default='.');p.add_argument('--base',default='@{upstream}');a=p.parse_args()
def run(args):
 r=subprocess.run(['git','-C',a.repo,*args],text=True,capture_output=True);return r.stdout.strip() if r.returncode==0 else None
for title,args in [('HEAD',['rev-parse','HEAD']),('base',['rev-parse',a.base]),('ahead/behind',['rev-list','--left-right','--count',a.base+'...HEAD']),('merge-base',['merge-base',a.base,'HEAD'])]:
 v=run(args)
 if v is None:print('cannot resolve '+title,file=sys.stderr);sys.exit(2)
 print(title+':',v)
