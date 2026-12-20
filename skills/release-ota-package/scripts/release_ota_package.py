#!/usr/bin/env python3
import argparse,pathlib,hashlib,sys,json,zipfile
p=argparse.ArgumentParser(description='Read-only OTA artifact metadata');p.add_argument('input');a=p.parse_args();f=pathlib.Path(a.input)
if not f.is_file():print('input not found:',f,file=sys.stderr);sys.exit(2)
h=hashlib.sha256();
with f.open('rb') as stream:
 for block in iter(lambda:stream.read(1024*1024),b''):h.update(block)
print('file:',f);print('size_bytes:',f.stat().st_size);print('sha256:',h.hexdigest())
if zipfile.is_zipfile(f):
 with zipfile.ZipFile(f) as z: print('archive_entries:');[print(x.filename,x.file_size) for x in z.infolist()]
