import struct, sys, capstone, os
from _paths import MAINRAW, OUT
BASE = 0x44140000
DRAWRECT = 0x45306941  # DrawRect(x1,y1,x2,y2,pen,brush) thumb
WRAP = 0x4454E080
PTR  = 0x45257518
DRAW = 0x45256EC5
md = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB)

COLOR = int(sys.argv[1], 16) if len(sys.argv) > 1 else 0x0000F800

# ISOLATION TEST: do NOT call orig draw. Just DrawRect fullscreen, return 0.
# Mirrors the proven black-screen stub (which returned 0 with no draw -> black).
#   screen RED  => DrawRect reaches the visible surface during this call -> overlay-ordering was the bug
#   screen BLACK/normal => DrawRect never paints this surface -> must use internal fill 0x45306b64
X1, Y1, X2, Y2 = 0, 0, 176, 220
LDR_PC = {'r0':0x4800,'r1':0x4900,'r2':0x4A00,'r3':0x4B00,'r7':0x4F00}
code = [
    0xB500,                 # push {lr}
    ('ldrpc','r0','COL'),
    ('ldrpc','r1','COL'),
    0xB403,                 # push {r0,r1}   pen,brush
    ('ldrpc','r0','X1'),
    ('ldrpc','r1','Y1'),
    ('ldrpc','r2','X2'),
    ('ldrpc','r3','Y2'),
    ('ldrpc','r7','DRECT'),
    0x47B8,                 # blx r7
    0xB002,                 # add sp,#8
    0x2000,                 # movs r0,#0     return 0 (like proven stub)
    0xBD00,                 # pop {pc}
]
addr=0; laid=[]
for it in code: laid.append((addr,it)); addr+=2
pool=(addr+3)&~3
order=['COL','DRECT','X1','Y1','X2','Y2']
vals={'COL':COLOR,'DRECT':DRAWRECT,'X1':X1,'Y1':Y1,'X2':X2,'Y2':Y2}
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

print('=== isolation wrapper @0x%08X (len %d) ==='%(WRAP,len(out)))
for ins in md.disasm(bytes(out[:pool]),WRAP):
    print('%08x: %-8s %s'%(ins.address,ins.mnemonic,ins.op_str))
for i,n in enumerate(order):
    print('  %-5s = 0x%08X'%(n,struct.unpack('<I',out[pool+i*4:pool+i*4+4])[0]))

d=open(MAINRAW,'rb').read(); foff=WRAP-BASE
assert d[foff:foff+len(out)]==b'\xff'*len(out),'inject space not free'
assert struct.unpack('<I',d[PTR-BASE:PTR-BASE+4])[0]==DRAW,'ptr mismatch'
print('OK free+ptr verified, %d bytes'%len(out))

pl=['; W810 SW-R4EA031','; ISOLATION: DrawRect fullscreen, NO orig draw. red=surface reachable / black=not','+44140000',
    '%08X: %s %s'%(PTR-BASE,struct.pack('<I',DRAW).hex().upper(),struct.pack('<I',WRAP|1).hex().upper())]
for i in range(0,len(out),16):
    c=out[i:i+16]; pl.append('%08X: %s %s'%(WRAP-BASE+i,'FF'*len(c),c.hex().upper()))
open(os.path.join(OUT,'mp_isolation_0x%04X.vkp'%COLOR),'w').write('\n'.join(pl)+'\n')
rv=['; REVERT isolation','+44140000','%08X: %s %s'%(PTR-BASE,struct.pack('<I',WRAP|1).hex().upper(),struct.pack('<I',DRAW).hex().upper())]
for i in range(0,len(out),16):
    c=out[i:i+16]; rv.append('%08X: %s %s'%(WRAP-BASE+i,c.hex().upper(),'FF'*len(c)))
open(os.path.join(OUT,'mp_isolation_0x%04X_REVERT.vkp'%COLOR),'w').write('\n'.join(rv)+'\n')
print('wrote mp_isolation_0x%04X.vkp (+REVERT)'%COLOR)
