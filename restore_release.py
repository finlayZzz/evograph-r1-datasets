"""Reassemble and verify downloaded assets. Python 3, standard library only."""
import argparse,hashlib,json,shutil,tarfile
from pathlib import Path,PurePosixPath

def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
    return h.hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extract',action='store_true',help='Also extract the two dataset TAR archives')
    args=parser.parse_args();base=Path(__file__).resolve().parent
    manifest=json.loads((base/'release_manifest.json').read_text(encoding='utf8'))
    for entry in manifest['files']:
        for part in entry['parts']:
            p=base/part['name']
            if not p.is_file() or p.stat().st_size!=part['bytes'] or digest(p)!=part['sha256']:
                raise RuntimeError('Missing or corrupted release asset: '+part['name'])
        target=base/entry['name']
        if len(entry['parts'])>1:
            if target.exists():
                if target.stat().st_size!=entry['bytes'] or digest(target)!=entry['sha256']:
                    raise RuntimeError('Existing output differs; will not overwrite: '+str(target))
            else:
                temporary=target.with_name(target.name+'.restoring')
                with temporary.open('wb') as dst:
                    for part in entry['parts']:
                        with (base/part['name']).open('rb') as src:shutil.copyfileobj(src,dst,8*1024*1024)
                if digest(temporary)!=entry['sha256']:raise RuntimeError('Restored file hash mismatch')
                temporary.replace(target)
        if digest(target)!=entry['sha256']:raise RuntimeError('Full file hash mismatch: '+entry['name'])
        print('VERIFIED: '+entry['name'],flush=True)
        if args.extract and entry['kind']=='dataset':
            with tarfile.open(target,'r:') as archive:
                for member in archive:
                    rel=PurePosixPath(member.name)
                    if rel.is_absolute() or '..' in rel.parts or not member.isfile() or rel.parts[0]!=entry['dataset']:
                        raise RuntimeError('Unsafe TAR entry: '+member.name)
                    output=base/member.name
                    if not output.resolve().is_relative_to(base.resolve()):raise RuntimeError('Unsafe extraction destination')
                    output.parent.mkdir(parents=True,exist_ok=True)
                    with archive.extractfile(member) as src:
                        if output.exists():
                            h=hashlib.sha256()
                            for b in iter(lambda:src.read(8*1024*1024),b''):h.update(b)
                            if output.stat().st_size!=member.size or digest(output)!=h.hexdigest():
                                raise RuntimeError('Existing extracted file differs: '+str(output))
                        else:
                            with output.open('xb') as dst:shutil.copyfileobj(src,dst,8*1024*1024)
            print('EXTRACTED: '+entry['dataset'],flush=True)
    print('ALL_FILES_VERIFIED',flush=True)

if __name__=='__main__':main()
