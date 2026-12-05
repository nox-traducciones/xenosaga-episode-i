"""Ganchos del kit para Xenosaga I (ver loc.json).

encode: el texto del juego va en EUC-JP. El inglés usa ASCII (el juego lo
pasa a EUC con la tabla ascii2euc) y algunos signos japoneses (○, 【】).
Las letras españolas ya están en la fuente proporcional del juego (font0.tex
y font1.tex, imagen 2, plano alto): 256 signos en 8 filas de 32, con su ancho
en la tabla del final del archivo. xglFontCheckProp (0x21ab78) manda los
códigos EUC con primer byte >= 0xD0 a esa fuente:
    idx = (primero * 94 + segundo - 19745) & 0xffff
    fila = (~(idx >> 5)) & 7, con 0 y 1 intercambiados;  columna = idx & 31
Así que cada signo de la fuente proporcional tiene un código EUC propio (T-5).

check: los límites de espacio que midió la prueba técnica (T-3, TECH.md):
- subtítulos de las escenas (vda/ y mpeg2/): hasta 3 renglones de 40 caracteres
  (o el renglón más largo del original, si pasa de 40);
- párrafos de la U.M.N.: ningún renglón más ancho que el más ancho del correo
  (max_width; el límite de la ventana no se midió, así que es solo un aviso);
- opciones de un menú de los guiones: una por renglón, tantas como el original.

Las posiciones son las de font1.tex, la fuente que usan el diálogo y los menús
(prueba en PCSX2). font0.tex trae los mismos signos, pero con las agudas y las
graves de e, i, o, u intercambiadas: si aparece en algún lado, hay que
reordenar sus glifos.

accepted: avisos que el usuario revisó y aceptó (DECISIONS.md), para que no vuelvan.
"""

import re

ENC = 'euc-jp'

# signo -> (fila, columna) en la fuente proporcional
PROP = {}
for row, chars in ((6, {'à': 1, 'â': 2, 'ä': 3, 'á': 4, 'ã': 6, 'ç': 7, 'é': 8, 'ê': 9, 'ë': 10, 'è': 11,
                        'í': 14, 'î': 15, 'ï': 16, 'ì': 17, 'ñ': 18, 'ó': 20, 'ô': 21, 'ö': 22, 'ò': 23,
                        'õ': 24, 'ú': 26, 'û': 27, 'ü': 28, 'ù': 29}),
                   (7, {'À': 1, 'Â': 2, 'Ä': 3, 'Á': 4, 'Ã': 6, 'Ç': 7, 'É': 8, 'Ê': 9, 'Ë': 10, 'È': 11,
                        'Í': 12, 'Î': 13, 'Ï': 14, 'Ì': 15, 'Ñ': 17, 'Ó': 19, 'Ô': 20, 'Ö': 21, 'Ò': 22,
                        'Õ': 23, 'Ú': 25, 'Û': 26, 'Ü': 27, 'Ù': 28}),
                   (5, {'€': 6, '™': 7, '©': 8, '®': 9, 'ª': 11, 'º': 12, '¡': 19, '¿': 21}),
                   (4, {'«': 6, '»': 7}),
                   (3, {'—': 6})):
    for ch, col in chars.items():
        PROP[ch] = (row, col)


def _prop_row(idx):
    r = (~(idx >> 5)) & 7
    return r ^ 1 if r < 2 else r


def _euc_for(row, col):
    for first in range(0xD0, 0xFF):
        for second in range(0xA1, 0xFF):
            idx = (first * 94 + second - 19745) & 0xFFFF
            if idx & 31 == col and _prop_row(idx) == row:
                return bytes((first, second))
    raise ValueError((row, col))


SPANISH = {ch: _euc_for(*rc) for ch, rc in PROP.items()}


# códigos de la fuente en los ejecutables (exe.py): {XX} o {XX:PARÁMETROS}
EXE_CODE = re.compile(r'\{([0-9A-F]{2})(?::([0-9A-F]+))?\}')


