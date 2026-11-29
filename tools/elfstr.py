"""Cadenas de texto de los ELF del juego (SLUS_204.69 y los OVL) y quién las usa.

Una cadena es una secuencia de ASCII imprimible o EUC terminada en NUL. Sus
referencias: palabras de 32 bits alineadas en los segmentos con el valor de su
dirección, y pares lui/addiu (o lui/ori) en el código que la arman.
"""
import re
import struct


class Elf:
    def __init__(self, data):
        assert data[:4] == b'\x7fELF'
        self.data = data
        phoff = struct.unpack_from('<I', data, 28)[0]
        phnum = struct.unpack_from('<H', data, 44)[0]
        self.segs = []
        for i in range(phnum):
            t, off, va, pa, fs, ms, fl, al = struct.unpack_from('<8I', data, phoff + i * 32)
            if t == 1 and fs:
                self.segs.append((va, off, fs, fl))
        shoff = struct.unpack_from('<I', data, 32)[0]
        shnum, shstr = struct.unpack_from('<HH', data, 48)
        secs = [struct.unpack_from('<10I', data, shoff + i * 40) for i in range(shnum)]
        so = secs[shstr][4]
        self.sections = {}
        for s in secs:
            name = data[so + s[0]:data.index(b'\0', so + s[0])].decode()
            self.sections[name] = (s[3], s[4], s[5], s[2])     # addr, off, size, flags
        self.funcs = {}         # dirección -> nombre de cada función (tabla de símbolos)
        for s in secs:
            if s[1] != 2:       # SHT_SYMTAB
                continue
            strtab = secs[s[6]][4]
            for i in range(s[5] // 16):
                nm, val, size, info = struct.unpack_from('<IIIB', data, s[4] + i * 16)
                if info & 15 == 2:      # STT_FUNC
                    self.funcs[val] = data[strtab + nm:data.index(b'\0', strtab + nm)].decode()

    def off(self, addr):
        for va, off, fs, fl in self.segs:
            if va <= addr < va + fs:
                return off + addr - va
        return None

    def addr(self, off):
        for va, o, fs, fl in self.segs:
            if o <= off < o + fs:
                return va + off - o
        return None


TEXT = re.compile(rb'(?:[\x20-\x7e\n\t]|[\xa1-\xfe][\xa1-\xfe])+\x00')


def strings(elf, sections):
    """{dirección: bytes} de las cadenas en esas secciones."""
    out = {}
    for name in sections:
        if name not in elf.sections:
            continue
        addr, off, size, _ = elf.sections[name]
        blob = elf.data[off:off + size]
        for m in TEXT.finditer(blob):
            if m.start() % 4 == 0 or blob[m.start() - 1] == 0:
                out[addr + m.start()] = m.group()[:-1]
    return out


def references(elf, targets, code_sections, data_sections, gp=None):
    """{dirección: [(tipo, offsets en el archivo)]}: tipo word, pair (lui, addiu) o gp."""
    refs = {a: [] for a in targets}
    for name in data_sections:
        if name not in elf.sections:
            continue
        addr, off, size, _ = elf.sections[name]
        for i in range(0, size - 3, 4):
            v = struct.unpack_from('<I', elf.data, off + i)[0]
            if v in refs:
                refs[v].append(('word', off + i))
    for name in code_sections:
        if name not in elf.sections:
            continue
        addr, off, size, _ = elf.sections[name]
        hi = {}     # registro -> (valor lui, offset)
        for i in range(0, size - 3, 4):
            w = struct.unpack_from('<I', elf.data, off + i)[0]
            op = w >> 26
            rs, rt = (w >> 21) & 31, (w >> 16) & 31
            imm = w & 0xffff
            if op == 0x0f:
                hi[rt] = (imm << 16, off + i)
            elif gp is not None and op == 0x09 and rs == 28:   # addiu rX, gp, imm
                v = (gp + (imm - 0x10000 if imm & 0x8000 else imm)) & 0xffffffff
                if v in refs:
                    refs[v].append(('gp', off + i))
            elif op in (0x09, 0x0d, 0x19) and rs in hi:     # addiu, ori, daddiu
                base, lo_off = hi[rs]
                v = base + (imm - 0x10000 if imm & 0x8000 and op != 0x0d else imm)
                v &= 0xffffffff
                if v in refs:
                    refs[v].append(('pair', lo_off, off + i))
            elif op in (2, 3) or (op == 0 and (w & 63) in (8, 9)):
                pass
        # el estado de los lui se reinicia en cada función no es necesario: los pares están cerca
    return refs
