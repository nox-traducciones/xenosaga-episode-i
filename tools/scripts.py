"""Texto de los guiones (.evt): clases Java dentro de contenedores FL00.

Qué cadenas son texto visible: las que el código guarda en un arreglo
(aastore: los diálogos de campo, que después recibe Window.print(String[], int))
y la última cadena que recibe un método de mensaje (Window.print, MSG, MSGW,
_MSG, iMSG, sMSG, msg_print, Menu.addItem). Lo demás (nombres de animaciones,
cámaras, hilos y la depuración de System.println) no se exporta. Tampoco las
cadenas con kana, kanji o letras de ancho completo: son restos de depuración que
la versión USA no muestra.

Una cadena que es solo «/[label(Nombre)]» se exporta como el nombre (lo que se
ve en la ventana); al importar se vuelve a envolver en el código.

Quién habla (`speaker`): el nombre de la ventana (/[label(Nombre)]) en los
diálogos de campo; en las escenas, el primer String de msg_print, MSG o _MSG
(un nombre, a veces en japonés: 【シオン】) o, en los MSG que reciben el
personaje (xeno/Chr), el nombre del campo que lo guarda (shion, jr_h, com_0).
El tipo de ese campo (Human, Characters, FaceChr...) no es quién habla, y
Window.print, MSGW y Menu.addItem no lo reciben: esas líneas van sin hablante.

Clave: «ruta/ARCHIVO#Clase:NNNN», con NNNN el índice de la cadena UTF8 en el
constant pool de la clase (no cambia al traducir).
"""
import re
import struct
import unicodedata

from fl00 import FL00, JavaClass, _LEN

ENC = 'euc-jp'
TEXT_METHODS = {'print', 'MSG', 'MSGW', '_MSG', 'iMSG', 'sMSG', 'msg_print', 'addItem'}
# métodos de mensaje cuyo primer String es quién habla (un id o un nombre), no texto
SPEAKER_FIRST = {'_MSG', 'msg_print', 'MSG'}
DEBUG = re.compile('[぀-ヿ㐀-鿿！-～ｦ-ﾟ]')
CODE = re.compile(r'/\[[^\]]*\]')
LABEL = re.compile(r'/\[label\(([^)]*)\)\]')
APPEND_TEXT = re.compile(r'[a-z]{3,}[ !?.]')


def decode(raw):
    return raw.decode(ENC)


def _ref(jc, idx):
    """(clase, nombre, descriptor) de una referencia del pool."""
    off = jc.pool[idx][1]
    cls, nt = struct.unpack_from('>HH', jc.data, off + 1)
    o2 = jc.pool[nt][1]
    n, t = struct.unpack_from('>HH', jc.data, o2 + 1)
    return jc.utf8(jc.pool[cls][2]), jc.utf8(n), jc.utf8(t)


def _walk(code):
    pc = 0
    while pc < len(code):
        op = code[pc]
        yield pc, op
        if op == 0xaa:
            q = (pc + 4) & ~3
            lo, hi = struct.unpack_from('>ii', code, q + 4)
            pc = q + 12 + 4 * (hi - lo + 1)
        elif op == 0xab:
            q = (pc + 4) & ~3
            n = struct.unpack_from('>i', code, q + 4)[0]
            pc = q + 8 + 8 * n
        elif op == 0xc4:
            pc += 6 if code[pc + 1] == 0x84 else 4
        else:
            pc += _LEN[op]


def _speaker(s):
    """Nombre de quien habla tal como lo da el guion: sin 【】 ni [OFF], y con
    las letras de ancho completo pasadas a normales (Ｊｒ． -> Jr.), sin la marca de voz en off (OFF)."""
    s = unicodedata.normalize('NFKC', s).replace('−', '-')
    s = re.sub(r'[\[(]?OFF[\])]?$', '', s)
    return s.strip('【】 ') or None


