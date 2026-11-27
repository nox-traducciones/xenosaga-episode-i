"""Conversaciones de la U.M.N. (sed/umn/eventNN.txt): texto EUC-JP con etiquetas.

  <speech>NN / <char>NOMBRE / [<mot>N] / <msg> texto </msg> / </speech>

El texto lleva escapes octales que son códigos (T-1): \\15\\2 y \\15\\0 (abren y
cierran), \\14\\R\\G\\B (color) y \\37 (espera una tecla). Los renglones van
partidos a mano. Se exporta el texto de cada <msg>, con el nombre de <char>.
"""
import re

MSG = re.compile(rb'(<speech>([^\n]*)\n<char>([^\n]*)\n(?:[^<]*<(?!msg>)[^\n]*\n)*<msg>\n)(.*?)(\n</msg>)', re.S)


def export_file(path, data):
    base = path.rsplit('.', 1)[0]
    out = []
    for i, m in enumerate(MSG.finditer(data)):
        out.append({'key': f'{base}#{i:02d}', 'en': m.group(4).decode('euc-jp'),
                    'speaker': m.group(3).decode('ascii').strip().title(),
                    'note': 'conversación de la U.M.N.: renglones partidos a mano'})
    return out


def import_file(path, data, tr, enc):
    base = path.rsplit('.', 1)[0]
    parts = []
    last = 0
    for i, m in enumerate(MSG.finditer(data)):
        es = tr.get(f'{base}#{i:02d}')
        if es is None:
            continue
        parts += [data[last:m.start(4)], enc(es)]
        last = m.end(4)
    return b''.join(parts) + data[last:]
