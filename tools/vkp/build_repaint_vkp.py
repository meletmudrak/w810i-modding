import struct, sys, capstone, os
from _paths import MAINRAW, OUT
BASE = 0x44140000
DRAW = 0x45256EC5      # orig NowPlaying draw (thumb)
DRAWRECT = 0x45306941  # lib DrawRect(x1,y1,x2,y2,pen,brush) (thumb)
WRAP = 0x4454E080
PTR  = 0x45257518
md = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB)

# test rectangle + color (RGB565 red default). Proves DrawRect+hook pipeline.
# BIG centered rect (screen 176x220) leaving a ~24px player border on every side ->
# one decisive flash: red rect w/ visible player border = pipeline OK; nothing = GC-layer wrong.
COLOR = int(sys.argv[1], 16) if len(sys.argv) > 1 else 0x0000F800
X1, Y1, X2, Y2 = 24, 24, 152, 196

LDR_PC = {'r0':0x4800,'r1':0x4900,'r2':0x4A00,'r3':0x4B00,'r7':0x4F00}
code = [
    0xB5F0,                 # push {r4,r5,r6,r7,lr}
    0xB40F,                 # push {r0,r1,r2,r3}        stash args
    # call orig draw with original r0-r3
    0x9800,                 # ldr r0,[sp,#0]
    0x9901,                 # ldr r1,[sp,#4]
    0x9A02,                 # ldr r2,[sp,#8]
    0x9B03,                 # ldr r3,[sp,#12]
    ('ldrpc','r7','DRAW'),  # r7 = orig draw
    0x47B8,                 # blx r7
    0x4606,                 # mov r6,r0                 save return
    # DrawRect(X1,Y1,X2,Y2, pen=COLOR, brush=COLOR)
    ('ldrpc','r0','COL'),   # r0 = color (pen)
    ('ldrpc','r1','COL'),   # r1 = color (brush)
    0xB403,                 # push {r0,r1}              stack args: [sp]=pen,[sp+4]=brush
    ('ldrpc','r0','X1'),
    ('ldrpc','r1','Y1'),
    ('ldrpc','r2','X2'),
    ('ldrpc','r3','Y2'),
    ('ldrpc','r7','DRECT'),
    0x47B8,                 # blx r7  (DrawRect)
    0xB002,                 # add sp,#8                 clean stack args
    0x4630,                 # mov r0,r6                 return orig draw value
    0xB004,                 # add sp,#16                discard stash
    0xBDF0,                 # pop {r4,r5,r6,r7,pc}
]

addr=0; laid=[]
for it in code: laid.append((addr,it)); addr+=2
pool=(addr+3)&~3
order=['DRAW','COL','X1','Y1','X2','Y2','DRECT']
vals={'DRAW':DRAW,'COL':COLOR,'X1':X1,'Y1':Y1,'X2':X2,'Y2':Y2,'DRECT':DRAWRECT}
la={n:pool+i*4 for i,n in enumerate(order)}
out=bytearray()
for a,it in laid:
    if isinstance(it,int): out+=struct.pack('<H',it)
    else:
        _,reg,ln=it; pc=(a+4)&~3; off=la[ln]-pc
        assert 0<=off<1024 and off%4==0,(hex(a),ln,off)
        out+=struct.pack('<H',LDR_PC[reg]|(off>>2))
while len(out)<pool: out+=b'\x00\x00'
for n in order: out+=struct.pack('<I',vals[n])

print('=== repaint wrapper @0x%08X (len %d) ==='%(WRAP,len(out)))
for ins in md.disasm(bytes(out[:pool]),WRAP):
    print('%08x: %-8s %s'%(ins.address,ins.mnemonic,ins.op_str))
for i,n in enumerate(order):
    print('  %-6s = 0x%08X'%(n,struct.unpack('<I',out[pool+i*4:pool+i*4+4])[0]))

d=open(MAINRAW,'rb').read()
foff=WRAP-BASE
assert d[foff:foff+len(out)]==b'\xff'*len(out),'inject space not free'
assert struct.unpack('<I',d[PTR-BASE:PTR-BASE+4])[0]==DRAW,'ptr mismatch'
print('OK free+ptr verified, %d bytes'%len(out))

pl=['; W810 SW-R4EA031','; MP repaint TEST: orig draw + DrawRect red box (proves ElfPack-free repaint)','+44140000',
    '%08X: %s %s'%(PTR-BASE,struct.pack('<I',DRAW).hex().upper(),struct.pack('<I',WRAP|1).hex().upper())]
for i in range(0,len(out),16):
    c=out[i:i+16]; pl.append('%08X: %s %s'%(WRAP-BASE+i,'FF'*len(c),c.hex().upper()))
open(os.path.join(OUT,'mp_repaint_test_0x%04X.vkp'%COLOR),'w').write('\n'.join(pl)+'\n')
rv=['; REVERT repaint test','+44140000','%08X: %s %s'%(PTR-BASE,struct.pack('<I',WRAP|1).hex().upper(),struct.pack('<I',DRAW).hex().upper())]
for i in range(0,len(out),16):
    c=out[i:i+16]; rv.append('%08X: %s %s'%(WRAP-BASE+i,c.hex().upper(),'FF'*len(c)))
open(os.path.join(OUT,'mp_repaint_test_0x%04X_REVERT.vkp'%COLOR),'w').write('\n'.join(rv)+'\n')
print('wrote mp_repaint_test_0x%04X.vkp (+REVERT)'%COLOR)
