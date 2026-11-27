"""Desensamblador mínimo del EE (MIPS R5900) para ELF: eedis.py ELF DESDE HASTA (hex). Solo para análisis."""
import sys,struct
sys.path.insert(0,sys.path[0])
import mips_base as m
m.I_OPS.update({0x14:'beql',0x15:'bnel',0x16:'blezl',0x17:'bgtzl',0x18:'daddi',0x19:'daddiu',0x1e:'lq',0x1f:'sq',0x37:'ld',0x3f:'sd',0x22:'lwl',0x26:'lwr',0x27:'lwu',0x2a:'swl',0x2e:'swr',0x31:'lwc1',0x39:'swc1'})
m.R_OPS.update({0x2d:'daddu',0x2f:'dsubu',0x38:'dsll',0x3a:'dsrl',0x3b:'dsra',0x3c:'dsll32',0x3e:'dsrl32',0x3f:'dsra32',0x0a:'movz',0x0b:'movn',0x14:'dsllv',0x16:'dsrlv'})
_d=m.dis
def dis(w,pc):
    s=_d(w,pc)
    if s.startswith(('beql','bnel')):
        rs=(w>>21)&31; rt=(w>>16)&31; imm=w&0xffff; simm=imm-0x10000 if imm&0x8000 else imm
        return f"{s.split()[0]} {m.R[rs]},{m.R[rt]},0x{pc+4+simm*4:08x}"
    return s
def load(fn):
    d=open(fn,'rb').read()
    phoff,phnum=struct.unpack_from('<I',d,28)[0],struct.unpack_from('<H',d,44)[0]
    segs=[]
    for i in range(phnum):
        t,off,va,pa,fs,ms=struct.unpack_from('<6I',d,phoff+i*32)
        if t==1: segs.append((va,off,fs))
    return d,segs
def read(d,segs,a,n):
    for va,off,fs in segs:
        if va<=a<va+fs: return d[off+a-va:off+a-va+n]
if __name__=='__main__':
    d,segs=load(sys.argv[1]); a=int(sys.argv[2],16); b=int(sys.argv[3],16)
    code=read(d,segs,a,b-a)
    for i in range(0,len(code),4):
        w=struct.unpack_from('<I',code,i)[0]; print(f'{a+i:08x}: {w:08x}  {dis(w,a+i)}')
