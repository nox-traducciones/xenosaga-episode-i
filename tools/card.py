"""Cartas del juego de cartas (enemy/carddata/card.dat).

Cabecera de 0x20: cantidad de cartas (u32) y «CardData1.10». Desde 0x20, un
registro de 0x24 bytes por carta, con dos u32 en +0x8 y +0xC: la posición en
el archivo de su nombre y de su efecto (cadenas EUC-JP terminadas en NUL, en
un bloque al final del archivo). Al importar se rehace ese bloque y se
corrigen las posiciones. CardDataLoad (OV10) carga el archivo en 0x1000000 y
lo que sigue va en 0x100C000: el archivo puede crecer hasta 0xC000 bytes.

El texto de las cartas no usa la coma, el apóstrofo ni el salto de línea:
escribe «@» por la coma, «#» por el apóstrofo y «$» donde fuerza un renglón (por confirmar en el juego)
(«battlefield@ you», «enemy#s deck», «junk pile$from»; el original no tiene
ninguna coma ni apóstrofo). Se exportan como «,», «'» y «\\n», y al importar
se vuelven a cambiar. «\\» y lo que sigue son signos especiales («D\\%mmerung»):
quedan igual (T-1).
"""
import struct

PATH = 'enemy/carddata/card.dat'
REC = 0x24
LIMIT = 0xC000


def handles(path):
    return path == PATH


def _cards(data):
    n = struct.unpack_from('<I', data, 0)[0]
    for i in range(n):
        r = 0x20 + i * REC
        yield i, r, struct.unpack_from('<II', data, r + 8)


# signo del texto de las cartas -> signo en el formato común
CARD_CHARS = {'@': ',', '#': "'", '$': '\n'}


def _to_common(s):
    return ''.join(CARD_CHARS.get(c, c) for c in s)


def _to_card(s):
    back = {v: k for k, v in CARD_CHARS.items()}
    return ''.join(back.get(c, c) for c in s)


def _str(data, off):
    return data[off:data.index(b'\0', off)]


def export_file(path, data):
    base = path.rsplit('.', 1)[0]
    out = []
    for i, r, (a, b) in _cards(data):
        out.append({'key': f'{base}#{i:03d}.nombre', 'en': _to_common(_str(data, a).decode('euc-jp')),
                    'note': 'nombre de una carta'})
        out.append({'key': f'{base}#{i:03d}.efecto', 'en': _to_common(_str(data, b).decode('euc-jp')),
                    'note': 'efecto de una carta'})
    return out


def import_file(path, data, tr, enc):
    base = path.rsplit('.', 1)[0]
    cards = list(_cards(data))
    start = min(min(a, b) for _, _, (a, b) in cards)
    out = bytearray(data[:start])
    pool = {}
    changed = False
    for i, r, offs in cards:
        new = []
        for field, off in zip(('nombre', 'efecto'), offs):
            t = _str(data, off)
            es = tr.get(f'{base}#{i:03d}.{field}')
            if es is not None and _to_card(es) != t.decode('euc-jp'):
                t = enc(_to_card(es))
                changed = True
            if t not in pool:
                pool[t] = len(out)
                out += t + b'\0'
            new.append(pool[t])
        struct.pack_into('<II', out, r + 8, *new)
    if not changed:
        return data
    if len(out) > LIMIT:
        raise ValueError(f'{path}: {len(out)} bytes, el juego le da {LIMIT}')
    return bytes(out)
