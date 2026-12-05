"""Texto del ejecutable (SLUS_204.69) y de los overlays (OVnn.OVL).

Los overlays son ELF que xglCdLoadOverlay carga en 0xA00000 con
sceSifLoadElf (la zona llega hasta 0xA80000, donde empieza la memoria del
juego). El ejecutable trae una copia de OV02 (sección ov02); se cambian las dos.

Cada cadena (ASCII o EUC, terminada en NUL) se exporta con la clave
«exe/ARCHIVO#DIRECCIÓN». Sus referencias:
  - palabras de 32 bits en los datos con su dirección (tablas de punteros);
  - pares lui/addiu (o ori) en el código;
  - addiu rX, gp, n (las cadenas de .sdata; gp = 0x4dfb70).
Los overlays pueden usar cadenas del ejecutable, así que las referencias a las
del ejecutable se buscan en todos los archivos.

Al importar, una cadena que cabe en su lugar (su largo más los ceros que la
siguen) se escribe ahí. Si no cabe, va a una zona nueva del ejecutable (un
segmento que se carga en RELOC, por debajo de los overlays; el heap de crt0
termina en 0x9AD910 y nada apunta a esa zona) y se corrigen sus referencias.
No se puede mover una cadena sin referencias (está en un registro de largo
fijo), una que se usa por gp ni una cuyo lui se comparte con otra cosa: esas
llevan «max» (bytes, T-4). Tampoco una que el código lee directamente (el
compilador copia en línea las cadenas constantes con lwl/lwr o ldl/ldr y su
largo fijo: «Changed to »): esas no pueden crecer, «max» es su largo original.

Códigos de la fuente. Un byte menor que 0x20 (salvo tabulador y salto) es una
orden de xglFont con parámetros, que pueden ser 00: «0B 19 03 0D 00» devuelve
el color normal. El largo de cada una está en la tabla de xglFontGetSPcodeSize.
Las cadenas con texto entre códigos se listan en CODED y se exportan enteras,
con cada código como {XX} o {XX:PARÁMETROS}.
"""
import bisect
import re
import struct

import battlefont
import tagfont
from elfstr import Elf, TEXT
from hooks import encode_coded

GP = 0x4DFB70
# lecturas: lb lh lwl lw lbu lhu lwr lwu ld lq ldl ldr
LOADS = {0x20, 0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27, 0x37, 0x1E, 0x1A, 0x1B}
RELOC = 0x9C0000
RELOC_END = 0xA00000

FILES = ['SLUS_204.69', 'OV01.OVL', 'OV02.OVL', 'OV10.OVL', 'OV11.OVL', 'OV12.OVL']
SLUS_DATA = ['.data', '.rodata', '.sdata']

JP = re.compile(rb'[\xa4\xa5][\xa1-\xfe]|[\xb0-\xfe][\xa1-\xfe]')
PATH = re.compile(rb'\.(xtx|bin|tex|lex|evt|jpg|ipu|dat|res|fpk|SWD|SED|SMD|cam|pss|IRX|ELF|vds|esd|jnt|uml|lst|txt|id|IMG|OVL|bxx|c|h)\b'
                  rb'|\\|cdrom|host0|^[a-z0-9]+:', re.I)
DEBUG = re.compile(rb'%[-0-9.]*[xXpf]|\(\)|==|!=|<=|>=|->|\bNIL\b|\*\*|ASSERT|\berr\b|failure|^sce|\bm_|\bp[A-Z]\w*'
                   rb'|\[%|=%|=\s*%|: %[dsx]|\n$|^\s*$|_')


# identificadores con pinta de texto: modelos (GUNO021), atributos de Java, pruebas
IDENT = re.compile(rb'^[A-Z]{3,5}\d{2,3}[A-Z]?\s*$|^(Code|SourceFile|LineNumberTable|InnerClasses|Synthetic|'
                   rb'ConstantValue|Exceptions|Exceotions|LocalVariableTable|Infinity)$|hoge|^[A-Z]+ [A-Z]*MOVE$'
                   rb'|ABCDEFGHIJ|0123456789')
