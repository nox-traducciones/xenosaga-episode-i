"""Índices de los archivos grandes de Xenosaga I (XENOSAGA.00, .10, .20).

Cada índice describe los archivos guardados en los contenedores de su grupo
(XENOSAGA.N1, N2, ...) como si fueran uno solo, en sectores de 2048 bytes.

Formato de una entrada:
  - Carpeta: byte 0x80|L, byte de nivel, nombre de L-2 bytes.
  - Archivo: byte L (bit 0x40: comprimido), nombre de (L & 0x3f) - 1 bytes,
    sector (3 bytes LE), tamaño (4 bytes LE) y, si está comprimido, el
    tamaño sin comprimir (3 bytes LE).
El índice termina con relleno («MONOLITHSOFT Xenosaga Episode.1»).
"""
import struct

SECTOR = 2048


def parse(data):
    """Devuelve (cabecera, [(ruta, sector, tamaño, posición de la entrada)])."""
    head = data[0]
    pos = 1
    stack = []
    out = []
    while pos < len(data):
        b = data[pos]
        if b == 0 or data[pos:pos + 12] == b'MONOLITHSOFT':
            break
        if b & 0x80:
            n = (b & 0x7f) - 2
            level = data[pos + 1]
            name = data[pos + 2:pos + 2 + n].decode('ascii')
            del stack[level:]
            stack.append(name)
            pos += 2 + n
        else:
            packed = bool(b & 0x40)
            n = (b & 0x3f) - 1
            name = data[pos + 1:pos + 1 + n].decode('ascii')
            q = pos + 1 + n
            sector = data[q] | data[q + 1] << 8 | data[q + 2] << 16
            size = struct.unpack('<I', data[q + 3:q + 7])[0]
            full = 0
            if packed:
                full = data[q + 7] | data[q + 8] << 8 | data[q + 9] << 16
            out.append(('/'.join(stack + [name]), sector, size, full, pos))
            pos = q + 10 if packed else q + 7
    return head, out


if __name__ == '__main__':
    import sys
    head, entries = parse(open(sys.argv[1], 'rb').read())
    print('cabecera', head, 'archivos', len(entries))
    for e in entries:
        print(f'{e[1]:8d} {e[2]:10d} {e[3]:8d} {e[0]}')


class Group:
    """Los contenedores XENOSAGA.N0, N1, ... de la ISO, leídos como uno solo."""

    def __init__(self, iso, n):
        self.iso = iso
        self.n = n
        self.parts = []
        i = 0
        while any(f.name == (p := f'XENOSAGA.{n}{i}') for f in iso.files):
            self.parts.append((p, iso.get(p).size))
            i += 1
        self.index = iso.read(self.parts[0][0])
        self.head, self.entries = parse(self.index)
        self.by_path = {e[0]: e for e in self.entries}

    def read(self, sector, size):
        off = sector * SECTOR
        out = bytearray()
        for p, n in self.parts:
            if off < n and size:
                chunk = self.iso.read(p, off, min(size, n - off))
                out += chunk
                size -= len(chunk)
                off = 0
            else:
                off -= n
        return bytes(out)

    def file(self, path):
        e = self.by_path[path]
        return self.read(e[1], e[2])

    def changes(self, files):
        """Cambios en la ISO para reemplazar archivos del grupo.

        files: {ruta: bytes}. Un archivo que cabe en sus sectores queda en su
        lugar; uno que crece va al final del último contenedor. El índice se
        corrige en su lugar (no cambia de largo).
        """
        from iso import Change
        changes = {}

        def change(name):
            if name not in changes:
                changes[name] = Change(self.iso.get(name).size)
            return changes[name]

        index = bytearray(self.index)
        last, last_size = self.parts[-1]
        tail = bytearray()
        base_last = sum(n for _, n in self.parts[:-1]) // SECTOR     # sector del grupo donde empieza el último
        end_last = base_last + (last_size + SECTOR - 1) // SECTOR
        for path, data in files.items():
            _, sector, size, full, pos = self.by_path[path]
            assert full == 0, f'{path}: comprimido'
            if (len(data) + SECTOR - 1) // SECTOR <= (size + SECTOR - 1) // SECTOR:
                self._patch(change, sector * SECTOR, data)
            else:
                sector = end_last + len(tail) // SECTOR
                tail += data + bytes(-len(data) % SECTOR)
            q = pos + 1 + (index[pos] & 0x3f) - 1
            index[q:q + 3] = sector.to_bytes(3, 'little')
            index[q + 3:q + 7] = struct.pack('<I', len(data))
        if tail:
            change(last).tail = bytes(tail)
        if index != self.index:
            change(self.parts[0][0]).patches.append((0, bytes(index)))
        return changes

    def _patch(self, change, off, data):
        for p, n in self.parts:
            if off < n:
                k = min(len(data), n - off)
                change(p).patches.append((off, data[:k]))
                data = data[k:]
                off = 0
                if not data:
                    return
            else:
                off -= n
