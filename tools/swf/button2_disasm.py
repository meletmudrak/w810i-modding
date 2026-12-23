import struct, sys
from swf_dump import read_swf, parse_tags
from avm1_disasm import disasm

def u16(b,o): return struct.unpack('<H',b[o:o+2])[0]

def parse_button2(data):
    cid = u16(data,0)
    flags = data[2]
    action_offset = u16(data,3)
    pos = 5
    # button records until offset==0 terminator (skip - we don't need records here)
    # button2 records: state flags(1), charid(2), depth(2), matrix, [cxform+alpha if flag], next record offset already consumed via 'end record' with offset 0 marker at start of each record actually
    # Simplify: just jump straight to action table using action_offset from tag start (offset relative to itself, field at pos=3, relative to the position right after this field, i.e. byte 5)
    if action_offset == 0:
        return cid, []
    action_start = 3 + action_offset  # offset is measured from the field itself (byte pos 3)
    apos = action_start
    conditions = []
    while True:
        cond_len = u16(data, apos)
        cond_flags = u16(data, apos+2)
        action_data_start = apos+4
        if cond_len == 0:
            action_data = data[action_data_start:]
            conditions.append((cond_flags, action_data))
            break
        else:
            action_data = data[action_data_start: apos+cond_len]
            conditions.append((cond_flags, action_data))
            apos += cond_len
    return cid, conditions

CONDFLAGS = [
    (0x0001,'IdleToOverUp'),(0x0002,'OverUpToIdle'),(0x0004,'OverUpToOverDown'),
    (0x0008,'OverDownToOverUp'),(0x0010,'OverDownToOutDown'),(0x0020,'OutDownToOverDown'),
    (0x0040,'OutDownToIdle'),(0x0080,'IdleToOverDown'),(0x0100,'OverDownToIdle'),
]

def keycode(flags):
    return (flags >> 9) & 0x7f

if __name__ == '__main__':
    path = sys.argv[1]
    full, sig, ver = read_swf(path)
    tags = parse_tags(full)
    for t in tags:
        if t['type'] == 34:
            cid, conds = parse_button2(t['data'])
            print('DefineButton2 id', cid, 'conditions:', len(conds))
            for flags, adata in conds:
                names = [n for bit,n in CONDFLAGS if flags & bit]
                kc = keycode(flags)
                print(f'--- cond flags=0x{flags:04x} transitions={names} keycode={kc} ---')
                print(disasm(adata))
