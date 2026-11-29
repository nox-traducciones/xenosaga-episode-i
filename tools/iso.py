"""ISO de doble capa de Xenosaga I (PS2, DVD-9): leer y reconstruir.

Cada capa tiene su propio sistema ISO9660. La segunda empieza en un sector
múltiplo de 16 (PCSX2 la busca así) y su descriptor de volumen queda 16
sectores después; el descriptor de la primera capa declara como tamaño el
inicio de la segunda más 16. Los LBA de la segunda capa son relativos a su
inicio.

Al reconstruir, los archivos de cada capa quedan en el mismo orden; si uno
crece, los que siguen se corren y la segunda capa se mueve. Se actualizan los
registros de directorio y los tamaños de volumen. El puente UDF del disco no
se actualiza (PCSX2 y el juego leen ISO9660).

Uso: iso.py ISO [DESTINO]  (sin DESTINO, solo lista).
"""
import os
import struct
import sys

SECTOR = 2048


def sectors(n):
    return (n + SECTOR - 1) // SECTOR


class File:
    def __init__(self, name, layer, lba, size, rec_sector, rec_off):
        self.name, self.layer, self.lba, self.size = name, layer, lba, size
        self.rec = (rec_sector, rec_off)    # dónde está su registro de directorio (sector absoluto)

    def __repr__(self):
        return f'{self.name} capa {self.layer} lba {self.lba} {self.size}'


