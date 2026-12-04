#!/usr/bin/env python3
import argparse,subprocess,sys
p=argparse.ArgumentParser(description='Read-only repository audit');p.add_argument('--repo',default='.');a=p.parse_args()
def run(args):
 r=subprocess.run(['git','-C',a.repo,*args],text=True,capture_output=True)
 if r.returncode: print(r.stderr.strip(),file=sys.stderr);return None
 return r.stdout.strip()
root=run(['rev-parse','--show-toplevel'])
if root is None:sys.exit(2)
print('repo:',root);print('branch:',run(['branch','--show-current']));print('status:\n'+(run(['status','--short','--branch']) or '(clean)'));print('worktrees:\n'+(run(['worktree','list','--porcelain']) or ''));print('submodules:\n'+(run(['submodule','status','--recursive']) or '(none)'))
