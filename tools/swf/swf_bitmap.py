import struct, zlib, sys
from PIL import Image
from swf_dump import read_swf, parse_tags

def u16(b,o): return struct.unpack('<H', b[o:o+2])[0]

def decode_tag36_fmt5(data):
    cid = u16(data,0)
    fmt = data[2]
    w = u16(data,3)
    h = u16(data,5)
    assert fmt==5, fmt
    raw = zlib.decompress(data[7:])
    # ARGB premultiplied, 4 bytes/pixel, row-major, no padding needed (4-byte aligned already)
    im = Image.new('RGBA',(w,h))
    px = im.load()
    idx=0
    for y in range(h):
        for x in range(w):
            a = raw[idx]; r=raw[idx+1]; g=raw[idx+2]; b=raw[idx+3]
            idx+=4
            # un-premultiply
            if a>0:
                r = min(255, r*255//a)
                g = min(255, g*255//a)
                b = min(255, b*255//a)
            else:
                r=g=b=0
            px[x,y]=(r,g,b,a)
    return cid, im

def decode_tag20_fmt3(data):
    cid = u16(data,0)
    fmt = data[2]
    w = u16(data,3)
    h = u16(data,5)
    assert fmt==3, fmt
    color_table_size = data[7]  # actual count - 1
    n_colors = color_table_size + 1
    raw = zlib.decompress(data[8:])
    pad_w = ((w+3)//4)*4
    palette = []
    idx=0
    for i in range(n_colors):
        r,g,b = raw[idx],raw[idx+1],raw[idx+2]
        palette.append((r,g,b))
        idx+=3
    im = Image.new('RGBA',(w,h))
    px = im.load()
    row_start = idx
    for y in range(h):
        for x in range(w):
            pi = raw[row_start + x]
            r,g,b = palette[pi]
            px[x,y]=(r,g,b,255)
        row_start += pad_w
    return cid, im

def get_bitmaps(path):
    full, sig, ver = read_swf(path)
    tags = parse_tags(full)
    out = {}
    for t in tags:
        if t['type']==36:
            cid, im = decode_tag36_fmt5(t['data'])
            out[cid]=im
        elif t['type']==20:
            cid, im = decode_tag20_fmt3(t['data'])
            out[cid]=im
    return out

if __name__=='__main__':
    path = sys.argv[1]
    outdir = sys.argv[2]
    import os
    os.makedirs(outdir, exist_ok=True)
    bitmaps = get_bitmaps(path)
    for cid, im in bitmaps.items():
        im.save(os.path.join(outdir, f'bmp_{cid}.png'))
    print('saved', len(bitmaps), 'bitmaps to', outdir)