# rótulos en mayúsculas que sí se ven: los títulos de la ayuda de Xeno Card
# (OV10, un bloque seguido), «AP MAX» y «HARD MODE»
CAPS_UI = (('OV10.OVL', 0xA47F00, 0xA482E0), ('OV01.OVL', 0xA4DAA0, 0xA4DAA1), ('OV12.OVL', 0xA51658, 0xA51659),
           # comandos del combate: NEEDLE, SWORD, S-SAULT, BLASTER y PUNCH
           ('OV01.OVL', 0xA4C4B8, 0xA4C4E0))

# rótulos de los títulos que empiezan con el byte 01: se traduce lo que sigue y el
# byte se conserva. Solo los confirmados en el juego (hay más: PENDING.md)
TAG = b'\x01'
TAGGED = {
    'SLUS_204.69': (0x4c72e0,                                       # Clear Time
                    0x4da8c0, 0x4da960, 0x4daa68, 0x4db070, 0x4db190,   # Money
                    0x4da8c8, 0x4daa70,                              # Time
                    0x4da8f0),                                       # Nextlv
}

# cadenas con códigos que ve el jugador (el filtro de abajo no sirve: el primer
# 00 de un parámetro las parte). Quedan fuera las de depuración, los nombres
# internos (ListEp, HairTest) y los títulos que son solo un nombre.
CODE_SIZES = 0x490990       # un byte por código: cuántos parámetros lleva
CODED = {
    'SLUS_204.69': (
        # pausa de las escenas, disco y guardado
        0x362720, 0x362730, 0x362760, 0x4c02a8, 0x4c0650, 0x4c0698, 0x4c0738,
        # tarjeta de memoria
        0x4c3f88, 0x4c4088, 0x4c40f0, 0x4c4100, 0x4c4140, 0x4c4150, 0x4c4180, 0x4c4220, 0x4c4238,
        0x4c4278, 0x4c42d0, 0x4c4310, 0x4c43a8, 0x4c43d8, 0x4c4428, 0x4c4498, 0x4c4500, 0x4c4568,
        # menús
        0x4c5a48, 0x4c5a98, 0x4c5ac8, 0x4c5ae0, 0x4c5b30, 0x4c5b48, 0x4c5be0, 0x4c6088, 0x4c6e70,
        0x4c74e0, 0x4c7590, 0x4c7630, 0x4c80a0, 0x4c8a90, 0x4c96f8, 0x4ca4e0, 0x4ca508, 0x4ca530,
        0x4db128),
    'OV01.OVL': (0xa465f8,),
    'OV02.OVL': (0xa114c8, 0xa11520, 0xa124d0, 0xa124e0, 0xa12c10, 0xa12c30, 0xa12c50,
                 0xa13108, 0xa13118, 0xa13128),
    'OV10.OVL': (
        0xa42050, 0xa42070, 0xa420a0, 0xa420d0, 0xa42120, 0xa424d8, 0xa42b20, 0xa42b30, 0xa42b88,
        0xa42bb8, 0xa42be8,
        # nombres de los sobres y mazos
        *range(0xa437f0, 0xa43988, 0x18), 0xa43988, 0xa439a0, 0xa439b8,
        # páginas de la ayuda de Xeno Card
        0xa43db8, 0xa43ef0, 0xa44cc0, 0xa45030, 0xa450f8, 0xa452f0, 0xa45a70, 0xa45bd8, 0xa45cc0,
        0xa45df0, 0xa461d0, 0xa46368, 0xa46628, 0xa467b0, 0xa468d0, 0xa46a50, 0xa46b38, 0xa46f38,
        0xa47160, 0xa47b08, 0xa47e38,
        0xa49008, 0xa49020, 0xa49038, 0xa49050, 0xa49068, 0xa49080, 0xa49098, 0xa49780, 0xa497d0,
        0xa49818, 0xa49828, 0xa4cd90, 0xa4ce48, 0xa4daa0, 0xa4f330),
    'OV11.OVL': (0xa0c358, 0xa0cc30, 0xa0cdd0, 0xa0db70),
}

# funciones que reciben nombres internos o mensajes de depuración: una cadena que
# solo se pasa a ellas no es texto del jugador
NOT_TEXT_CALLS = {'RgError', 'RgWarn', '_Error', '_Error1', 'RgHeapDump_sub', 'tracePrint',
                  'xglFontDebugPrintf', 'keyCmd2tid', 'xglSoundLoadEffect', '_LoadSequence',
                  'RgWeaponSetup', 'InstanceOfRgHeap'}

