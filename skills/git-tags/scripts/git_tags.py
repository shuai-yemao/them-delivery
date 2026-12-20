#!/usr/bin/env python3
import argparse,subprocess,sys
p=argparse.ArgumentParser(description='Read-only tag listing');p.add_argument('--repo',default='.');a=p.parse_args();r=subprocess.run(['git','-C',a.repo,'for-each-ref','--sort=-creatordate','--format=%(refname:short) %(objectname:short) %(subject)','refs/tags'],text=True,capture_output=True);print(r.stdout or '(no tags)',end='');sys.exit(r.returncode)