def encode_coded(es, encode_text):
    """El inverso de exe.decode_coded; encode_text se aplica solo al texto."""
    parts = EXE_CODE.split(es)      # texto, código, parámetros, texto...
    out = bytearray(encode_text(parts[0]))
    for i in range(1, len(parts), 3):
        out.append(int(parts[i], 16))
        out += bytes.fromhex(parts[i + 1] or '')
        out += encode_text(parts[i + 2])
    return bytes(out)


def encode(key, es):
    if key and key.startswith('exe/') and EXE_CODE.search(es):
        return encode_coded(es, lambda t: encode(None, t))      # cada código ocupa sus bytes (T-4)
    out = bytearray()
    for ch in es:
        if ch in SPANISH:
            out += SPANISH[ch]
        else:
            out += ch.encode(ENC)
    return bytes(out)


def missing_chars(key, es):
    bad = []
    for ch in es:
        if ch in SPANISH:
            continue
        try:
            ch.encode(ENC)
        except UnicodeEncodeError:
            bad.append(ch)
    return sorted(set(bad))


# T-3: lo medido en PCSX2 (TECH.md, prueba-4 y prueba-5)
SUBTITLES = ('vda/scene/', 'mpeg2/scene/')
SUBTITLE_WIDTH = 40
SUBTITLE_ROWS = 3
SCRIPT_CODE = re.compile(r'/\[[^\]]*\]')
UML_CODE = re.compile(r'\{[0-9A-F]{2}(?::[0-9A-F]+)?\}')


def uml_width(line):
    """Columnas de un renglón de la U.M.N., como uml.width: un signo de 2 bytes
    ocupa 2, salvo las letras españolas, que la fuente proporcional dibuja como
    las ASCII (por confirmar en el juego)."""
    line = UML_CODE.sub('', line)
    return sum(1 if ord(c) < 0x80 or c in SPANISH else 2 for c in line)


def check(key, item, es):
    out = []
    en = item['src']
    if key.startswith(SUBTITLES):
        rows = SCRIPT_CODE.sub('', es).split('\n')
        if len(rows) > SUBTITLE_ROWS:
            out.append(('renglones', 'T-3', f'{len(rows)} renglones; el subtítulo admite {SUBTITLE_ROWS}'))
        # unos pocos renglones del original pasan de 40 y se ven: ese es su límite
        limit = max(SUBTITLE_WIDTH, *(len(r) for r in SCRIPT_CODE.sub('', en).split('\n')))
        long = [len(r) for r in rows if len(r) > limit]
        if long:
            out.append(('ancho', 'T-3', f'renglón de {max(long)} caracteres; el subtítulo admite {limit}'))
    elif item.get('max_width'):
        w = max(uml_width(r) for r in es.split('\n'))
        if w > item['max_width']:
            out.append(('ancho', 'T-3', f'renglón de {w} columnas; el correo llega a {item["max_width"]}'))
    if (item.get('note') or '').startswith('opciones de un menú') and es.count('\n') != en.count('\n'):
        out.append(('opciones', 'T-3', f'{es.count(chr(10)) + 1} opciones; el original tiene {en.count(chr(10)) + 1}'))
    return out


# (chequeo, clave): avisos revisados por el usuario que no son errores
ACCEPTED = [
    # la pregunta empieza en el subtítulo anterior (SCE03031B:1966), que lleva el «¿» (E-52) [DECISIONS 2026-12-01]
    ("falta_apertura", "mpeg2/scene/SCE03031B#SCE03031B:1519"),
    # usos corrientes, no regionales: «por más gente que venga», «más vale», «estoy harto de» [DECISIONS 2026-12-04]
    ("regional", "small/scene/ST1742#ST1742:0677"),
    ("regional", "small/scene/ST1805#ST1805:0741"),
    ("regional", "small/scene/ST1860#ST1860:0551"),
    ("regional", "small/scene/ST1862#ST1862:0655"),
    ("regional", "small/scene/ST2110#ST2110:3213"),
]


def accepted():
    return ACCEPTED
