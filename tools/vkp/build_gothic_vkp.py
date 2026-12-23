import struct, sys, capstone, os
from _paths import MAINRAW, OUT
BASE = 0x44140000
DRAW = 0x45256EC5      # orig NowPlaying draw (thumb)
DRAWRECT = 0x45306941  # lib DrawRect(x1,y1,x2,y2,pen,brush) (thumb, AAPCS confirmed by disasm)
WRAP = 0x4454E080      # verified 1394 bytes free 0xFF
PTR  = 0x45257518      # page-table draw pointer (redirect proven on-device)
md = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB)

COLOR = int(sys.argv[1], 16) if len(sys.argv) > 1 else 0x0000C800  # gothic dark red RGB565

# Candidate orange-chrome zones on 176x220 NowPlaying (best-effort; refine after flash).
# Each: (x1,y1,x2,y2). Overlay-drawn on top of orig content, so only these bands recolor.
RECTS = [
    (0,   0,   176, 18),   # top status/title strip
    (6,   176, 170, 190),  # progress-bar band (Walkman orange bar)
]

LDR_PC = {'r0':0x4800,'r1':0x4900,'r2':0x4A00,'r3':0x4B00,'r7':0x4F00}

# ---- build instruction stream ----
# prologue: push {r4-r7,lr}; stash args; call orig draw; save ret in r6
code = [
    0xB5F0,                 # push {r4,r5,r6,r7,lr}
    0xB40F,                 # push {r0,r1,r2,r3}
    0x9800, 0x9901, 0x9A02, 0x9B03,   # reload orig args
    ('ldrpc','r7','DRAW'),
    0x47B8,                 # blx r7
    0x4606,                 # mov r6,r0  (save orig ret)
]
# per rect: pen/brush on stack, coords in r0-r3, blx DrawRect, clean 8
literal_order = ['DRAW','COL','DRECT']
for i,_ in enumerate(RECTS):
    literal_order += ['X1_%d'%i,'Y1_%d'%i,'X2_%d'%i,'Y2_%d'%i]
for i,(x1,y1,x2,y2) in enumerate(RECTS):
    code += [
        ('ldrpc','r0','COL'),
        ('ldrpc','r1','COL'),
        0xB403,             # push {r0,r1}  -> [sp]=pen,[sp+4]=brush
        ('ldrpc','r0','X1_%d'%i),
        ('ldrpc','r1','Y1_%d'%i),
        ('ldrpc','r2','X2_%d'%i),
        ('ldrpc','r3','Y2_%d'%i),
        ('ldrpc','r7','DRECT'),
        0x47B8,             # blx r7
        0xB002,             # add sp,#8
    ]
# epilogue: r0=saved ret; discard stash; pop
code += [
    0x4630,                 # mov r0,r6
    0xB004,                 # add sp,#16
    0xBDF0,                 # pop {r4,r5,r6,r7,pc}
]

# ---- pass 1: layout ----
addr=0; laid=[]
for it in code: laid.append((addr,it)); addr+=2
pool=(addr+3)&~3
vals={'DRAW':DRAW,'COL':COLOR,'DRECT':DRAWRECT}
for i,(x1,y1,x2,y2) in enumerate(RECTS):
    vals['X1_%d'%i]=x1; vals['Y1_%d'%i]=y1; vals['X2_%d'%i]=x2; vals['Y2_%d'%i]=y2
# unique-preserve order
seen=set(); order=[n for n in literal_order if not (n in seen or seen.add(n))]
la={n:pool+i*4 for i,n in enumerate(order)}

# ---- pass 2: encode ----
out=bytearray()
for a,it in laid:
    if isinstance(it,int): out+=struct.pack('<H',it)
    else:
        _,reg,ln=it; pc=(a+4)&~3; off=la[ln]-pc
        assert 0<=off<1024 and off%4==0,(hex(a),ln,off)
        out+=struct.pack('<H',LDR_PC[reg]|(off>>2))
while len(out)<pool: out+=b'\x00\x00'
for n in order: out+=struct.pack('<I',vals[n])

# ---- verify ----
print('=== gothic wrapper @0x%08X (len %d) ==='%(WRAP,len(out)))
for ins in md.disasm(bytes(out[:pool]),WRAP):
    print('%08x: %-8s %s'%(ins.address,ins.mnemonic,ins.op_str))
print('--- literals ---')
for i,n in enumerate(order):
    print('  %-6s = 0x%08X'%(n,struct.unpack('<I',out[pool+i*4:pool+i*4+4])[0]))

d=open(MAINRAW,'rb').read()
foff=WRAP-BASE
assert d[foff:foff+len(out)]==b'\xff'*len(out),'inject space not free FF'
assert struct.unpack('<I',d[PTR-BASE:PTR-BASE+4])[0]==DRAW,'draw ptr mismatch'
print('OK: %d bytes, free space + draw ptr verified'%len(out))

# ---- emit VKP ----
tag='0x%04X'%COLOR
pl=['; W810 SW-R4EA031',
    '; MediaPlayer NowPlaying GOTHIC recolor (self-contained, no ElfPack)',
    '; orig draw + red DrawRect over %d chrome zones'%len(RECTS),
    '+44140000',
    '%08X: %s %s'%(PTR-BASE,struct.pack('<I',DRAW).hex().upper(),struct.pack('<I',WRAP|1).hex().upper())]
for i in range(0,len(out),16):
    c=out[i:i+16]; pl.append('%08X: %s %s'%(WRAP-BASE+i,'FF'*len(c),c.hex().upper()))
open(os.path.join(OUT,'mp_gothic_%s.vkp'%tag),'w').write('\n'.join(pl)+'\n')
rv=['; REVERT gothic recolor','+44140000',
    '%08X: %s %s'%(PTR-BASE,struct.pack('<I',WRAP|1).hex().upper(),struct.pack('<I',DRAW).hex().upper())]
for i in range(0,len(out),16):
    c=out[i:i+16]; rv.append('%08X: %s %s'%(WRAP-BASE+i,c.hex().upper(),'FF'*len(c)))
open(os.path.join(OUT,'mp_gothic_%s_REVERT.vkp'%tag),'w').write('\n'.join(rv)+'\n')

# ---- patched-raw for offline byte re-verify ----
pd=bytearray(d)
pd[PTR-BASE:PTR-BASE+4]=struct.pack('<I',WRAP|1)
pd[foff:foff+len(out)]=out
open(os.path.join(OUT,'MAIN_patched_gothic_%s.raw'%tag),'wb').write(pd)
print('wrote mp_gothic_%s.vkp (+REVERT) + MAIN_patched_gothic_%s.raw'%(tag,tag))
