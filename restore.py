"""Extract the OQPES programs, figures and original logs from this repository.

Use Python 3.12. This step needs only the standard library, runs offline and
never executes the extracted code. See README.md for the optional NPZ generation.
"""
import argparse
import base64
from hashlib import sha256
import io
from pathlib import Path
import tarfile
import zipfile

ROOT = Path(__file__).resolve().parent
PACKAGES = {
  "OQPES-Programs.zip": [
    "69986bfd2ee1865c7e6fc6f079841e9edef6ba2a3a17a17471f9cf3ffe2251fa",
    [
      "OQPES-Programs.zip.b64"
    ]
  ],
  "OQPES-Results.tar.xz": [
    "450004038cf50a578edecf140fb546d489ec834441b43234135ecabfd0694f98",
    [
      "OQPES-Results.tar.xz.01.b64",
      "OQPES-Results.tar.xz.02.b64",
      "OQPES-Results.tar.xz.03.b64",
      "OQPES-Results.tar.xz.04.b64",
      "OQPES-Results.tar.xz.05.b64"
    ]
  ]
}

def decode(name):
    expected, files = PACKAGES[name]
    stream = b''.join(base64.b64decode(b''.join((ROOT / f).read_bytes().split()),validate=True)
                      for f in files)
    if sha256(stream).hexdigest() != expected:
        raise ValueError(f'Checksum mismatch in {name}. Obtain the full main branch.')
    print('Verified', name, expected)
    return stream

def write(dest, name, data):
    path = (dest / name).resolve()
    if not path.is_relative_to(dest):
        raise ValueError('Unexpected archive path')
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(data)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, default=ROOT/'article',
                   help='New directory for the original data and software')
    p.add_argument('--check-only', action='store_true', help='Verify both archives, no file creation')
    p.add_argument('--archives-only',action='store_true',help='Save just the two decoded archives')
    args = p.parse_args()
    packages = {n:decode(n) for n in PACKAGES}
    if args.check_only:
        return
    dest = args.output.resolve()
    if dest.exists():
        p.error(f'{dest} already exists. Specify a new directory using --output.')
    dest.mkdir(parents=True)
    if args.archives_only:
        for name, data in packages.items():
            write(dest, name, data)
        return
    with zipfile.ZipFile(io.BytesIO(packages['OQPES-Programs.zip'])) as z:
        for item in z.infolist():
            write(dest,item.filename,z.read(item))
        print('Software, manifests, tables and figures:',len(z.infolist()),'files')
    with tarfile.open(fileobj=io.BytesIO(packages['OQPES-Results.tar.xz']),mode='r:xz') as tar:
        for member in tar:
            if not member.isfile():
                raise ValueError('Unexpected archive entry')
            write(dest,member.name,tar.extractfile(member).read())
        print('Historical CSV and JSON data:',len(tar.getmembers()),'files')
    print('Files restored in',dest)
    print('To recreate the NPZ inputs after installing the dependencies, run')
    print('python "'+str(dest/'campaign'/'restore_instances.py')+'"')

if __name__=='__main__':
    main()
