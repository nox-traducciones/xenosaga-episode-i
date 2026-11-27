"""Contenedor FL00 de Xenosaga I y las clases Java que guarda.

Los guiones del juego (.evt) son clases Java compiladas (versión 45.3)
empaquetadas en un FL00:

  0x00  'FL00', u16 0, u16 número de carpetas, u32 tamaño total
  luego, por carpeta: u32 offset del nombre, u16 largo del nombre,
  u16 número de archivos; y tras cada carpeta, sus archivos:
  u32 offset del nombre, u32 largo del nombre, u32 offset, u32 tamaño.
  Los datos van alineados a 4 y la tabla de nombres va al final (alineada a 4).

En las clases, las cadenas UTF8 del constant pool llevan un NUL al final que
cuenta en el largo. El texto que ve el jugador son las cadenas que usa una
constante String (tag 8).
"""
import struct


def align(n, a=4):
    return (n + a - 1) // a * a


class FL00:
    def __init__(self, data):
        assert data[:4] == b'FL00', 'no es FL00'
        self.head = data[:8]
        ndirs = struct.unpack_from('<H', data, 6)[0]
        assert struct.unpack_from('<I', data, 8)[0] == len(data)
        pos = 12
        self.dirs = []          # [(nameoff, namelen, [ [nameoff, namelen, off, size] ])]
        offsets = []
        for _ in range(ndirs):
            noff, nlen, nfiles = struct.unpack_from('<IHH', data, pos)
            pos += 8
            files = []
            for _ in range(nfiles):
                e = list(struct.unpack_from('<IIII', data, pos))
                pos += 16
                files.append(e)
                offsets.append(e[2])
            self.dirs.append((noff, nlen, files))
        self.table_end = pos
        self.names_off = min(d[0] for d in self.dirs)
        self.names = data[self.names_off:]
        self.datas = [data[f[2]:f[2] + f[3]] for d in self.dirs for f in d[2]]

    def files(self):
        """[(ruta, datos)] en el orden del contenedor."""
        out = []
        i = 0
        for noff, nlen, files in self.dirs:
            dname = self._name(noff, nlen)
            for f in files:
                out.append((dname + '/' + self._name(f[0], f[1]), self.datas[i]))
                i += 1
        return out

    def _name(self, off, n):
        s = off - self.names_off
        return self.names[s:s + n].decode('ascii')

    def build(self, datas=None):
        datas = self.datas if datas is None else datas
        pos = self.table_end
        entries = []
        for d in datas:
            pos = align(pos)
            entries.append((pos, len(d)))
            pos += len(d)
        names_off = align(pos)
        delta = names_off - self.names_off
        total = names_off + len(self.names)
        out = bytearray(total)
        out[:8] = self.head
        struct.pack_into('<I', out, 8, total)
        p = 12
        i = 0
        for noff, nlen, files in self.dirs:
            struct.pack_into('<IHH', out, p, noff + delta, nlen, len(files))
            p += 8
            for f in files:
                struct.pack_into('<IIII', out, p, f[0] + delta, f[1], *entries[i])
                p += 16
                i += 1
        for (off, _), d in zip(entries, datas):
            out[off:off + len(d)] = d
        out[names_off:] = self.names
        return bytes(out)


