import struct, sys, os
from swf_dump import read_swf, parse_tags, TAGNAMES
from build_icons import build_all

def u16(b, o): return struct.unpack('<H', b[o:o+2])[0]

def encode_tag_header(tagtype, length):
    if length < 0x3f:
        return struct.pack('<H', (tagtype << 6) | length)
    else:
        return struct.pack('<H', (tagtype << 6) | 0x3f) + struct.pack('<I', length)

import struct as _struct

# icon-blur bug: on defocus, key-nav code resets ic{i}._xscale/_yscale to a
# hardcoded 100.0 instead of this asset's real baseline of 120.0 (the 1.2x
# scale baked into every icon's stage-level PlaceObject2 matrix). After one
# full lap of navigation every visited icon is stuck at 100/120 = 83% size
# forever. Patch: rewrite the 8 "Push float 100.0" instructions inside
# DefineButton2 (id=7) to 120.0. Fixed-width IEEE754 encoding -> byte-for-byte
# swap, no tag length changes anywhere.
PUSH_FLOAT_100 = b'\x96\x05\x00\x01' + _struct.pack('<f', 100.0)
PUSH_FLOAT_120 = b'\x96\x05\x00\x01' + _struct.pack('<f', 120.0)

def patch_blur_scale_bug(data):
    n = data.count(PUSH_FLOAT_100)
    if n != 8:
        raise RuntimeError(f"expected 8 occurrences of blur-scale bug pattern, found {n}")
    return data.replace(PUSH_FLOAT_100, PUSH_FLOAT_120)

def rebuild(src_path, dst_path, payload_map):
    full, sig, ver = read_swf(src_path)
    assert sig == b'FWS', "expected uncompressed FWS"
    tags = parse_tags(full)

    # header (everything before first tag) stays identical
    header_bytes = full[8:tags[0]['hdr_off']]

    out = bytearray()
    out += b'FWS' + bytes([ver])
    out += b'\x00\x00\x00\x00'  # filelength placeholder
    out += header_bytes

    replaced = set()
    for t in tags:
        data = t['data']
        if t['type'] == 36:
            cid = u16(data, 0)
            if cid in payload_map:
                data = payload_map[cid]
                replaced.add(cid)
        elif t['type'] == 34:
            data = patch_blur_scale_bug(data)
        out += encode_tag_header(t['type'], len(data))
        out += data

    missing = set(payload_map) - replaced
    if missing:
        raise RuntimeError(f"bitmap ids not found in source tags: {missing}")

    filelen = len(out)
    struct.pack_into('<I', out, 4, filelen)

    with open(dst_path, 'wb') as f:
        f.write(out)
    return filelen, replaced

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('kullanim: rebuild_swf.py <kaynak.swf> <hedef.swf>')
    src, dst = sys.argv[1:]
    payloads = build_all()
    filelen, replaced = rebuild(src, dst, payloads)
    print('wrote', dst, 'len', filelen, 'replaced', len(replaced), 'bitmap ids')
