#!/usr/bin/env python3
import argparse,subprocess,sys
p=argparse.ArgumentParser(description='Read-only change review');p.add_argument('--repo',default='.');a=p.parse_args()
for title,args in [('status',['status','--short']),('staged diff',['diff','--cached','--stat']),('unstaged diff',['diff','--stat'])]:
 r=subprocess.run(['git','-C',a.repo,*args],text=True,capture_output=True);print(title+':\n'+(r.stdout.strip() or '(none)'))
 if r.returncode:print(r.stderr,file=sys.stderr);sys.exit(r.returncode)