# nombres internos en CamelCase (KickEvent, MagicCarpetCome, BattleWindowTest, NaN)
CAMEL = re.compile(rb'[a-z][A-Z]')


def visible(t, caps_ok=False):
    """¿Es texto que ve el jugador?"""
    if JP.search(t) or PATH.search(t) or DEBUG.search(t) or IDENT.search(t) or CAMEL.search(t):
        return False
    if not caps_ok and not re.search(rb'[a-z]', t):
        # sin minúsculas: nombres internos (MAP, CAM, MOT, SHION, UKUN, REGISTCF,
        # DRILL STOP). Algún rótulo en mayúsculas puede quedar fuera (PAUSE, TECH):
        # se agrega a mano cuando se confirme en el juego que se ve.
        return False
    words = re.findall(rb'[A-Za-z]{3,}', t)
    if not words:
        return False
    if b' ' not in t.strip() and b'\n' not in t:
        # una palabra suelta: nombre propio o rótulo con mayúscula (Hydra, Equip)
        return bool(re.fullmatch(rb"[A-Z][A-Za-z.'\-]+[0-9]*|[A-Z][A-Z0-9.\-]+", t.strip()))
    return True


def coded_end(data, off, sizes):
    """Posición del 00 que termina la cadena, saltando los parámetros de los códigos."""
    while data[off]:
        c = data[off]
        if c < 32 and c not in (9, 10):
            assert sizes[c] != 255, f'código {c:#x} de largo variable'
            off += sizes[c]
        off += 1
    return off


def decode_coded(t, sizes):
    out, i, start = [], 0, 0
    while i < len(t):
        c = t[i]
        if c < 32 and c not in (9, 10):
            args = t[i + 1:i + 1 + sizes[c]].hex().upper()
            out += [t[start:i].decode('euc-jp'), '{%02X%s}' % (c, ':' + args if args else '')]
            i += 1 + sizes[c]
            start = i
        else:
            i += 1
    out.append(t[start:].decode('euc-jp'))
    return ''.join(out)


def code_ranges(elf, name):
    """[(desde, hasta)] del código, en direcciones."""
    if name == 'SLUS_204.69':
        a, o, s, _ = elf.sections['.text']
        out = [(a, a + s)]
        a, o, s, _ = elf.sections['ov02']
        return out + [('ov02', a, a + s)]
    return [(0xA00000, elf.code_end)]


def _code_end(elf):
    """Fin del código de un overlay: el final de su última función."""
    shoff = struct.unpack_from('<I', elf.data, 32)[0]
    shnum = struct.unpack_from('<H', elf.data, 48)[0]
    end = 0xA00000
    for i in range(shnum):
        sh = struct.unpack_from('<10I', elf.data, shoff + i * 40)
        if sh[1] == 2:      # SYMTAB
            off, size = sh[4], sh[5]
            for k in range(off, off + size, 16):
                name, value, sz, info = struct.unpack_from('<IIIB', elf.data, k)
                if info & 0xF == 2:
                    end = max(end, value + sz)
    return end


