"""Letras españolas en la fuente del combate (OV01): comandos, enemigos, «Menu».

La fuente es la textura 11 del combate (sed/stat/stat.xtx, primera imagen:
384x128 subida como PSMCT32 y leída como PSMT8 de 1024 de ancho), con celdas
de 10x18 en una grilla de 25 columnas desde x=512. menuFontPut (0xA2B7B8)
recorre el texto: «#XX» es la celda XX (hexadecimal); un byte con el bit alto
es un signo de 2 bytes que busca menuDFontIdxGet (0xA2B718) en la tabla
apuntada por 0xA3F7DC (230 pares) y devuelve su posición + 175; los demás
bytes, menuFontIdxGet en la tabla de 1 byte (0xA3F7D8).

La textura ya trae las letras con tilde (celdas 63 a 123), ¡ y ¿ (144 y 146)
y « » (164 y 165), pero ninguna tabla las nombra: el texto en español (las
letras van con los códigos de 2 bytes de hooks.py) salía en blanco o con otros
signos. El arreglo: una tabla de 2 bytes nueva, en la zona nueva del ejecutable
(exe.RELOC), donde la posición es la celda (CELLS); las posiciones 175 a 229
llevan lo que tenía la tabla original, y menuDFontIdxGet suma 0 en vez de 175.
Así lo que ya funcionaba sigue igual.

La tabla de 1 byte tampoco tiene «!», «?», «,» ni «:», aunque estén en la
textura (también salían en blanco en inglés): se escriben en sus celdas, que
en la tabla tenían un espacio repetido (PUNCT).
"""
import struct

import hooks

POINTER = 0xA3F7DC          # puntero a la tabla de 2 bytes (OV01, .data)
TABLE1 = 0xA46AF8           # tabla de 1 byte (230 signos; la posición es la celda)
ADD_175 = 0xA2B748          # addiu v0,a2,175 en menuDFontIdxGet
ADD_0 = 0x24C20000          # addiu v0,a2,0
OLD_BASE = 175
ENTRIES = 230

# letra -> celda de la textura (identificadas por el trazo de la tilde)
CELLS = {
    'Á': 64, 'É': 71, 'Í': 75, 'Ó': 82, 'Ú': 88, 'Ü': 90, 'Ñ': 80,
    'á': 96, 'é': 100, 'í': 106, 'ó': 112, 'ú': 118, 'ü': 120, 'ñ': 110,
    '¡': 144, '¿': 146, '«': 164, '»': 165,
}


# signo ASCII -> celda, para la tabla de 1 byte
PUNCT = {'!': 143, '?': 145, ',': 148, ';': 150, ':': 151, '=': 214, '+': 216, '&': 219}


def table(ov01, elf):
    """La tabla nueva (ENTRIES pares de bytes), con la original de ov01."""
    old_addr = struct.unpack_from('<I', ov01, elf.off(POINTER))[0]
    old = ov01[elf.off(old_addr):elf.off(old_addr) + 2 * (ENTRIES - OLD_BASE)]
    out = bytearray(2 * ENTRIES)
    out[2 * OLD_BASE:] = old
    for ch, cell in CELLS.items():
        code = hooks.SPANISH[ch]
        assert len(code) == 2 and cell < OLD_BASE
        out[2 * cell:2 * cell + 2] = code
    return bytes(out)


def patch(ov01, elf, addr):
    """Apunta la búsqueda de 2 bytes de ov01 (bytearray) a la tabla en addr."""
    struct.pack_into('<I', ov01, elf.off(POINTER), addr)
    assert struct.unpack_from('<I', ov01, elf.off(ADD_175))[0] == 0x24C200AF
    struct.pack_into('<I', ov01, elf.off(ADD_175), ADD_0)
    t1 = elf.off(TABLE1)
    for ch, cell in PUNCT.items():
        assert ov01[t1 + cell] == 0x20 and ord(ch) not in ov01[t1:t1 + ENTRIES]
        ov01[t1 + cell] = ord(ch)
