import capstone, struct, sys, os

BASE = 0x44140000
from _paths import MAINRAW as MAIN, OUT
md = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB)

# 5 NowPlaying accent-color sources in FUN_45256da0. Each is a 4-byte
# `bl 0x4530803c` whose result r0 (a palette-resolved RGB565) is stored by the
# very next `strh r0,[r5,#imm]` into the page-struct color field. Replacing the
# bl with `movw r0,#RED` (also 4 bytes) forces a fixed color, bypassing the
# runtime palette/theme entirely.
SITES = [
    (0x45256de8, 0xd2, 'idx24 a'),
    (0x45256e06, 0xd6, 'idx24 b'),
    (0x45256e28, 0xda, 'idx37'),
    (0x45256e48, 0xe2, 'idx17 a'),
    (0x45256e54, 0xe6, 'idx17 b'),
]

def movw_r0(imm16):
    imm4 = (imm16 >> 12) & 0xF; i = (imm16 >> 11) & 1
    imm3 = (imm16 >> 8) & 7; imm8 = imm16 & 0xFF
    hw1 = (0b11110 << 11) | (i << 10) | (0b100100 << 4) | imm4
    hw2 = (imm3 << 12) | imm8
    return struct.pack('<HH', hw1, hw2)

def main(color):
    data = bytearray(open(MAIN, 'rb').read())
    new_bytes = movw_r0(color)
    # sanity: encoding must round-trip
    ins = list(md.disasm(new_bytes, 0))
    assert len(ins) == 1 and ins[0].mnemonic == 'movw' and ins[0].op_str == 'r0, #%#x' % color, ins

    vkp = []
    vkp.append('; W810i R4EA031 MediaPlayer NowPlaying accent -> RGB565 0x%04X' % color)
    vkp.append('; forces 5 accent colors in FUN_45256da0 to a fixed value')
    vkp.append('; bl 0x4530803c  ->  movw r0,#0x%04X' % color)
    for addr, field, tag in SITES:
        off = addr - BASE
        old = bytes(data[off:off+4])
        # verify it's the expected bl
        oi = list(md.disasm(old, addr))
        assert oi and oi[0].mnemonic == 'bl' and '0x4530803c' in oi[0].op_str, (hex(addr), old.hex(), oi and oi[0].op_str)
        vkp.append('0x%08X: %s %s   ; +0x%02X %s' % (off, old.hex().upper(), new_bytes.hex().upper(), field, tag))
        data[off:off+4] = new_bytes

    # write patched copy + re-verify by disassembling each site
    outmain = os.path.join(OUT, 'MAIN_patched_mp_0x%04X.raw' % color)
    open(outmain, 'wb').write(data)
    print('=== verify patched sites ===')
    for addr, field, tag in SITES:
        off = addr - BASE
        seg = bytes(data[off:off+6])
        for ins in md.disasm(seg, addr):
            print('  %08x: %-8s %s' % (ins.address, ins.mnemonic, ins.op_str))
        print('  ---')
    vkptext = '\n'.join(vkp) + '\n'
    outvkp = os.path.join(OUT, 'mediaplayer_red_0x%04X.vkp' % color)
    open(outvkp, 'w').write(vkptext)
    print('\n' + vkptext)
    print('patched MAIN ->', outmain)
    print('VKP ->', outvkp)

if __name__ == '__main__':
    color = int(sys.argv[1], 16) if len(sys.argv) > 1 else 0xF800
    main(color)
