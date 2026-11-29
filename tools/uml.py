"""Correo y base de datos de la U.M.N. (sed/umn/NNNN.uml).

Un UML: cabecera de 0x60 bytes ('UML\\0@@@@', ...; en 0x20, el offset de los
adjuntos), el cuerpo desde 0x60 (texto EUC-JP con códigos, terminado en NUL y
relleno) y los adjuntos (JPEG, imágenes) desde el offset de 0x20. Los correos
son 0000-0999 y la base de datos 9000-9999.

Códigos del cuerpo, que se exportan como {XX} o {XX:args} en hexadecimal
(T-1): 0x0C + 3 bytes (color), 0x15 y 0x08 + 3 bytes, 0x0D y 0x19 + 1 byte,
0x00, 0x0B y 0x10-0x18 solos. «@x» y «#NN» también son códigos.

header.lst (correos) y dbheader.lst (base de datos) repiten, por mensaje:
u32 tamaño, u32 número, la cabecera de 0x60 y los dos primeros renglones del
cuerpo con NUL en vez de \\n (relleno a 4). El tamaño no cuenta los
últimos 4 bytes del registro.

Exportación: el renglón del asunto o título, el remitente y cada párrafo (los
bloques separados por un renglón en blanco) que tenga letras. Los renglones
van partidos a mano, con la sangría del original.
"""
import re
import struct

ARGS = {0x0C: 3, 0x15: 3, 0x08: 3, 0x0D: 1, 0x19: 1}
SINGLE = {0x00, 0x0B, *range(0x10, 0x19)}
TOKEN = re.compile(r'\{([0-9A-F]{2})(?::([0-9A-F]+))?\}')
LETTERS = re.compile(r'[A-Za-z]')


def decode(raw):
    out = []
    i = 0
    while i < len(raw):
        b = raw[i]
        if b in ARGS:
            n = ARGS[b]
            out.append('{%02X:%s}' % (b, raw[i + 1:i + 1 + n].hex().upper()))
            i += 1 + n
        elif b in SINGLE:
            out.append('{%02X}' % b)
            i += 1
        elif b >= 0xA1:
            out.append(raw[i:i + 2].decode('euc-jp'))
            i += 2
        else:
            out.append(chr(b))
            i += 1
    return ''.join(out)


def encode(s, enc):
    out = bytearray()
    pos = 0
    for m in TOKEN.finditer(s):
        out += enc(s[pos:m.start()])
        out.append(int(m.group(1), 16))
        if m.group(2):
            out += bytes.fromhex(m.group(2))
        pos = m.end()
    out += enc(s[pos:])
    return bytes(out)


class Uml:
    def __init__(self, data):
        assert data[:4] == b'UML\0'
        self.data = data
        self.head = data[:0x60]
        self.att = struct.unpack_from('<I', data, 0x20)[0]
        self.no_att = self.att == 0         # 0062.uml (un correo «Dummy»): sin offset
        if self.no_att:
            self.att = len(data)
        body = data[0x60:self.att]
        z = len(body.rstrip(b'\0'))
        self.body = body[:z]
        self.attach = data[self.att:]

    def text(self):
        return decode(self.body)

    def build(self, text, enc):
        body = encode(text, enc)
        if body == self.body:
            return self.data
        body += b'\0' * (16 - len(body) % 16)
        head = bytearray(self.head)
        if not self.no_att:
            struct.pack_into('<I', head, 0x20, 0x60 + len(body))
        return bytes(head) + body + self.attach


def segments(text):
    """[(tipo, texto)]: el cuerpo partido en piezas; las de tipo None no se exportan.

    Unir las piezas da el cuerpo exacto.
    """
    out = []
    lines = text.split('\n')
    # los dos primeros renglones: asunto/título y remitente/separador
    for i in range(min(2, len(lines))):
        line = lines[i]
        m = re.match(r'(Subject: |Sender: )?(\{0D:02\})?(.*?)((?:\{0D:00\})?)$', line)
        label, code, value, tail = m.groups()
        if label:
            out.append(('label', label.rstrip()))
            out.append((None, ' ' + (code or '')))
        elif code:
            out.append((None, code))
        out.append(('title' if i == 0 else 'sender', value) if LETTERS.search(value) else (None, value))
        out.append((None, tail + ('\n' if i < len(lines) - 1 else '')))
    rest = '\n'.join(lines[2:])
    for part in re.split(r'(\n\n+)', rest):
        if part.startswith('\n') or not LETTERS.search(TOKEN.sub('', part)):
            out.append((None, part))
        else:
            out.append(('para', part))
    return out


def width(line):
    """Ancho de un renglón en columnas (los signos de 2 bytes ocupan 2)."""
    line = TOKEN.sub('', line)
    return sum(2 if ord(c) > 0x7F else 1 for c in line)


def export_file(path, data):
    base = path.rsplit('.', 1)[0]
    u = Uml(data)
    segs = segments(u.text())
    maxw = max(width(x) for k, t in segs if k == 'para' for x in t.split('\n')) if any(k == 'para' for k, _ in segs) else 0
    lines = []
    for i, (kind, t) in enumerate(segs):
        if not kind:
            continue
        item = {'key': f'{base}#{i:03d}', 'en': t}
        if kind == 'label':
            item['note'] = 'rótulo del correo'
        elif kind == 'title':
            item['note'] = 'asunto del correo' if 'Subject' in segs[0][1] else 'título de la entrada de la base de datos'
        elif kind == 'sender':
            item['note'] = 'remitente del correo'
        else:
            item['note'] = f'párrafo: renglones partidos a mano, con la sangría del original y de hasta {maxw} columnas'
            item['max_width'] = maxw
        lines.append(item)
    return lines


def import_file(path, data, tr, enc):
    base = path.rsplit('.', 1)[0]
    u = Uml(data)
    segs = segments(u.text())
    parts = []
    for i, (kind, t) in enumerate(segs):
        es = tr.get(f'{base}#{i:03d}') if kind else None
        parts.append(t if es is None else es)
    return u.build(''.join(parts), enc)


def build_lst(lst, umls):
    """Rehace header.lst o dbheader.lst con los UML nuevos ({número: bytes})."""
    out = bytearray()
    s = end = 0
    while s + 12 <= len(lst) and lst[s + 8:s + 12] == b'UML\0':
        size, idx = struct.unpack_from('<II', lst, s)
        u = Uml(umls[idx])
        first = u.body.split(b'\n')[:2]
        strs = b'\0'.join(first) + b'\0'
        strs += b'\0' * (-len(strs) % 4)
        # el tamaño no cuenta los últimos 4 bytes del registro
        rec = struct.pack('<II', 8 + 0x60 + len(strs) - 4, idx) + u.head + strs
        out += rec
        end = s = s + size + 4
    out += lst[end:]
    return bytes(out)
