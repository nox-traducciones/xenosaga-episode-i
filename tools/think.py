"""Mensajes del combate (think/thinkNNN.bin): bytecode del intérprete de OV01.

Cada instrucción es un u16 (99, nombres en OV01 0xA433B8) seguido de sus
argumentos de 2 bytes; el contador es un desplazamiento en bytes desde el
inicio del archivo, de 15 bits. dataThinkFileLoad copia el archivo a un búfer
de 16 KB (0x436F40): ningún archivo puede pasar de 0x4000 bytes.

  MSG (0x21):  0x0021, cadena terminada en NUL y rellenada a largo par, argumento.
  GO (0x01):   0x0001, destino (literal de 15 bits).

El bucle (thinkProcessExecSub) ejecuta seguidas las instrucciones que
devuelven 0, como MSG y GO. Al importar, un mensaje que cabe se escribe en su
lugar: si sobran 4 bytes o más, un GO salta el resto; si sobran 2, la cadena
lleva dos espacios al final. Uno que no cabe se reemplaza por un GO a un
bloque con el MSG traducido, el mismo argumento y un GO de vuelta a la
instrucción siguiente; el bloque va en el hueco que dejó otro mensaje movido,
si cabe, o al final del archivo. El código original no se mueve. (Las
instrucciones 0x1E y 0x1F, «NULL», no tienen manejador: no sirven de relleno.)

En el texto, 0x1E seguido de un byte es un icono (botones, tipos de enemigo):
se exporta como {1E:XX} (T-1). Los MSG se encuentran buscando 0x0021 seguido
de una cadena válida con letras (EUC-JP, ASCII y esos iconos).
"""
import re
import struct

PREFIX = 'think/think'
LIMIT = 0x4000
MSG, GO = 0x21, 0x01
TOKEN = re.compile(r'\{1E:([0-9A-F]{2})\}')


def handles(path):
    return path.startswith(PREFIX) and path.endswith('.bin')


def _decode(raw):
    """bytes del juego -> texto con {1E:XX}; None si no es texto."""
    out = []
    i = 0
    while i < len(raw):
        b = raw[i]
        if b == 0x1E and i + 1 < len(raw):
            out.append('{1E:%02X}' % raw[i + 1])
            i += 2
        elif 0xA1 <= b <= 0xFE and i + 1 < len(raw) and 0xA1 <= raw[i + 1] <= 0xFE:
            out.append(raw[i:i + 2].decode('euc-jp'))
            i += 2
        elif 0x20 <= b < 0x7F or b == 0x0A:
            out.append(chr(b))
            i += 1
        else:
            return None
    return ''.join(out)


def _msgs(data):
    """(posición, largo total de la instrucción, bytes de la cadena, texto)."""
    o = 0
    while o < len(data) - 4:
        if struct.unpack_from('<H', data, o)[0] == MSG:
            e = data.find(b'\0', o + 2)
            raw = data[o + 2:e] if e > 0 else b''
            t = _decode(raw) if len(raw) >= 2 else None
            if t is not None and re.search('[A-Za-z]', t):
                n = len(raw) + 1
                size = 2 + n + (n & 1) + 2
                yield o, size, raw, t
                o += size
                continue
        o += 2


def _encode(es, enc):
    out = bytearray()
    last = 0
    for m in TOKEN.finditer(es):
        out += enc(es[last:m.start()]) + bytes((0x1E, int(m.group(1), 16)))
        last = m.end()
    return bytes(out + enc(es[last:]))


def export_file(path, data):
    base = path.rsplit('.', 1)[0]
    return [{'key': f'{base}#{o:04x}', 'en': t, 'note': 'mensaje del combate'} for o, _, _, t in _msgs(data)]


def _body(b):
    """Cadena + NUL + relleno a largo par."""
    return b + b'\0' * (2 - (len(b) & 1))


def import_file(path, data, tr, enc):
    base = path.rsplit('.', 1)[0]
    out = bytearray(data)
    holes = []          # [inicio, fin) de código muerto que dejan los mensajes movidos
    moved = []          # (posición del GO, bloque sin el destino de vuelta)
    for o, size, raw, t in list(_msgs(data)):
        es = tr.get(f'{base}#{o:04x}')
        if es is None or es == t:
            continue
        b = _encode(es, enc)
        room = size - 4                     # cadena + NUL + relleno del original
        if len(_body(b)) == room - 2:
            b += b' ' if len(b) & 1 else b'  '   # dos bytes de menos: espacios al final
        body = _body(b)
        arg = data[o + size - 2:o + size]
        if len(body) == room:
            out[o + 2:o + size - 2] = body
        elif len(body) <= room - 4:
            # más corto: en su lugar, y un GO salta lo que sobra
            k = o + 2 + len(body)
            out[o + 2:k] = body
            out[k:k + 2] = arg
            out[k + 2:k + 6] = struct.pack('<HH', GO, o + size)
        else:
            block = struct.pack('<H', MSG) + body + arg + struct.pack('<HH', GO, o + size)
            moved.append((o, block))
            holes.append([o + 4, o + size])
    if not moved:
        return bytes(out)
    end = len(data) + (len(data) & 1)
    out += b'\0' * (end - len(out))
    for o, block in sorted(moved, key=lambda m: -len(m[1])):
        hole = next((h for h in holes if h[1] - h[0] >= len(block)), None)
        if hole:
            at = hole[0]
            hole[0] += len(block)
        else:
            at = len(out)
            out += block
        out[at:at + len(block)] = block
        out[o:o + 4] = struct.pack('<HH', GO, at)
    if len(out) > LIMIT:
        raise ValueError(f'{path}: {len(out)} bytes, el búfer del combate tiene {LIMIT}')
    return bytes(out)
