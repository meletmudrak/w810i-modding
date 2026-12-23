"""Structural check before flashing: version, frame count, bitmap formats, opcodes.

Usage: swf_check.py <file.swf> [...]
WARNING: a structure seen to cause problems in the desktop menu. A clean result
does not prove that the file will work on the phone.
"""
import struct
import sys
from collections import Counter

from avm1_disasm import OPNAMES
from button2_disasm import parse_button2
from swf_dump import parse_tags, read_swf

FLASH4 = set(range(0x04, 0x19)) - {0x16} | {
    0x1c, 0x1d, 0x20, 0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27, 0x28, 0x29, 0x2d,
    0x30, 0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37,
    0x81, 0x83, 0x8a, 0x8b, 0x8c, 0x8d, 0x96, 0x99, 0x9a, 0x9d, 0x9e, 0x9f}


def bad_ops(code):
    pos, bad = 0, Counter()
    while pos < len(code) and code[pos]:
        op, size, body = code[pos], 1, b''
        if op >= 0x80:
            n = struct.unpack_from('<H', code, pos + 1)[0]
            size, body = 3 + n, code[pos + 3:pos + 3 + n]
        if op not in FLASH4:
            bad[OPNAMES.get(op, hex(op))] += 1
        if op == 0x96:
            p = 0
            while p < len(body):
                kind = body[p]
                if kind == 0:
                    p = body.index(0, p + 1) + 1
                elif kind == 1:
                    p += 5
                else:
                    bad[f'Push type {kind}'] += 1
                    break
        pos += size
    return bad


def sprite_tags(body):
    pos = 4
    while pos + 2 <= len(body):
        head = struct.unpack_from('<H', body, pos)[0]
        kind, n = head >> 6, head & 0x3f
        pos += 2
        if n == 0x3f:
            n = struct.unpack_from('<I', body, pos)[0]
            pos += 4
        yield {'type': kind, 'data': body[pos:pos + n]}
        pos += n


def check(path):
    full, sig, ver = read_swf(path)
    tags = parse_tags(full)
    rect = (5 + 4 * (full[8] >> 3) + 7) // 8
    frames = struct.unpack_from('<H', full, 8 + rect + 2)[0]
    every = tags + [s for t in tags if t['type'] == 39 for s in sprite_tags(t['data'])]
    bitmaps, ops = Counter(), Counter()
    for t in every:
        if t['type'] in (20, 36):
            bitmaps[f"tag{t['type']}/fmt{t['data'][2]}"] += 1
        elif t['type'] in (6, 21, 35):
            bitmaps[f"JPEG tag{t['type']}"] += 1
        elif t['type'] == 12:
            ops += bad_ops(t['data'])
        elif t['type'] == 34:
            for _, code in parse_button2(t['data'])[1]:
                ops += bad_ops(code)
    errors = []
    if sig != b'FWS':
        errors.append('compressed (CWS)')
    if ver != 4:
        errors.append(f'version {ver}, should be 4')
    if tags[-1]['type'] != 0:
        errors.append('no End tag')
    if struct.unpack_from('<I', full, 4)[0] != len(full):
        errors.append('wrong length in header')
    if any(k.startswith('JPEG') for k in bitmaps):
        errors.append('JPEG bitmap')
    if ops:
        errors.append('not Flash 4: ' + ', '.join(f'{k}x{v}' for k, v in ops.items()))
    print(f'{path}: v{ver}, {frames} frames, {len(full)} bytes, {dict(bitmaps)}')
    print('  ' + ('WARNING: ' + '; '.join(errors) if errors else 'clean'))
    return not errors


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    results = [check(p) for p in sys.argv[1:]]
    sys.exit(not all(results))
