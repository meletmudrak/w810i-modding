import struct, zlib, sys
from collections import Counter

def read_swf(path):
    data = open(path,'rb').read()
    sig = data[:3]
    ver = data[3]
    filelen = struct.unpack('<I', data[4:8])[0]
    if sig == b'CWS':
        body = zlib.decompress(data[8:])
        full = data[:8] + body
    elif sig == b'FWS':
        full = data
    else:
        raise ValueError('bad sig %r' % sig)
    return full, sig, ver

def parse_tags(full):
    pos = 8
    nbits = full[pos] >> 3
    totalbits = 5 + 4*nbits
    nbytes = (totalbits+7)//8
    pos += nbytes
    pos += 2  # framerate
    pos += 2  # framecount
    tags = []
    while pos < len(full):
        tagcode_len = struct.unpack('<H', full[pos:pos+2])[0]
        tagtype = tagcode_len >> 6
        taglen = tagcode_len & 0x3f
        hdr_start = pos
        pos += 2
        long_hdr = False
        if taglen == 0x3f:
            taglen = struct.unpack('<I', full[pos:pos+4])[0]
            pos += 4
            long_hdr = True
        tagdata = full[pos:pos+taglen]
        tags.append({'type': tagtype, 'len': taglen, 'data_off': pos, 'hdr_off': hdr_start, 'long_hdr': long_hdr, 'data': tagdata})
        pos += taglen
        if tagtype == 0:
            break
    return tags

TAGNAMES = {
    0:'End',1:'ShowFrame',2:'DefineShape',4:'PlaceObject',5:'RemoveObject',
    6:'DefineBitsJPEG',7:'DefineButton',8:'JPEGTables',9:'SetBackgroundColor',
    10:'DefineFont',11:'DefineText',12:'DoAction',13:'DefineFontInfo',
    14:'DefineSound',15:'StartSound',17:'DefineButtonSound',18:'SoundStreamHead',
    19:'SoundStreamBlock',20:'DefineBitsLossless',21:'DefineBitsJPEG2',
    22:'DefineShape2',23:'DefineButtonCxform',24:'Protect',26:'PlaceObject2',
    28:'RemoveObject2',32:'DefineShape3',33:'DefineText2',34:'DefineButton2',
    35:'DefineBitsJPEG3',36:'DefineBitsLossless2',37:'DefineEditText',
    39:'DefineSprite',43:'FrameLabel',45:'SoundStreamHead2',46:'DefineMorphShape',
    48:'DefineFont2',56:'ExportAssets',57:'ImportAssets',58:'EnableDebugger',
    59:'DoInitAction',60:'DefineVideoStream',65:'ScriptLimits',66:'SetTabIndex',
    69:'FileAttributes',70:'PlaceObject3',76:'DefineFontAlignZones',
    77:'CSMTextSettings',78:'DefineFont3',83:'SymbolClass',88:'DefineFontName',
    9999:'?'
}

if __name__ == '__main__':
    path = sys.argv[1]
    full, sig, ver = read_swf(path)
    print('sig', sig, 'ver', ver, 'len', len(full))
    tags = parse_tags(full)
    print('num top-level tags', len(tags))
    c = Counter(t['type'] for t in tags)
    for k,v in sorted(c.items()):
        print(f'  tag {k:3d} {TAGNAMES.get(k,"?"):20s} count={v}')
