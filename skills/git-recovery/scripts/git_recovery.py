#!/usr/bin/env python3
import argparse,subprocess,sys
p=argparse.ArgumentParser(description='Read-only reflog inspection');p.add_argument('--repo',default='.');p.add_argument('-n','--limit',type=int,default=40);a=p.parse_args();r=subprocess.run(['git','-C',a.repo,'reflog','--date=iso','-n',str(a.limit)],text=True,capture_output=True);print(r.stdout or '(empty reflog)',end='');sys.exit(r.returncode)
