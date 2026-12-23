import struct, sys
from swf_dump import read_swf, parse_tags

def u16(b,o): return struct.unpack('<H', b[o:o+2])[0]

def parse_rect_bits(data, bitpos):
    def readbits(n):
        nonlocal bitpos
        val=0
        for _ in range(n):
            byte=data[bitpos//8]
            bit=(byte>>(7-(bitpos%8)))&1
            val=(val<<1)|bit
            bitpos+=1
        return val
    nbits = readbits(5)
    for _ in range(4):
        readbits(nbits)
    return bitpos

def parse_defineshape(data):
    # DefineShape / DefineShape2/3: id(2), rect, then shapewithstyle
    cid = u16(data,0)
    bitpos = 2*8
    bitpos = parse_rect_bits(data, bitpos)
    bytepos = (bitpos+7)//8
    # fillstylearray
    count = data[bytepos]
    bytepos+=1
    if count==0xff:
        count = u16(data,bytepos); bytepos+=2
    bitmap_ids=[]
    for i in range(count):
        fsty = data[bytepos]; bytepos+=1
        if fsty in (0x00,): # solid
            bytepos += 3 # or 4 for shape3 with alpha; assume DefineShape (tag2) rgb only -> 3
        elif fsty in (0x10,0x12,0x13): # gradient
            # matrix then gradient records - complex, skip robustly not needed
            pass
        elif fsty in (0x40,0x41,0x42,0x43): # bitmap fill
            bmid = u16(data,bytepos); bytepos+=2
            bitmap_ids.append(bmid)
            # matrix follows - variable length, but we only need bitmap id so stop here for our known simple case
        else:
            pass
    return cid, count, bitmap_ids

if __name__=='__main__':
    path=sys.argv[1]
    full,sig,ver = read_swf(path)
    tags = parse_tags(full)
    for t in tags:
        if t['type']==2:
            cid,count,bmids = parse_defineshape(t['data'])
            print(f'shape id={cid:4d} fillstyles={count} bitmap_ids={bmids}')