class JavaClass:
    """Constant pool de una clase; permite cambiar las cadenas UTF8."""

    def __init__(self, data):
        assert data[:4] == b'\xca\xfe\xba\xbe', 'no es una clase Java'
        self.data = data
        count = struct.unpack_from('>H', data, 8)[0]
        pos = 10
        self.pool = [None]      # índice -> (tag, offset, valor)
        i = 1
        while i < count:
            tag = data[pos]
            if tag == 1:
                n = struct.unpack_from('>H', data, pos + 1)[0]
                self.pool.append((1, pos, data[pos + 3:pos + 3 + n]))
                pos += 3 + n
            elif tag in (3, 4):
                self.pool.append((tag, pos, None)); pos += 5
            elif tag in (5, 6):
                self.pool += [(tag, pos, None), None]; pos += 9; i += 1
            elif tag in (7, 8):
                self.pool.append((tag, pos, struct.unpack_from('>H', data, pos + 1)[0])); pos += 3
            elif tag in (9, 10, 11, 12):
                self.pool.append((tag, pos, None)); pos += 5
            else:
                raise ValueError(f'tag {tag} desconocido en {pos:#x}')
            i += 1
        self.pool_end = pos

    def strings(self):
        """Índices UTF8 usados por constantes String, en orden del pool, sin repetir."""
        seen = []
        for e in self.pool:
            if e and e[0] == 8 and e[2] not in seen:
                seen.append(e[2])
        return seen

    def text(self, idx):
        raw = self.pool[idx][2]
        return raw[:-1] if raw.endswith(b'\0') else raw

    def utf8(self, idx):
        return self.text(idx).decode('ascii', 'replace')

    def methods(self):
        """[(nombre, bytecode)] de los métodos con código."""
        d = self.data
        pos = self.pool_end + 6
        n = struct.unpack_from('>H', d, pos)[0]
        pos += 2 + 2 * n
        out = []
        for kind in ('fields', 'methods'):
            n = struct.unpack_from('>H', d, pos)[0]
            pos += 2
            for _ in range(n):
                _, name, _, na = struct.unpack_from('>HHHH', d, pos)
                pos += 8
                for _ in range(na):
                    an, alen = struct.unpack_from('>HI', d, pos)
                    if kind == 'methods' and self.utf8(an) == 'Code':
                        clen = struct.unpack_from('>I', d, pos + 10)[0]
                        out.append((self.utf8(name), d[pos + 14:pos + 14 + clen]))
                    pos += 6 + alen
        return out

    def ldc_strings(self):
        """Índices UTF8 de las String que carga el código, en el orden del código."""
        order = []
        for _, code in self.methods():
            for idx in ldc_refs(code):
                e = self.pool[idx]
                if e and e[0] == 8:
                    order.append(e[2])
        return order

    def build(self, changes):
        """changes: {índice UTF8: bytes sin NUL}."""
        if not changes:
            return self.data
        out = bytearray(self.data[:10])
        last = 10
        for idx in sorted(changes, key=lambda k: self.pool[k][1]):
            tag, off, raw = self.pool[idx]
            out += self.data[last:off]
            new = changes[idx] + b'\0'
            if len(new) > 0xffff:
                raise ValueError('cadena demasiado larga')
            out += b'\x01' + struct.pack('>H', len(new)) + new
            last = off + 3 + len(raw)
        out += self.data[last:]
        return bytes(out)


# Largo de cada instrucción de la JVM (sin contar tableswitch, lookupswitch y wide).
_LEN = [1] * 256
for _op in (0x10, 0x12, 0x15, 0x16, 0x17, 0x18, 0x19, 0x36, 0x37, 0x38, 0x39, 0x3a, 0xa9, 0xbc):
    _LEN[_op] = 2
for _op in (0x11, 0x13, 0x14, 0x84, *range(0x99, 0xa9), 0xb2, 0xb3, 0xb4, 0xb5, 0xb6,
            0xb7, 0xb8, 0xbb, 0xbd, 0xc0, 0xc1, 0xc6, 0xc7):
    _LEN[_op] = 3
for _op in (0xc5,):
    _LEN[_op] = 4
for _op in (0xb9, 0xc8, 0xc9):
    _LEN[_op] = 5


def ldc_refs(code):
    """Índices del pool que cargan ldc y ldc_w, en orden."""
    pc = 0
    out = []
    while pc < len(code):
        op = code[pc]
        if op == 0x12:
            out.append(code[pc + 1])
        elif op in (0x13, 0x14):
            out.append(struct.unpack_from('>H', code, pc + 1)[0])
        if op == 0xaa:
            q = (pc + 4) & ~3
            lo, hi = struct.unpack_from('>ii', code, q + 4)
            pc = q + 12 + 4 * (hi - lo + 1)
        elif op == 0xab:
            q = (pc + 4) & ~3
            n = struct.unpack_from('>i', code, q + 4)[0]
            pc = q + 8 + 8 * n
        elif op == 0xc4:
            pc += 6 if code[pc + 1] == 0x84 else 4
        else:
            pc += _LEN[op]
    return out
