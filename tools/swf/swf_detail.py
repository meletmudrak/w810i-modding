import struct, zlib, sys
from swf_dump import read_swf, parse_tags, TAGNAMES

def u16(b,o): return struct.unpack('<H', b[o:o+2])[0]
def s16(b,o): return struct.unpack('<h', b[o:o+2])[0]

def parse_matrix(data, pos):
    # bit reader
    bitpos = pos*8
    def readbits(n):
        nonlocal bitpos
        val = 0
        for _ in range(n):
            byte = data[bitpos//8]
            bit = (byte >> (7-(bitpos%8))) & 1
            val = (val<<1)|bit
            bitpos += 1
        return val
    def readsbits(n):
        v = readbits(n)
        if n==0: return 0
        if v & (1<<(n-1)):
            v -= (1<<n)
        return v
    has_scale = readbits(1)
    sx=sy=1.0
    if has_scale:
        nb = readbits(5)
        sx = readsbits(nb)/65536
        sy = readsbits(nb)/65536
    has_rot = readbits(1)
    r0=r1=0.0
    if has_rot:
        nb = readbits(5)
        r0 = readsbits(nb)/65536
        r1 = readsbits(nb)/65536
    nb = readbits(5)
    tx = readsbits(nb)
    ty = readsbits(nb)
    endbyte = (bitpos+7)//8
    return dict(sx=sx,sy=sy,r0=r0,r1=r1,tx=tx,ty=ty), endbyte

def parse_bitmap36(data):
    cid = u16(data,0)
    fmt = data[2]
    w = u16(data,3)
    h = u16(data,5)
    return cid, fmt, w, h, len(data)

def parse_placeobject2(data):
    flags = data[0]
    pos=1
    has_clip_actions = flags & 0x80
    has_clip_depth = flags & 0x40
    has_name = flags & 0x20
    has_ratio = flags & 0x10
    has_cxform = flags & 0x08
    has_matrix = flags & 0x04
    has_char = flags & 0x02
    move = flags & 0x01
    depth = u16(data,pos); pos+=2
    charid=None
    if has_char:
        charid = u16(data,pos); pos+=2
    mat=None
    if has_matrix:
        mat,end = parse_matrix(data,pos)
        pos = end
    return dict(depth=depth, charid=charid, matrix=mat, move=bool(move))

if __name__ == '__main__':
    path = sys.argv[1]
    full, sig, ver = read_swf(path)
    tags = parse_tags(full)

    print('=== DefineBitsLossless2 (tag36) ===')
    for t in tags:
        if t['type']==36:
            cid,fmt,w,h,l = parse_bitmap36(t['data'])
            print(f'  id={cid:4d} fmt={fmt} {w}x{h} rawlen={l}')

    print('=== DefineBitsLossless (tag20) ===')
    for t in tags:
        if t['type']==20:
            cid,fmt,w,h,l = parse_bitmap36(t['data'])
            print(f'  id={cid:4d} fmt={fmt} {w}x{h} rawlen={l}')

    print('=== top-level PlaceObject2 ===')
    for t in tags:
        if t['type']==26:
            po = parse_placeobject2(t['data'])
            print(' ', po)

    print('=== DefineSprite (id, nested tag types) ===')
    for t in tags:
        if t['type']==39:
            d = t['data']
            sid = u16(d,0)
            # nested tags start at offset 4 (2 id + 2 framecount)
            inner = d[4:]
            # parse inner tags
            pos=0
            kinds=[]
            placeids=[]
            while pos < len(inner):
                tagcode_len = u16(inner,pos)
                tagtype = tagcode_len>>6
                taglen = tagcode_len & 0x3f
                pos+=2
                if taglen==0x3f:
                    taglen = struct.unpack('<I', inner[pos:pos+4])[0]
                    pos+=4
                tdata = inner[pos:pos+taglen]
                kinds.append(tagtype)
                if tagtype==26:
                    po = parse_placeobject2(tdata)
                    placeids.append(po)
                pos+=taglen
                if tagtype==0: break
            print(f'  sprite id={sid:4d} tags={[TAGNAMES.get(k,k) for k in kinds]}')
            for po in placeids:
                print('      placeobject2:', po)
