"""Letras españolas en la fuente de los títulos de los menús («Menu», «Combatant»).

PrintTagFont (SLUS 0x27CCF8) dibuja cada letra como un sprite de la hoja 5
(tabla de hojas en 0x36CD18: puntero a sus rectángulos x, y, ancho, alto y
paleta): A-Z son los sprites 0x500-0x519 (16 de alto) y a-z los 0x51A-0x533
(11 de alto, versalitas). Los sprites se alinean por abajo con la altura de la
«A». Con un byte que no conoce, repite el sprite anterior («TTTTANDDDD»).

La textura es la de endou/menu01.xtx y endou/cfwin.xtx (512x128 subida como
PSMCT32 con DBW 8 y leída como PSMT8 de 1024 de ancho). No tiene letras con
tilde: se dibujan en huecos que ningún sprite ni paleta usa (PLACE), copiando
la letra base y agregando arriba la tilde, la diéresis o la virgulilla con los
colores de la fuente (contorno 0x63, trazo 0xFA): 3 renglones más de alto.

En el ejecutable: la hoja 5 pasa a una tabla nueva con 14 sprites más
(0x534-0x541), y en las dos pasadas de PrintTagFont (medir y dibujar) el salto
de los bytes desconocidos va a una rutina nueva que busca el código de 2 bytes
(los de hooks.py) en una tabla y usa su sprite. Todo eso va en la zona nueva
del ejecutable (exe.RELOC).
"""
import struct

import gs
import hooks

TEXTURES = ('endou/menu01.xtx', 'endou/cfwin.xtx')
DATA = 0x30 + 0x20          # imagen de 512x128 (después de la entrada y del paquete GIF)
WIDTH, HEIGHT, BW = 512, 128, 8
T8_BW = 16

SHEETS = 0x36CD18           # tabla de hojas: (puntero, paleta) por hoja
SHEET = 5
SPRITES = 52
FIRST_NEW = 0x500 + SPRITES

# letra base (rectángulo en la textura) y lugar libre de la letra nueva
BASE = {
    'A': (253, 0, 10, 16), 'E': (293, 0, 9, 16), 'I': (331, 0, 6, 16), 'O': (389, 0, 10, 16),
    'U': (448, 0, 10, 16), 'N': (377, 0, 12, 16),
    'a': (253, 16, 8, 11), 'e': (285, 16, 7, 11), 'i': (315, 16, 5, 11), 'o': (360, 16, 8, 11),
    'u': (407, 16, 8, 11), 'n': (351, 16, 9, 11),
}
NEW = [  # (letra, base, signo, x, y) en la textura
    ('Á', 'A', 'acute', 241, 41), ('É', 'E', 'acute', 241, 61), ('Í', 'I', 'acute', 205, 153),
    ('Ó', 'O', 'acute', 212, 153), ('Ú', 'U', 'acute', 223, 153), ('Ü', 'U', 'diaeresis', 234, 153),
    ('Ñ', 'N', 'tilde', 205, 173),
    ('á', 'a', 'acute', 497, 17), ('é', 'e', 'acute', 241, 113), ('í', 'i', 'acute', 249, 113),
    ('ó', 'o', 'acute', 469, 123), ('ú', 'u', 'acute', 478, 123), ('ü', 'u', 'diaeresis', 487, 123),
    ('ñ', 'n', 'tilde', 496, 123),
]
OUTLINE, STROKE = 0x63, 0xFA
ACCENT_ROWS = 3


def _mark(kind, w):
    """Trazo del signo (renglón, columna) en los 3 renglones de arriba."""
    c = w // 2
    if kind == 'acute':
        return {(1, c + 1), (2, c)}
    if kind == 'diaeresis':
        return {(1, c - 2), (1, c + 1)}
    return {(2, c - 2), (1, c - 1), (2, c), (1, c + 1)}       # virgulilla


def glyph(base_px, w, h, kind):
    """La letra nueva (lista de renglones) a partir de la base."""
    rows = [[0] * w for _ in range(ACCENT_ROWS)] + [list(r) for r in base_px]
    stroke = _mark(kind, w)
    for r, c in stroke:
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                rr, cc = r + dr, c + dc
                if 0 <= rr <= ACCENT_ROWS and 0 <= cc < w and (rr, cc) not in stroke and not rows[rr][cc]:
                    rows[rr][cc] = OUTLINE
    for r, c in stroke:
        if 0 <= c < w:
            rows[r][c] = STROKE
    return rows


def _offsets():
    """Posición en el archivo (desde DATA) de cada byte de la memoria de la imagen."""
    inv = {}
    for y in range(HEIGHT):
        for x in range(WIDTH):
            inv[gs.addr32(x, y, BW) * 4] = (y * WIDTH + x) * 4
    return inv


def patch_texture(data):
    """El .xtx con las letras nuevas dibujadas."""
    out = bytearray(data)
    inv = _offsets()

    def at(x, y):
        a = gs.addr8(x, y, T8_BW)
        return DATA + inv[a & ~3] + (a & 3)

    for ch, base, kind, x0, y0 in NEW:
        bx, by, w, h = BASE[base]
        base_px = [[data[at(bx + x, by + y)] for x in range(w)] for y in range(h)]
        for y, row in enumerate(glyph(base_px, w, h, kind)):
            for x, v in enumerate(row):
                o = at(x0 + x, y0 + y)
                assert out[o] == 0, (ch, x, y)
                out[o] = v
    return bytes(out)