class Iso:
    def __init__(self, path):
        self.path = path
        self.f = open(path, 'rb')
        self.total = os.path.getsize(path) // SECTOR
        pvd = self.sector(16)
        vol0 = struct.unpack_from('<I', pvd, 80)[0]
        self.bases = [0]
        if self.sector(vol0)[1:6] == b'CD001':
            self.bases.append(vol0 - 16)
        self.files = []
        for layer, base in enumerate(self.bases):
            root = self.sector(base + 16)[156:190]
            self._walk(layer, base, struct.unpack_from('<I', root, 2)[0], struct.unpack_from('<I', root, 10)[0], '')

    def sector(self, n, count=1):
        self.f.seek(n * SECTOR)
        return self.f.read(count * SECTOR)

    def _walk(self, layer, base, lba, size, path):
        data = self.sector(base + lba, sectors(size))[:size]
        pos = 0
        while pos < len(data):
            n = data[pos]
            if n == 0:
                pos = (pos // SECTOR + 1) * SECTOR
                continue
            rec = data[pos:pos + n]
            elba, esize = struct.unpack_from('<I', rec, 2)[0], struct.unpack_from('<I', rec, 10)[0]
            flags, nl = rec[25], rec[32]
            name = rec[33:33 + nl]
            if name not in (b'\0', b'\1'):
                name = name.decode('ascii').split(';')[0]
                full = f'{path}/{name}' if path else name
                if flags & 2:
                    self._walk(layer, base, elba, esize, full)
                else:
                    self.files.append(File(full, layer, base + elba, esize,
                                           base + lba + pos // SECTOR, pos % SECTOR))
            pos += n

    def get(self, name):
        return next(f for f in self.files if f.name == name)

    def read(self, name, offset=0, size=None):
        f = self.get(name)
        size = f.size - offset if size is None else size
        self.f.seek(f.lba * SECTOR + offset)
        return self.f.read(size)

    def write(self, out, changes):
        """Escribe la ISO en out. changes: {nombre: Change}."""
        layers = []
        for layer, base in enumerate(self.bases):
            end = self.bases[layer + 1] if layer + 1 < len(self.bases) else self.total
            layers.append((base, end, sorted((f for f in self.files if f.layer == layer), key=lambda f: f.lba)))
        newpos = {}         # nombre -> (lba nuevo, tamaño nuevo)
        newbases = []
        shift = 0
        for layer, (base, end, files) in enumerate(layers):
            nbase = base + shift
            if layer and nbase % 16:
                pad = 16 - nbase % 16
                nbase += pad
                shift += pad
            newbases.append(nbase)
            for f in files:
                ch = changes.get(f.name)
                size = ch.size if ch else f.size
                newpos[f.name] = (f.lba + shift, size)
                shift += sectors(size) - sectors(f.size)
        newtotal = self.total + shift

        with open(out, 'wb') as o:
            for layer, (base, end, files) in enumerate(layers):
                nbase = newbases[layer]
                # lo que hay antes del primer archivo (descriptores, directorios) y entre archivos
                cur = base
                delta = nbase - base
                for f in files:
                    lba, size = newpos[f.name]
                    if f.lba > cur:
                        o.seek((cur + delta) * SECTOR)
                        self._copy(o, cur, f.lba - cur)
                    delta = lba - f.lba
                    o.seek(lba * SECTOR)
                    ch = changes.get(f.name)
                    if ch:
                        ch.write(self, f, o)
                    else:
                        self._copy(o, f.lba, sectors(f.size))
                    cur = f.lba + sectors(f.size)
                    delta += sectors(size) - sectors(f.size)
                if end > cur:
                    o.seek((cur + delta) * SECTOR)
                    self._copy(o, cur, end - cur)
            o.truncate(newtotal * SECTOR)
            # registros de directorio, ya en su lugar nuevo
            for f in self.files:
                lba, size = newpos[f.name]
                if (lba, size) == (f.lba, f.size):
                    continue
                rs, ro = f.rec
                nrs = rs - self.bases[f.layer] + newbases[f.layer]
                rel = lba - newbases[f.layer]
                o.seek(nrs * SECTOR + ro + 2)
                o.write(struct.pack('<I', rel) + struct.pack('>I', rel) + struct.pack('<I', size) + struct.pack('>I', size))
            # tamaños de volumen
            for layer, nbase in enumerate(newbases):
                nend = newbases[layer + 1] if layer + 1 < len(newbases) else newtotal
                vol = (nend + 16 if layer + 1 < len(newbases) else nend) - nbase
                o.seek((nbase + 16) * SECTOR + 80)
                o.write(struct.pack('<I', vol) + struct.pack('>I', vol))
        return newpos

    def _copy(self, o, lba, count):
        self.f.seek(lba * SECTOR)
        left = count * SECTOR
        while left:
            chunk = self.f.read(min(left, 1 << 24))
            if not chunk:
                break
            o.write(chunk)
            left -= len(chunk)


class Change:
    """Un archivo del disco con partes reemplazadas y, quizá, datos al final.

    patches: [(offset, bytes)] dentro del archivo original (sin cambiar su
    largo); tail: bytes que se agregan al final, desde el sector siguiente al
    último del archivo original.
    """

    def __init__(self, size):
        self.orig = size
        self.patches = []
        self.tail = b''

    @property
    def size(self):
        return sectors(self.orig) * SECTOR + len(self.tail) if self.tail else self.orig

    def write(self, iso, f, o):
        start = o.tell()
        iso._copy(o, f.lba, sectors(f.size))
        for off, data in self.patches:
            o.seek(start + off)
            o.write(data)
        if self.tail:
            o.seek(start + sectors(self.orig) * SECTOR)
            o.write(self.tail)
            o.write(b'\0' * (sectors(self.size) * SECTOR - self.size))


class Replace:
    """Un archivo del disco reemplazado entero (puede cambiar de largo)."""

    def __init__(self, data):
        self.data = data

    @property
    def size(self):
        return len(self.data)

    def write(self, iso, f, o):
        o.write(self.data)
        o.write(b'\0' * (sectors(len(self.data)) * SECTOR - len(self.data)))


def main():
    iso = Iso(sys.argv[1])
    dest = sys.argv[2] if len(sys.argv) > 2 else None
    for f in sorted(iso.files, key=lambda f: f.lba):
        print(f'{f.lba:8d} {f.size:11d} {f.name}')
        if dest:
            out = os.path.join(dest, f.name)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, 'wb') as o:
                iso._copy(o, f.lba, sectors(f.size))
                o.truncate(f.size)


if __name__ == '__main__':
    main()
