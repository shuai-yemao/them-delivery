#!/usr/bin/env python3
import argparse,subprocess,sys
p=argparse.ArgumentParser(description='Read-only branch and worktree inspection');p.add_argument('--repo',default='.');a=p.parse_args()
for args in (['branch','-avv'],['worktree','list','--porcelain']):
 r=subprocess.run(['git','-C',a.repo,*args],text=True,capture_output=True);print(r.stdout,end='');
 if r.returncode:print(r.stderr,file=sys.stderr);sys.exit(r.returncode)