class Program:
    """Los seis ELF, sus cadenas y sus referencias."""

    def __init__(self, files):
        self.data = {n: bytearray(d) for n, d in files.items()}
        self.elf = {n: Elf(bytes(d)) for n, d in files.items()}
        for n, e in self.elf.items():
            if n != 'SLUS_204.69':
                e.code_end = _code_end(e)
        self.strings = {}       # (archivo, dirección) -> bytes
        for n, e in self.elf.items():
            if n == 'SLUS_204.69':
                secs = SLUS_DATA
            else:
                secs = [s for s in e.sections if s.startswith('ov')]
            for a, t in self._strings(e, secs, n).items():
                self.strings[(n, a)] = t
        self._coded()
        self.tagged = set()
        for n, addrs in TAGGED.items():
            for a in addrs:
                t = bytes(self.data[n][self.elf[n].off(a):]).split(b'\0', 1)[0]
                assert t.startswith(TAG), f'{n} {a:#x}: no es un rótulo'
                self.strings[(n, a)] = t
                self.tagged.add((n, a))
        self._refs()

    def _coded(self):
        """Cambia los trozos de cada cadena de CODED por la cadena entera."""
        slus = self.elf['SLUS_204.69']
        self.sizes = bytes(self.data['SLUS_204.69'][slus.off(CODE_SIZES):slus.off(CODE_SIZES) + 32])
        self.coded = set()
        for n, addrs in CODED.items():
            for a in addrs:
                off = self.elf[n].off(a)
                end = coded_end(self.data[n], off, self.sizes)
                for k in [k for k in self.strings if k[0] == n and a <= k[1] < a + end - off]:
                    del self.strings[k]
                self.strings[(n, a)] = bytes(self.data[n][off:end])
                self.coded.add((n, a))

    def _strings(self, e, secs, n):
        out = {}
        for name in secs:
            a, off, size, _ = e.sections[name]
            lo = a if n == 'SLUS_204.69' else e.code_end
            blob = e.data[off:off + size]
            for m in TEXT.finditer(blob):
                addr = a + m.start()
                if addr < lo:
                    continue
                if m.start() % 4 == 0 or blob[m.start() - 1] == 0:
                    out[addr] = m.group()[:-1]
        return out

    def _scan(self, n, start, end, sec_off, targets, words):
        """Referencias en [start, end) de un archivo: código (pares, gp) y palabras de datos."""
        d = self.data[n]
        found = []
        hi = {}
        uses = {}
        lo_reg = {}     # registro -> dirección de cadena que quedó en él (par lui/addiu)
        starts = sorted(targets) if not words else None
        for i in range(0, end - start - 3, 4):
            off = sec_off + i
            w = struct.unpack_from('<I', d, off)[0]
            if words:
                if w in targets:
                    found.append((w, ('word', n, off)))
                continue
            op = w >> 26
            rs, rt = (w >> 21) & 31, (w >> 16) & 31
            imm = w & 0xFFFF
            # cualquier uso de un registro que tenía un lui cuenta para saber si se comparte
            for r in {rs, rt} if op != 0x0F else {rs}:
                if r in hi:
                    uses[hi[r][1]] = uses.get(hi[r][1], 0) + 1
            if not words and op in LOADS:
                simm = imm - 0x10000 if imm & 0x8000 else imm
                v = None
                if rs in lo_reg:
                    v = lo_reg[rs]
                elif rs in hi:
                    v = self._containing(starts, (hi[rs][0] + simm) & 0xFFFFFFFF)
                if v is not None:
                    found.append((v, ('inline', n, off)))
            if op == 0x0F:
                hi[rt] = (imm << 16, off)
                uses[off] = 0
                lo_reg.pop(rt, None)
            elif op in (0x09, 0x0D, 0x19) and rs == 28 and op == 0x09:
                v = (GP + (imm - 0x10000 if imm & 0x8000 else imm)) & 0xFFFFFFFF
                if v in targets:
                    found.append((v, ('gp', n, off)))
            elif op in (0x09, 0x0D, 0x19) and rs in hi:
                base, lui_off = hi[rs]
                v = (base + (imm - 0x10000 if imm & 0x8000 and op != 0x0D else imm)) & 0xFFFFFFFF
                if v in targets:
                    found.append((v, ('pair', n, lui_off, off, rt == rs)))
                    lo_reg[rt] = v
            if op == 0 and (w & 63) in (8, 9) or op in (2, 3):
                hi = {}     # salto: el valor de los lui ya no sirve
                lo_reg = {}
        return found, uses

    def calls(self, key):
        """Funciones que se llaman justo después de armar la cadena (primer jal en 12 instrucciones)."""
        out = set()
        for r in self.refs[key]:
            if r[0] != 'pair':
                continue
            d = self.data[r[1]]
            for i in range(1, 13):
                w = struct.unpack_from('<I', d, r[3] + 4 * i)[0]
                if w >> 26 == 3:
                    t = (w & 0x3FFFFFF) << 2
                    out.add(next((e.funcs[t] for e in self.elf.values() if t in e.funcs), hex(t)))
                    break
        return out

    def _containing(self, starts, v):
        """La cadena que contiene la dirección v (o los 8 bytes que siguen a su NUL)."""
        i = bisect.bisect_right(starts, v) - 1
        if i < 0:
            return None
        a = starts[i]
        for key in (('SLUS_204.69', a),) + tuple((m, a) for m in FILES[1:]):
            if key in self.strings:
                return a if v < a + len(self.strings[key]) + 8 else None
        return None

    def _refs(self):
        """Referencias de cada cadena. La copia de OV02 del ejecutable no se recorre:
        al importar se copia de OV02.OVL, que es idéntica."""
        self.refs = {k: [] for k in self.strings}
        self.lui_uses = {}
        slus = {a for (n, a) in self.strings if n == 'SLUS_204.69'}
        for n, e in self.elf.items():
            own = {a for (m, a) in self.strings if m == n}
            if n == 'SLUS_204.69':
                areas = [('.text', False)] + [(sec, True) for sec in SLUS_DATA + ['.vudata', '.lit4', '.ctors', '.dtors']]
                for sec, words in areas:
                    a, o, size, _ = e.sections[sec]
                    f, u = self._scan(n, a, a + size, o, own, words)
                    self._add(n, f, own)
                    self.lui_uses.update({(n, k): v for k, v in u.items()})
            else:
                (va, off, fs, fl), = e.segs
                base = off + (0xA00000 - va)        # algunos OVL cargan también la cabecera (desde 0x9FF000)
                end = va + fs
                f, u = self._scan(n, 0xA00000, e.code_end, base, own | slus, False)
                self._add(n, f, own)
                self.lui_uses.update({(n, k): v for k, v in u.items()})
                f, _ = self._scan(n, e.code_end, end, base + e.code_end - 0xA00000, own | slus, True)
                self._add(n, f, own)

    def _add(self, n, found, own):
        for v, ref in found:
            key = (n, v) if v in own and n != 'SLUS_204.69' else ('SLUS_204.69', v)
            if n == 'SLUS_204.69':
                key = (n, v)
            if key in self.refs:
                self.refs[key].append(ref)

    def slot(self, key):
        """Bytes que tiene la cadena en su lugar (sin contar el NUL final)."""
        n, a = key
        d = self.data[n]
        off = self.elf[n].off(a)
        k = off + len(self.strings[key])
        while k < len(d) and d[k] == 0:
            k += 1
        return k - off - 1

    def movable(self, key):
        refs = self.refs[key]
        if not refs:
            return False
        for r in refs:
            if r[0] in ('gp', 'inline'):
                return False
            if r[0] == 'pair' and self.lui_uses.get((r[1], r[2]), 99) > 1:
                return False
        return True


