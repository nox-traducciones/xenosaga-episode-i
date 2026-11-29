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

Las posiciones son las de font1.tex, la fuente que usan el diálogo y los menús
(prueba en PCSX2). font0.tex trae los mismos signos, pero con las agudas y las
graves de e, i, o, u intercambiadas: si aparece en algún lado, hay que
reordenar sus glifos.
"""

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


def encode(key, es):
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
