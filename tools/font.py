"""Orden de las vocales con tilde de font0.tex (fuente de los subtítulos de las escenas).

font0.tex y font1.tex traen los mismos signos en la fuente proporcional, pero
font0 tiene la aguda y la grave de e, i, o, u en el orden contrario. hooks.py
codifica según font1 (diálogo y menús), así que al importar se intercambian en
font0 esas celdas y sus anchos. Así las dos fuentes quedan en el mismo orden.

Formato (TECH.md, «Fuente»): la segunda imagen (0x3C000 bytes desde 0x3C040)
se sube a la GS como PSMCT32 (DBW 5) y se lee como PSMT4 de 640×768; la fuente
proporcional son los bits 2-3 de cada píxel, en celdas de 20×24 desde y = 528
(fila de imagen = 7 - fila de hooks, con 6 y 7 intercambiadas). La tabla de
anchos (256 pares izquierda, derecha) está en 0x78040, con índice
fila de hooks × 32 + columna.
"""
import gs

PATH = 'font0.tex'
IMAGE = 0x40 + 0x3C000
TABLE = 0x78040
# (fila de hooks, columna, columna): celdas que se intercambian
SWAPS = [(6, 8, 11), (6, 14, 17), (6, 20, 23), (6, 26, 29),        # é è, í ì, ó ò, ú ù
         (7, 8, 11), (7, 12, 15), (7, 19, 22), (7, 25, 28)]        # É È, Í Ì, Ó Ò, Ú Ù


def _image_row(row):
    r = 7 - row
    return r ^ 1 if r >= 6 else r


def _nibble_map():
    """(x, y) de la imagen PSMT4 -> (byte de la imagen en el archivo, nibble alto o bajo)."""
    w = 5 * 64
    to_file = {}
    for i in range(0x3C000 // 4):
        a = gs.addr32(i % w, i // w, 5) * 4
        for k in range(4):
            to_file[a + k] = i * 4 + k
    return lambda x, y: (to_file[gs.addr4(x, y, 10) >> 1], gs.addr4(x, y, 10) & 1)


def patch(data):
    out = bytearray(data)
    where = _nibble_map()

    def get(x, y):
        o, hi = where(x, y)
        v = out[IMAGE + o]
        return ((v >> 4) if hi else v) & 0xF

    def put(x, y, nib):
        o, hi = where(x, y)
        v = out[IMAGE + o]
        out[IMAGE + o] = (v & 0x0F) | (nib << 4) if hi else (v & 0xF0) | nib

    for row, a, b in SWAPS:
        y0 = 528 + _image_row(row) * 24
        for y in range(y0, y0 + 24):
            for dx in range(20):
                pa, pb = get(a * 20 + dx, y), get(b * 20 + dx, y)
                # solo los bits 2-3 (la fuente proporcional); los bits 0-1 son de otra fuente
                put(a * 20 + dx, y, (pa & 3) | (pb & 12))
                put(b * 20 + dx, y, (pb & 3) | (pa & 12))
        ia, ib = TABLE + 2 * (row * 32 + a), TABLE + 2 * (row * 32 + b)
        out[ia:ia + 2], out[ib:ib + 2] = data[ib:ib + 2], data[ia:ia + 2]
    return bytes(out)
