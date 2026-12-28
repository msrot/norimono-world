"""Validate a staged station catalog and its compressed objects."""
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys


def check(path):
    if path.stat().st_size > 65536:
        raise ValueError('Catalog too large')
    index = json.loads(path.read_text(encoding='utf-8'))
    items = index['models']
    if index['schema'] != 1 or not isinstance(items, list) or not 1 <= len(items) <= 128:
        raise ValueError('Unsupported catalog')
    seen = set()
    for item in items:
        key = item['id']
        sha = item['sha']
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError('Unknown or duplicated id')
        seen.add(key)
        if not re.fullmatch('[0-9a-f]{64}', sha):
            raise ValueError(key)
        if not re.fullmatch('[0-9a-f]{64}', item['base']):
            raise ValueError(key + ' base')
        obj = path.parent / (sha + '.gz')
        if obj.is_symlink() or not 0 < obj.stat().st_size == item['size'] <= 16 * 1024**2:
            raise ValueError(key + ' size')
        if hashlib.sha256(obj.read_bytes()).hexdigest() != sha:
            raise ValueError(key + ' hash')
        if not 8 <= item['raw'] <= 64 * 1024**2:
            raise ValueError(key + ' raw')
        with gzip.open(obj, 'rb') as stream:
            remaining = item['raw']
            while remaining > 0:
                chunk = stream.read(min(remaining, 65536))
                if not chunk:
                    raise ValueError(key + ' truncated')
                remaining -= len(chunk)
            if stream.read(1):
                raise ValueError(key + ' oversized')
    if path.parent.name == 'tachikawa' and seen != {'TachiAccess','TachiHall','TachiIsland'}:
        raise ValueError('Missing or unknown model')
    print('OK', len(seen), 'models')


if __name__ == '__main__':
    check(Path(sys.argv[1] if len(sys.argv) > 1 else 'v1/tachikawa/index.json'))

