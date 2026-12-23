"""Compare the old bytes in a VKP patch with the MAIN .raw dump.

Usage: check_vkp.py <patch.vkp> [...]
Handles patches with or without a `+44140000` line (file offsets or memory addresses).
"""
import re
import sys

from _paths import MAINRAW

BASE = 0x44140000


def check(path, data):
    good = bad = unparsed = 0
    for line in open(path, encoding='latin-1'):
        s = line.split(';')[0].strip()
        if not s or s.startswith('+'):
            continue
        m = re.match(r'^(?:0x)?([0-9A-Fa-f]+):\s*(.+)$', s)
        digits = re.sub(r'\s', '', m[2]) if m else ''
        if not m or len(digits) % 4 or re.search(r'[^0-9A-Fa-f]', digits):
            unparsed += 1
            continue
        old = bytes.fromhex(digits[:len(digits) // 2])
        off = int(m[1], 16)
        if off >= BASE:
            off -= BASE
        if data[off:off + len(old)] == old:
            good += 1
        else:
            bad += 1
    return good, bad, unparsed


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    data = open(MAINRAW, 'rb').read()
    failed = False
    for path in sys.argv[1:]:
        good, bad, unparsed = check(path, data)
        failed |= bool(bad or unparsed)
        print(f'{"MATCH   " if not bad + unparsed else "MISMATCH"} {path}  matching={good} different={bad} unparsed={unparsed}')
    sys.exit(failed)
