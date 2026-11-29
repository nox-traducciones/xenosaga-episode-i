"""Textos de las salas de los segmentos (endou/mapex.bin).

Tres bloques de cadenas EUC-JP pegadas, cada una terminada en un solo NUL:
descripciones de los objetos (desde 0x0), sus nombres (desde 0x3C0) y los
lugares, «zona\\nlugar» (desde 0x540). MenuMapExTextLoad lo carga en un búfer
de 8 KB, y MenuSegmentInfoTextGet, MenuSegmentItemNameGet y
MenuSegmentMapNameGet buscan la cadena n recorriendo el bloque desde su
inicio (la posición del bloque está en el código: addiu a1,v0,0x3C0 en
0x28E8FC y addiu a1,v0,0x540 en 0x28E8AC). Así que las cadenas pueden
cambiar de largo: si un bloque ya no cabe, el siguiente se corre y se
corrigen esas dos instrucciones. Ninguna cadena puede quedar vacía (correría
la cuenta).
"""
import struct

PATH = 'endou/mapex.bin'
BLOCKS = (0x0, 0x3C0, 0x540)
NAMES = ('desc', 'nombre', 'lugar')
NOTES = ('descripción de un objeto de las salas de los segmentos',
         'nombre de un objeto de las salas de los segmentos',
         'lugar de una sala de los segmentos: zona, salto de línea, lugar')
BUFFER = 8192
# instrucción (dirección en SLUS_204.69) -> bloque cuyo inicio lleva
PATCH = {0x28E8FC: 1, 0x28E8AC: 2}


def handles(path):
    return path == PATH


def _blocks(data):
    ends = BLOCKS[1:] + (len(data),)
    out = []
    for start, end in zip(BLOCKS, ends):
        chunk = data[start:end].rstrip(b'\0')
        out.append(chunk.split(b'\0'))
    return out


def export_file(path, data):
    base = path.rsplit('.', 1)[0]
    lines = []
    for b, strings in enumerate(_blocks(data)):
        for i, t in enumerate(strings):
            lines.append({'key': f'{base}#{NAMES[b]}.{i:02d}', 'en': t.decode('euc-jp'), 'note': NOTES[b]})
    return lines


def build(path, data, tr, enc):
    """(archivo nuevo, inicios de los bloques)."""
    base = path.rsplit('.', 1)[0]
    blocks = _blocks(data)
    changed = False
    new = []
    for b, strings in enumerate(blocks):
        out = []
        for i, t in enumerate(strings):
            es = tr.get(f'{base}#{NAMES[b]}.{i:02d}')
            if es is not None and es != t.decode('euc-jp'):
                t = enc(es)
                changed = True
                if not t:
                    raise ValueError(f'{base}#{NAMES[b]}.{i:02d}: no puede quedar vacía')
            out.append(t)
        new.append(b'\0'.join(out) + b'\0')
    if not changed:
        return data, BLOCKS
    starts = []
    pos = 0
    for b, chunk in enumerate(new):
        start = max(BLOCKS[b], (pos + 15) & ~15)
        starts.append(start)
        pos = start + len(chunk)
    if pos > BUFFER:
        raise ValueError(f'{path}: {pos} bytes, el búfer del juego tiene {BUFFER}')
    out = bytearray(max(pos, len(data)))
    for start, chunk in zip(starts, new):
        out[start:start + len(chunk)] = chunk
    return bytes(out), tuple(starts)


def import_file(path, data, tr, enc):
    return build(path, data, tr, enc)[0]


def patch_slus(slus, elf, starts):
    """Corrige en el ejecutable el inicio de los bloques que se corrieron."""
    out = bytearray(slus)
    for addr, b in PATCH.items():
        if starts[b] == BLOCKS[b]:
            continue
        off = elf.off(addr)
        w = struct.unpack_from('<I', out, off)[0]
        assert w & 0xFFFF == BLOCKS[b], hex(w)
        struct.pack_into('<I', out, off, (w & 0xFFFF0000) | starts[b])
    return bytes(out)