# --- ejecutable -------------------------------------------------------------

R = {'zero': 0, 'v0': 2, 'v1': 3, 'a0': 4, 't0': 8, 't1': 9, 't2': 10, 't3': 11, 't4': 12, 's0': 16, 'sp': 29}


def _i(op, rs, rt, imm):
    return (op << 26) | (R[rs] << 21) | (R[rt] << 16) | (imm & 0xFFFF)


def _j(target):
    return (2 << 26) | ((target >> 2) & 0x3FFFFFF)


def helper(addr, table, ret3, other):
    """Rutina para un byte que PrintTagFont no conoce (en v1; s0 apunta a él; a0 = sp).

    3: sigue como el original (ret3). Menor que 0x80: el original (other, repite
    el sprite anterior). Si no, busca los 2 bytes en table [(código, sprite)],
    terminada en 0; si está, guarda el sprite en 16(sp); avanza un byte de más
    y sigue en other (mide o dibuja el sprite de 16(sp))."""
    code = []

    def b(op, rs, rt, label):          # salto relativo a una etiqueta
        code.append((op, rs, rt, label))

    code.append(_i(0x09, 'zero', 't0', 3))          # 0  addiu t0,zero,3
    b(0x05, 'v1', 't0', 'not3')                     # 1  bne v1,t0,not3
    code.append(0)                                  # 2
    code.append(_j(ret3))                           # 3  j ret3
    code.append(0)                                  # 4
    labels = {'not3': 5}
    code.append(_i(0x0B, 'v1', 't0', 0x80))         # 5  sltiu t0,v1,0x80
    b(0x04, 't0', 'zero', 'two')                    # 6  beq t0,zero,two
    code.append(0)                                  # 7
    code.append(_j(other))                          # 8  j other
    code.append(0)                                  # 9
    labels['two'] = 10
    code.append(_i(0x24, 's0', 't1', 1))            # 10 lbu t1,1(s0)
    code.append((R['v1'] << 16) | (R['t2'] << 11) | (8 << 6))                  # 11 sll t2,v1,8
    code.append((R['t2'] << 21) | (R['t1'] << 16) | (R['t2'] << 11) | 0x25)    # 12 or t2,t2,t1
    code.append(_i(0x0F, 'zero', 't3', table >> 16))                           # 13 lui t3,hi
    code.append(_i(0x0D, 't3', 't3', table & 0xFFFF))                          # 14 ori t3,t3,lo
    labels['loop'] = 15
    code.append(_i(0x25, 't3', 't4', 0))            # 15 lhu t4,0(t3)
    b(0x04, 't4', 'zero', 'done')                   # 16 beq t4,zero,done
    code.append(0)                                  # 17
    b(0x04, 't4', 't2', 'found')                    # 18 beq t4,t2,found
    code.append(0)                                  # 19
    b(0x04, 'zero', 'zero', 'loop')                 # 20 b loop
    code.append(_i(0x09, 't3', 't3', 4))            # 21 addiu t3,t3,4
    labels['found'] = 22
    code.append(_i(0x25, 't3', 't4', 2))            # 22 lhu t4,2(t3)
    code.append(_i(0x29, 'sp', 't4', 16))           # 23 sh t4,16(sp)
    labels['done'] = 24
    code.append(_i(0x09, 's0', 's0', 1))            # 24 addiu s0,s0,1
    code.append(_j(other))                          # 25 j other
    code.append(0)                                  # 26
    words = []
    for n, c in enumerate(code):
        if isinstance(c, tuple):
            op, rs, rt, label = c
            c = _i(op, rs, rt, labels[label] - (n + 1))
        words.append(c)
    return struct.pack(f'<{len(words)}I', *words)


# los dos lugares de PrintTagFont: (bne v1,v0 al byte desconocido, sigue si es 3, byte desconocido)
HOOKS = [(0x27CE38, 0x27CE40, 0x27CE54),     # pasada que mide
         (0x27CFE8, 0x27CFF0, 0x27D004)]     # pasada que dibuja
ORIGINAL = {0x27CE38: 0x14620006, 0x27CFE8: 0x14620006}


def build(base, slus, elf):
    """(bytes para la zona nueva desde base, [(dirección, palabra)] que cambian en el ejecutable)."""
    ptr = struct.unpack_from('<I', slus, elf.off(SHEETS + SHEET * 8))[0]
    sprites = bytearray(slus[elf.off(ptr):elf.off(ptr) + SPRITES * 8])
    for ch, base_ch, kind, x, y in NEW:
        _, _, w, h = BASE[base_ch]
        sprites += struct.pack('<4H', x, y, w, h + ACCENT_ROWS)
    table = b''.join(struct.pack('<HH', int.from_bytes(hooks.SPANISH[ch], 'big'), FIRST_NEW + i)
                     for i, (ch, *_) in enumerate(NEW)) + bytes(4)
    blob = bytearray(sprites)
    table_addr = base + len(blob)
    blob += table
    patches = [(SHEETS + SHEET * 8, base)]
    for at, ret3, other in HOOKS:
        assert struct.unpack_from('<I', slus, elf.off(at))[0] == ORIGINAL[at]
        h = base + len(blob)
        blob += helper(h, table_addr, ret3, other)
        patches.append((at, _j(h)))
    return bytes(blob), patches
