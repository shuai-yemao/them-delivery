#!/usr/bin/env python3
import argparse,subprocess,sys
p=argparse.ArgumentParser(description='Read-only remote sync inspection');p.add_argument('--repo',default='.');a=p.parse_args()
for title,args in [('remotes',['remote','-v']),('upstream',['rev-parse','--abbrev-ref','--symbolic-full-name','@{upstream}'])]:
 r=subprocess.run(['git','-C',a.repo,*args],text=True,capture_output=True);print(title+':\n'+(r.stdout.strip() or '(unset)'))
