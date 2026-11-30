"""Saca de un paquete .ard de Xenoblade (o de cualquier archivo grande) las tablas BDAT.

Busca bloques xbc1 (cabecera de 0x30 con el nombre del archivo y los datos comprimidos con zlib
o zstd) y BDAT sueltos (cabecera de archivo: BDAT, cantidad de tablas, tamaño, offsets de tablas).

Uso: python3 -I ardscan.py ARCHIVO.ard CARPETA_SALIDA
"""
import mmap
import os
import struct
import sys
import zlib


def bdat_file_size(buf, pos):
    """Tamaño de un BDAT de archivo (legacy: XC1/X/2/DE) que empieza en pos, o None si no lo es."""
    if buf[pos:pos + 4] != b'BDAT':
        return None
    n, size = struct.unpack_from('<II', buf, pos + 4)
    if not (0 < n < 4096) or size < 12 + 4 * n or pos + size > len(buf):
        return None
    first = struct.unpack_from('<I', buf, pos + 12)[0]
    if first != 12 + 4 * n and first != ((12 + 4 * n + 15) & ~15):
        return None
    return size


def main(path, out):
    os.makedirs(out, exist_ok=True)
    f = open(path, 'rb')
    buf = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
    found = 0
    # 1) bloques xbc1
    pos = buf.find(b'xbc1')
    while pos != -1:
        comp, dsize, csize = struct.unpack_from('<III', buf, pos + 4)
        name = buf[pos + 0x14:pos + 0x30].split(b'\0')[0].decode('latin-1', 'replace')
        data = buf[pos + 0x30:pos + 0x30 + csize]
        raw = None
        try:
            if comp == 1:
                raw = zlib.decompress(data)
            elif comp == 3:  # zstd (XC3): con el programa zstd
                import subprocess
                raw = subprocess.run(['zstd', '-d', '-c', '-q'], input=bytes(data), capture_output=True).stdout
        except Exception:
            raw = None
        if raw and (raw[:4] == b'BDAT' or name.lower().endswith('.bdat')):
            base = os.path.basename(name) or 'noname'
            with open(os.path.join(out, f'{pos:012x}_{base}'), 'wb') as g:
                g.write(raw)
            found += 1
        pos = buf.find(b'xbc1', pos + 4)
    # 2) BDAT sueltos (XC3: firma de archivo)
    pos = buf.find(b'BDAT') if '--raw' in sys.argv else -1
    while pos != -1:
        size = bdat_file_size(buf, pos)
        if size:
            with open(os.path.join(out, f'{pos:012x}_raw.bdat'), 'wb') as g:
                g.write(buf[pos:pos + size])
            found += 1
            pos = buf.find(b'BDAT', pos + size)
        else:
            pos = buf.find(b'BDAT', pos + 4)
    print(found, 'BDAT')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
