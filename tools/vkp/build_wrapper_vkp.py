import struct, sys, capstone, os
from _paths import MAINRAW, OUT

BASE = 0x44140000
PAL  = 0x4C2DF7B8      # palette base (RAM)
CUR  = 0x4C0492C4      # current-index byte (RAM)
DRAW = 0x45256EC5      # original NowPlaying draw fn (thumb)
WRAP = 0x4454E080      # injection address (free 0xFF space, mem)
PTR  = 0x45257518      # page-table draw pointer to redirect
RED  = int(sys.argv[1], 16) if len(sys.argv) > 1 else 0x00FF0000  # 32-bit palette color

# palette entry offsets: index*4  (24=0x60, 17=0x44, 37=0x94)
OFF24, OFF17, OFF37 = 0x60, 0x44, 0x94

md = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB)

# instruction stream. int = raw thumb halfword; tuple = pc-relative ldr placeholder
LDR_PC = {'r0':0x4800,'r1':0x4900,'r3':0x4B00,'r6':0x4E00,'r7':0x4F00}
code = [
    0xB5F0,                 # push {r4,r5,r6,r7,lr}
    0xB40F,                 # push {r0,r1,r2,r3}          stash args [sp..sp+12]
    ('ldrpc','r7','PAL'),   # r7 = palette base
    ('ldrpc','r6','RED'),   # r6 = red
    0x2560,                 # movs r5,#0x60   (idx24)
    0x5978,                 # ldr  r0,[r7,r5]
    0xB401,                 # push {r0}
    0x517E,                 # str  r6,[r7,r5]
    0x2544,                 # movs r5,#0x44   (idx17)
    0x5978,                 # ldr  r0,[r7,r5]
    0xB401,                 # push {r0}
    0x517E,                 # str  r6,[r7,r5]
    0x2594,                 # movs r5,#0x94   (idx37)
    0x5978,                 # ldr  r0,[r7,r5]
    0xB401,                 # push {r0}
    0x517E,                 # str  r6,[r7,r5]
    ('ldrpc','r1','CUR'),   # r1 = current-index addr
    0x20FF,                 # movs r0,#0xFF
    0x7008,                 # strb r0,[r1]                invalidate current index
    0x9803,                 # ldr  r0,[sp,#12]            reload args (3 palette pushes above)
    0x9904,                 # ldr  r1,[sp,#16]
    0x9A05,                 # ldr  r2,[sp,#20]
    0x9B06,                 # ldr  r3,[sp,#24]
    ('ldrpc','r7','DRAW'),  # r7 = original draw
    0x47B8,                 # blx  r7
    0x4606,                 # mov  r6,r0                  save return
    ('ldrpc','r7','PAL'),   # r7 = palette base (reload)
    0x2594,                 # movs r5,#0x94
    0xBC01,                 # pop  {r0}                   orig37
    0x5178,                 # str  r0,[r7,r5]
    0x2544,                 # movs r5,#0x44
    0xBC01,                 # pop  {r0}                   orig17
    0x5178,                 # str  r0,[r7,r5]
    0x2560,                 # movs r5,#0x60
    0xBC01,                 # pop  {r0}                   orig24
    0x5178,                 # str  r0,[r7,r5]
    0xB004,                 # add  sp,#16                 discard arg-stash
    0x4630,                 # mov  r0,r6                  return draw value
    0xBDF0,                 # pop  {r4,r5,r6,r7,pc}
]

# ---- pass 1: addresses ----
addr = 0
laid = []
for item in code:
    laid.append((addr, item)); addr += 2
code_end = addr
pool_start = (code_end + 3) & ~3           # word align
literals = {'PAL':PAL,'RED':RED,'CUR':CUR,'DRAW':DRAW}
order = ['PAL','RED','CUR','DRAW']
lit_addr = {name: pool_start + i*4 for i,name in enumerate(order)}

# ---- pass 2: encode ----
out = bytearray()
for a, item in laid:
    if isinstance(item, int):
        out += struct.pack('<H', item)
    else:
        _, reg, litname = item
        pc = (a + 4) & ~3
        off = lit_addr[litname] - pc
        assert 0 <= off < 1024 and off % 4 == 0, (hex(a), litname, off)
        out += struct.pack('<H', LDR_PC[reg] | (off >> 2))
# pad to pool
while len(out) < pool_start:
    out += b'\x00\x00'
for name in order:
    out += struct.pack('<I', literals[name])

# ---- verify by disassembly ----
print('=== wrapper disassembly @0x%08X (len %d) ===' % (WRAP, len(out)))
for ins in md.disasm(bytes(out[:pool_start]), WRAP):
    print('%08x: %-8s %s' % (ins.address, ins.mnemonic, ins.op_str))
print('--- literal pool ---')
for i,name in enumerate(order):
    a = pool_start + i*4
    print('%08x: %-4s = 0x%08X' % (WRAP+a, name, struct.unpack('<I', out[a:a+4])[0]))

# ---- verify target space is free 0xFF ----
maindata = open(MAINRAW, 'rb').read()
foff = WRAP - BASE
region = maindata[foff:foff+len(out)]
assert region == b'\xFF' * len(out), 'target injection space NOT free 0xFF! first non-FF at +%d' % next((i for i,b in enumerate(region) if b!=0xFF), -1)
# verify the redirected pointer currently holds DRAW
cur_ptr = struct.unpack('<I', maindata[PTR-BASE:PTR-BASE+4])[0]
assert cur_ptr == DRAW, 'draw pointer mismatch: 0x%08X' % cur_ptr
print('OK: %d bytes free at file 0x%X; draw ptr @0x%08X = 0x%08X verified' % (len(out), foff, PTR, cur_ptr))

# ---- emit VKP (elves-proven style: +44140000 directive, file offsets, 16B lines) ----
ptr_old = struct.pack('<I', DRAW).hex().upper()          # C56E2545
ptr_new = struct.pack('<I', WRAP | 1).hex().upper()      # wrapper|thumb
vkp = ['; W810 SW-R4EA031',
       '; MediaPlayer NowPlaying player-only recolor (self-contained, no ElfPack)',
       '; palette idx 24/17/37 -> 0x%08X, call orig draw, restore' % RED,
       '+44140000',
       '%08X: %s %s' % (PTR - BASE, ptr_old, ptr_new)]
for i in range(0, len(out), 16):
    chunk = out[i:i+16]
    vkp.append('%08X: %s %s' % (WRAP - BASE + i, 'FF' * len(chunk), chunk.hex().upper()))
open(os.path.join(OUT, 'mp_playeronly_red_0x%08X.vkp' % RED), 'w').write('\n'.join(vkp) + '\n')

# revert
rev = ['; REVERT player-only recolor', '+44140000',
       '%08X: %s %s' % (PTR - BASE, ptr_new, ptr_old)]
for i in range(0, len(out), 16):
    chunk = out[i:i+16]
    rev.append('%08X: %s %s' % (WRAP - BASE + i, chunk.hex().upper(), 'FF' * len(chunk)))
open(os.path.join(OUT, 'mp_playeronly_red_0x%08X_REVERT.vkp' % RED), 'w').write('\n'.join(rev) + '\n')
codehex = out.hex().upper()

print('\n=== VKP ===')
print('\n'.join(vkp))
print('\nfree-space check needed at file 0x%X for %d bytes' % (WRAP-BASE, len(out)))
