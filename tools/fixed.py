"""Archivos de datos con registros de largo fijo: el texto se cambia en su lugar.

Cada campo es una cadena EUC-JP terminada en NUL dentro de un espacio fijo;
«max» es ese espacio menos el NUL (T-4). Medidas (TECH.md):

  endou/savemap.bin    37 registros de 70 bytes (lugares de la pantalla de
                       guardado): zona [33], lugar [33], número en +66.
  tec/umn/umntxt.bin   6 registros de 128: nombre [32], descripción [96].
  enemy/robo/tanaka/CASINO.res
                       51 premios desde 0x8, de 124 bytes: precio (u32),
                       nombre [40], descripción [80]; y 4 rótulos de fichas
                       desde 0x18BC, de 32 bytes: cantidad (u32), rótulo [28].
  muobj/.../karakama/evtitem.dat
                       255 registros de 128 (objetos de evento): el nombre y,
                       detrás de su NUL, la descripción. Los dos comparten los
                       128 bytes: el «max» de cada uno reparte el espacio libre
                       (un tercio para el nombre).

Un campo sin letras (relleno) no se exporta. Si la traducción es igual al
original, los bytes quedan como estaban (algunos campos traen basura detrás
del NUL).
"""
import re

# ruta -> [(inicio, tamaño del registro, cantidad, [(desplazamiento, tamaño, nota)])]
TABLES = {
    'endou/savemap.bin': [(0, 70, 37, [(0, 33, 'pantalla de guardado: nombre de la zona, corto'),
                                       (33, 33, 'pantalla de guardado: lugar dentro de la zona, abreviado como el original')])],
    'tec/umn/umntxt.bin': [(0, 128, 6, [(0, 32, 'nombre de un complemento de la U.M.N.'),
                                        (32, 96, 'descripción de un complemento de la U.M.N.')])],
    'enemy/robo/tanaka/CASINO.res': [(0x8, 124, 51, [(4, 40, 'nombre de un premio del casino'),
                                                     (44, 80, 'descripción de un premio del casino')]),
                                     (0x18BC, 32, 4, [(4, 28, 'rótulo de compra de fichas del casino: cantidad y precio alineados con espacios')])],
}
PAIRED = re.compile(r'karakama/evtitem\.dat$')
PAIR_SIZE = 128

LETTER = re.compile(rb'[A-Za-z]|[\xa1-\xfe]')


def handles(path):
    return path in TABLES or bool(PAIRED.search(path))


def _fields(path, data):
    """(clave, desplazamiento, espacio, texto en bytes) de cada campo con texto."""
    base = path.rsplit('.', 1)[0]
    if PAIRED.search(path):
        for i in range(len(data) // PAIR_SIZE):
            rec = data[i * PAIR_SIZE:(i + 1) * PAIR_SIZE]
            if not LETTER.search(rec[:1] or b''):
                continue
            name, desc = rec.split(b'\0')[:2]
            yield f'{base}#{i:03d}', i * PAIR_SIZE, (name, desc)
        return
    for start, size, count, fields in TABLES[path]:
        for i in range(count):
            for off, room, note in fields:
                a = start + i * size + off
                t = data[a:a + room].split(b'\0')[0]
                if LETTER.search(t):
                    yield f'{base}#{a:04x}', a, (room, t, note)


def _pair_max(name, desc):
    free = PAIR_SIZE - 2 - len(name) - len(desc)
    mn = len(name) + free // 3
    return mn, PAIR_SIZE - 2 - mn


def export_file(path, data):
    out = []
    for key, a, v in _fields(path, data):
        if PAIRED.search(path):
            name, desc = v
            mn, md = _pair_max(name, desc)
            out.append({'key': key + '.nombre', 'en': name.decode('euc-jp'), 'max': mn,
                        'note': 'nombre de un objeto de evento'})
            if desc:
                out.append({'key': key + '.desc', 'en': desc.decode('euc-jp'), 'max': md,
                            'note': 'descripción de un objeto de evento'})
        else:
            room, t, note = v
            out.append({'key': key, 'en': t.decode('euc-jp'), 'max': room - 1, 'note': note})
    return out


def import_file(path, data, tr, enc):
    out = bytearray(data)
    for key, a, v in _fields(path, data):
        if PAIRED.search(path):
            name, desc = v
            n2 = tr.get(key + '.nombre')
            d2 = tr.get(key + '.desc')
            n2 = name if n2 is None or n2 == name.decode('euc-jp') else enc(n2)
            d2 = desc if d2 is None or d2 == desc.decode('euc-jp') else enc(d2)
            if (n2, d2) == (name, desc):
                continue
            rec = n2 + b'\0' + d2 + b'\0'
            if len(rec) > PAIR_SIZE:
                raise ValueError(f'{key}: nombre y descripción pasan de {PAIR_SIZE} bytes')
            out[a:a + PAIR_SIZE] = rec.ljust(PAIR_SIZE, b'\0')
        else:
            room, t, _ = v
            es = tr.get(key)
            if es is None or es == t.decode('euc-jp'):
                continue
            b = enc(es)
            if len(b) >= room:
                raise ValueError(f'{key}: {len(b)} bytes, el campo tiene {room - 1}')
            out[a:a + room] = b.ljust(room, b'\0')
    return bytes(out)
