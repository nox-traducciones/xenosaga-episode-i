"""Paquetes de combate (small/scene/cfNNNN.a): copias de think/thinkNNN.bin.

El juego carga el paquete del combate entero y lee de ahí los mensajes, no de
think/. Cabecera: u32 con el largo de la tabla y, desde el segundo u32, el
inicio de cada miembro a partir del segundo (los ceros del final no cuentan),
relativo a la base: el siguiente múltiplo de 0x40 después de la tabla. El
último miembro llega hasta el final del archivo; todos miden múltiplos de 0x40.

Un miembro que es un think/*.bin (con ceros de relleno) se reemplaza por ese
archivo ya traducido; si crece, se corren los miembros que siguen.
"""
import re
import struct

PATTERN = re.compile(r'small/scene/[^/]+\.a$')
ALIGN = 0x40


def handles(path):
    return bool(PATTERN.search(path))


def _members(data):
    """(base, [inicios relativos..., fin])."""
    first = struct.unpack_from('<I', data, 0)[0]
    base = (first // ALIGN + 1) * ALIGN
    starts = [0] + list(struct.unpack_from(f'<{first // 4}I', data, 0))[1:]
    while len(starts) > 1 and starts[-1] == 0:
        starts.pop()
    starts.append(len(data) - base)
    assert starts == sorted(starts), 'tabla de paquete desordenada'
    return base, starts


def import_file(data, replaced):
    """replaced: [(think original, think traducido)]."""
    base, starts = _members(data)
    parts, changed = [], False
    for a, b in zip(starts, starts[1:]):
        m = data[base + a:base + b]
        for old, new in replaced:
            if m.startswith(old) and not any(m[len(old):]):
                size = max(len(m), -(-len(new) // ALIGN) * ALIGN)
                m = new + bytes(size - len(new))
                changed = True
                break
        parts.append(m)
    if not changed:
        return data
    out = bytearray(data[:base])
    at = 0
    for k, m in enumerate(parts):
        if k:
            struct.pack_into('<I', out, 4 * k, at)
        at += len(m)
    return bytes(out) + b''.join(parts)
