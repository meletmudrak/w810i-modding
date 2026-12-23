import struct, sys, capstone, os
from _paths import MAINRAW, OUT
BASE = 0x44140000
DRAW = 0x45256EC5
DRAWRECT = 0x45306941
WRAP = 0x4454E080
PTR  = 0x45257518
md = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB)

COLOR = int(sys.argv[1], 16) if len(sys.argv) > 1 else 0x0000C800

# DRAW-BEFORE-ORIG: our red rects paint first (committed same frame), then orig draw
# renders text/icons on top (its bg fills are 0xffff=skip -> our red shows through).
# Chrome bands only, so album/video center stays the player's own content.
RECTS = [
    (0, 140, 176, 220),   # whole bottom = the orange chrome zone (progress+time+softkeys)
]
LDR_PC = {'r0':0x4800,'r1':0x4900,'r2':0x4A00,'r3':0x4B00,'r7':0x4F00}

code = [
    0xB5F0,                 # push {r4,r5,r6,r7,lr}
    0xB40F,                 # push {r0,r1,r2,r3}     stash orig args
]
lit_order = ['DRAW','COL','DRECT']
for i,_ in enumerate(RECTS):
    lit_order += ['X1_%d'%i,'Y1_%d'%i,'X2_%d'%i,'Y2_%d'%i]
# rects FIRST
for i,_ in enumerate(RECTS):
    code += [
        ('ldrpc','r0','COL'), ('ldrpc','r1','COL'), 0xB403,
        ('ldrpc','r0','X1_%d'%i), ('ldrpc','r1','Y1_%d'%i),
        ('ldrpc','r2','X2_%d'%i), ('ldrpc','r3','Y2_%d'%i),
        ('ldrpc','r7','DRECT'), 0x47B8, 0xB002,
    ]
# then orig draw with restored args; return its r0
code += [
    0x9800, 0x9901, 0x9A02, 0x9B03,
    ('ldrpc','r7','DRAW'), 0x47B8,
    0xB004,                 # add sp,#16   discard stash
    0xBDF0,                 # pop {r4,r5,r6,r7,pc}   (r0 = orig ret)
]

addr=0; laid=[]
for it in code: laid.append((addr,it)); addr+=2
pool=(addr+3)&~3
vals={'DRAW':DRAW,'COL':COLOR,'DRECT':DRAWRECT}
for i,(x1,y1,x2,y2) in enumerate(RECTS):
    vals['X1_%d'%i]=x1; vals['Y1_%d'%i]=y1; vals['X2_%d'%i]=x2; vals['Y2_%d'%i]=y2
seen=set(); order=[n for n in lit_order if not (n in seen or seen.add(n))]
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

print('=== gothic-PRE wrapper @0x%08X (len %d) ==='%(WRAP,len(out)))
for ins in md.disasm(bytes(out[:pool]),WRAP):
    print('%08x: %-8s %s'%(ins.address,ins.mnemonic,ins.op_str))
for i,n in enumerate(order):
    print('  %-6s = 0x%08X'%(n,struct.unpack('<I',out[pool+i*4:pool+i*4+4])[0]))

d=open(MAINRAW,'rb').read(); foff=WRAP-BASE
assert d[foff:foff+len(out)]==b'\xff'*len(out),'inject space not free'
assert struct.unpack('<I',d[PTR-BASE:PTR-BASE+4])[0]==DRAW,'ptr mismatch'
print('OK free+ptr verified, %d bytes'%len(out))

tag='0x%04X'%COLOR
pl=['; W810 SW-R4EA031','; MediaPlayer GOTHIC recolor - DRAW BEFORE ORIG (red bg persists through orig draw)','+44140000',
    '%08X: %s %s'%(PTR-BASE,struct.pack('<I',DRAW).hex().upper(),struct.pack('<I',WRAP|1).hex().upper())]
for i in range(0,len(out),16):
    c=out[i:i+16]; pl.append('%08X: %s %s'%(WRAP-BASE+i,'FF'*len(c),c.hex().upper()))
open(os.path.join(OUT,'mp_gothic_pre_%s.vkp'%tag),'w').write('\n'.join(pl)+'\n')
rv=['; REVERT gothic-pre','+44140000','%08X: %s %s'%(PTR-BASE,struct.pack('<I',WRAP|1).hex().upper(),struct.pack('<I',DRAW).hex().upper())]
for i in range(0,len(out),16):
    c=out[i:i+16]; rv.append('%08X: %s %s'%(WRAP-BASE+i,c.hex().upper(),'FF'*len(c)))
open(os.path.join(OUT,'mp_gothic_pre_%s_REVERT.vkp'%tag),'w').write('\n'.join(rv)+'\n')
print('wrote mp_gothic_pre_%s.vkp (+REVERT)'%tag)
