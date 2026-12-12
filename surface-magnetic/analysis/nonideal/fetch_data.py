"""Fetch checksum-pinned public data into ignored generated/data, not Git."""
from pathlib import Path
import hashlib
import io
import json
import tarfile
import urllib.request

HERE = Path(__file__).resolve().parent


def fetch():
    manifest = json.loads((HERE/'data-manifest.json').read_text())
    out = HERE/'generated/data'; out.mkdir(parents=True, exist_ok=True)
    raw = urllib.request.urlopen(manifest['eos_archive_url'], timeout=60).read()
    assert hashlib.sha256(raw).hexdigest() == manifest['eos_archive_sha256'], 'Archive checksum mismatch'
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:gz') as archive:
        for name in ('TABLE_H_TP_v1', 'TABLE_H_Trho_v1', 'README'):
            body = archive.extractfile('DirEOS2021/'+name).read()
            assert hashlib.sha256(body).hexdigest() == manifest['files'][name]
            (out/name).write_bytes(body)
    raw = urllib.request.urlopen(manifest['opacity_url'], timeout=60).read()
    assert hashlib.sha256(raw).hexdigest() == manifest['files']['GN93hz'], 'Opacity checksum mismatch'
    (out/'GN93hz').write_bytes(raw)
    print('Verified data in', out)


if __name__ == '__main__': fetch()