def class_texts(jc, japanese=False, groups=False):
    """[(índice UTF8, texto, quién habla, tipo)] en el orden del código, sin repetir.

    japanese: también las cadenas con kana o kanji (para leer la versión
    japonesa, la de apoyo; en la USA son depuración).
    groups: agrega a cada una su conversación (método y número de arreglo o
    llamada dentro de él) y devuelve también las repetidas (una cadena que el
    guion usa dos veces), para emparejar las dos versiones (support.py).

    tipo: 'label' (nombre de la ventana), 'menu' (opciones, una por renglón),
    'msg' (subtítulo de escena) o 'text'.
    """
    out = {}
    order = []
    group = None
    seen = []           # cada aparición (índice, conversación), con las repetidas

    def add(idx, speaker, kind):
        seen.append((idx, group))
        if idx not in out:
            out[idx] = [speaker, kind, group]
            order.append(idx)
        elif speaker and not out[idx][0]:
            out[idx][0] = speaker

    for m, (mname, code) in enumerate(jc.methods()):
        group = (m, mname, 0)
        pend = []           # [(índice UTF8)]
        chr_field = None    # nombre del último campo de tipo personaje leído
        label = None
        for pc, op in _walk(code):
            if op in (0x12, 0x13, 0x14):
                i = code[pc + 1] if op == 0x12 else struct.unpack_from('>H', code, pc + 1)[0]
                if jc.pool[i] and jc.pool[i][0] == 8:
                    pend.append(jc.pool[i][2])
            elif op in (0xb2, 0xb4):
                cls, name, desc = _ref(jc, struct.unpack_from('>H', code, pc + 1)[0])
                if re.fullmatch(r'L\w+\$\w+;', desc):
                    chr_field = name
            elif op == 0xbd:               # anewarray: empieza otro arreglo
                group = (m, mname, group[2] + 1)
            elif op == 0x53 and pend:      # aastore: un elemento de un arreglo de diálogo
                for idx in pend:
                    s = decode(jc.text(idx))
                    lab = LABEL.match(s)
                    if lab:
                        label = lab.group(1) or None
                    add(idx, label, 'text')
                    if '/[close()]' in s:
                        label = None
                pend = []
            elif op in (0xb6, 0xb7, 0xb8, 0xb9) and pend:
                cls, name, desc = _ref(jc, struct.unpack_from('>H', code, pc + 1)[0])
                if name in TEXT_METHODS:
                    nstr = desc.split(')')[0].count('Ljava/lang/String;')
                    speaker = chr_field if 'Lxeno/Chr;' in desc else None
                    if name in SPEAKER_FIRST and nstr >= 2 and len(pend) >= 2:
                        speaker = _speaker(decode(jc.text(pend[-2]))) or speaker
                    kind = 'menu' if name == 'addItem' else 'msg' if 'MSG' in name or name == 'msg_print' else 'text'
                    add(pend[-1], speaker, kind)
                elif name == 'append':
                    for idx in pend:
                        if APPEND_TEXT.search(CODE.sub('', decode(jc.text(idx)))):
                            add(idx, None, 'text')
                pend = []
                chr_field = None if name in TEXT_METHODS else chr_field
                if name in TEXT_METHODS:
                    group = (m, mname, group[2] + 1)

    res = []
    for idx, grp in (seen if groups else [(i, None) for i in order]):
        raw = jc.text(idx)
        try:
            s = decode(raw)
        except UnicodeDecodeError:
            continue
        if DEBUG.search(s) and not japanese:
            continue
        speaker, kind, first = out[idx]
        grp = grp or first
        lab = LABEL.fullmatch(s)
        if lab:
            if lab.group(1):
                res.append((idx, lab.group(1), None, 'label', grp))
            continue
        if not CODE.sub('', s).strip():
            continue
        res.append((idx, s, speaker, kind, grp))
    return res if groups else [x[:4] for x in res]


NOTES = {
    'label': 'nombre de quien habla, en la ventana de diálogo',
    'menu': 'opciones de un menú: una por renglón, la misma cantidad que el original',
    'msg': 'subtítulo de escena: los saltos de renglón son manuales',
}


def export_file(path, data):
    """Líneas del formato común de un .evt."""
    base = path.rsplit('.', 1)[0]
    lines = []
    for cname, cdata in FL00(data).files():
        cname = cname.split('/')[-1].rsplit('.', 1)[0]
        jc = JavaClass(cdata)
        for idx, s, speaker, kind in class_texts(jc):
            item = {'key': f'{base}#{cname}:{idx:04d}', 'en': s}
            if speaker:
                item['speaker'] = speaker
            if kind in NOTES:
                item['note'] = NOTES[kind]
            lines.append(item)
    return lines


def import_file(path, data, tr, encode):
    """Devuelve el .evt con las traducciones de tr ({clave: texto}) aplicadas."""
    base = path.rsplit('.', 1)[0]
    fl = FL00(data)
    datas = []
    changed = False
    for cname, cdata in fl.files():
        cname = cname.split('/')[-1].rsplit('.', 1)[0]
        jc = JavaClass(cdata)
        changes = {}
        for idx, s, speaker, kind in class_texts(jc):
            es = tr.get(f'{base}#{cname}:{idx:04d}')
            if es is None:
                continue
            if kind == 'label':
                es = f'/[label({es})]'
            raw = encode(es)
            if raw != jc.text(idx):
                changes[idx] = raw
        if changes:
            changed = True
            cdata = jc.build(changes)
        datas.append(cdata)
    return fl.build(datas) if changed else data