def visible_keys(prog):
    out = []
    for key, t in prog.strings.items():
        n, a = key
        if key in prog.coded or key in prog.tagged:
            out.append(key)
            continue
        if n == 'SLUS_204.69' and not prog.refs[key]:
            continue        # en el ejecutable, sin referencias: restos (las tablas fijas están en los overlays)
        if len(t) <= 3:
            v = struct.unpack('<I', t.ljust(4, b'\0'))[0]
            if prog.elf[n].off(v) is not None or 0xA00000 <= v < 0xA80000:
                continue    # los bytes de un puntero, no texto
        calls = prog.calls(key)
        if calls and calls <= NOT_TEXT_CALLS:
            continue
        if visible(t, any(n == f and lo <= a < hi for f, lo, hi in CAPS_UI)):
            out.append(key)
    return sorted(out, key=lambda k: (FILES.index(k[0]), k[1]))


def export(files):
    prog = Program(files)
    lines = []
    for key in visible_keys(prog):
        n, a = key
        t = prog.strings[key]
        if key in prog.tagged:
            en = t[len(TAG):].decode('euc-jp')
        else:
            en = decode_coded(t, prog.sizes) if key in prog.coded else t.decode('euc-jp')
        item = {'key': f'exe/{n.split(".")[0]}#{a:06x}', 'en': en}
        if any(r[0] == 'inline' for r in prog.refs[key]) or (key in prog.coded and n == 'SLUS_204.69'
                                                               and not prog.refs[key]):
            # se copia en línea con su largo, o el escáner no ve quién la usa: no puede crecer
            item['max'] = len(t)
        elif not prog.movable(key):
            item['max'] = prog.slot(key)
        if key in prog.tagged and 'max' in item:
            item['max'] -= len(TAG)
        lines.append(item)
    return lines


def _patch_ref(data, ref, addr):
    kind = ref[0]
    d = data[ref[1]]
    if kind == 'word':
        struct.pack_into('<I', d, ref[2], addr)
    elif kind == 'pair':
        lui_off, lo_off = ref[2], ref[3]
        lo = struct.unpack_from('<I', d, lo_off)[0]
        if lo >> 26 == 0x0D:        # ori: la parte baja no lleva signo
            hi, low = addr >> 16, addr & 0xFFFF
        else:
            hi, low = ((addr + 0x8000) >> 16) & 0xFFFF, addr & 0xFFFF
        w = struct.unpack_from('<I', d, lui_off)[0]
        struct.pack_into('<I', d, lui_off, (w & 0xFFFF0000) | hi)
        struct.pack_into('<I', d, lo_off, (lo & 0xFFFF0000) | low)
    else:
        raise ValueError(ref)


def _add_segment(slus, vaddr, blob):
    """Agrega al ELF un segmento cargable con blob en vaddr."""
    out = bytearray(slus)
    phoff = struct.unpack_from('<I', out, 28)[0]
    phnum = struct.unpack_from('<H', out, 44)[0]
    at = phoff + phnum * 32
    first = min(struct.unpack_from('<I', out, phoff + i * 32 + 4)[0] for i in range(phnum))
    assert at + 32 <= first and not any(out[at:at + 32]), 'no hay lugar para otra cabecera de programa'
    off = (len(out) + 0xFFF) & ~0xFFF
    out += bytes(off - len(out)) + blob
    struct.pack_into('<8I', out, at, 1, off, vaddr, vaddr, len(blob), len(blob), 7, 0x1000)
    struct.pack_into('<H', out, 44, phnum + 1)
    return bytes(out)


def build(files, tr, encode, fix_font=True):
    """Archivos nuevos ({nombre: bytes}) con las traducciones de tr aplicadas.

    fix_font: las letras españolas de la fuente del combate (battlefont.py) y de
    los títulos (tagfont.py), en la zona nueva; no en la ida y vuelta."""
    prog = Program(files)
    data = prog.data
    blob = bytearray()
    errors = []
    for key in visible_keys(prog):
        n, a = key
        k = f'exe/{n.split(".")[0]}#{a:06x}'
        es = tr.get(k)
        if es is None:
            continue
        new = encode_coded(es, encode) if key in prog.coded else encode(es)
        if key in prog.tagged:
            new = TAG + new
        old = prog.strings[key]
        if new == old:
            continue
        off = prog.elf[n].off(a)
        if len(new) <= prog.slot(key):
            data[n][off:off + max(len(old), len(new)) + 1] = new + bytes(max(len(old), len(new)) + 1 - len(new))
        elif prog.movable(key):
            addr = RELOC + len(blob)
            blob += new + b'\0'
            blob += bytes(-len(blob) % 4)
            for ref in prog.refs[key]:
                _patch_ref(data, ref, addr)
        else:
            errors.append(f'{k}: {len(new)} bytes, caben {prog.slot(key)}')
    if fix_font:
        addr = RELOC + len(blob)
        blob += battlefont.table(files['OV01.OVL'], prog.elf['OV01.OVL'])
        blob += bytes(-len(blob) % 4)
        battlefont.patch(data['OV01.OVL'], prog.elf['OV01.OVL'], addr)
        slus = prog.elf['SLUS_204.69']
        more, patches = tagfont.build(RELOC + len(blob), files['SLUS_204.69'], slus)
        blob += more + bytes(-len(more) % 4)
        for at, word in patches:
            struct.pack_into('<I', data['SLUS_204.69'], slus.off(at), word)
    if RELOC + len(blob) > RELOC_END:
        errors.append(f'la zona nueva se pasa: {len(blob)} bytes')
    if errors:
        raise ValueError('No cabe:\n' + '\n'.join(errors))
    # la copia de OV02 dentro del ejecutable
    ov = prog.elf['OV02.OVL']
    (va, off, fs, fl), = ov.segs
    src = off + 0xA00000 - va
    a, o, size, _ = prog.elf['SLUS_204.69'].sections['ov02']
    data['SLUS_204.69'][o:o + size] = data['OV02.OVL'][src:src + size]
    out = {n: bytes(d) for n, d in data.items()}
    if blob:
        out['SLUS_204.69'] = _add_segment(out['SLUS_204.69'], RELOC, bytes(blob))
    return out
