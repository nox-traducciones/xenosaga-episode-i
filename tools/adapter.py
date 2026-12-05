"""Adaptador de Xenosaga Episode I (PS2, USA) para el kit de traducción.

  adapter.py export          ISO original -> source de loc.json (formato común)
  adapter.py import [--out ISO] [--pseudo [--skip PREFIJO ...]]
                             translation/ -> ISO traducida (--skip: esas claves
                             quedan en inglés; para aislar un problema en la prueba)
  adapter.py roundtrip       exporta, importa sin cambios y compara la ISO byte a byte

Rutas (fuera del repo, REPO.md «Archivos»):
  ../local/xenosaga-episode-i/original.iso   la ISO USA (SLUS-20469)
  ../local/xenosaga-episode-i/build/         lo que genera el import
"""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(Path.home() / '.claude/loc-kit/tools'))

import iso as isomod    # noqa: E402
import scripts          # noqa: E402
import uml              # noqa: E402
import exe              # noqa: E402
import xsarc            # noqa: E402
import evtxt            # noqa: E402
import fixed            # noqa: E402
import mapex            # noqa: E402
import card             # noqa: E402
import think            # noqa: E402
import battlepack       # noqa: E402
import font             # noqa: E402
import tagfont          # noqa: E402

LOCAL = (ROOT / '../local/xenosaga-episode-i').resolve()
ORIGINAL = LOCAL / 'original.iso'
BUILD = LOCAL / 'build'
GROUPS = '012'


def config():
    return json.loads((ROOT / 'loc.json').read_text(encoding='utf-8'))


def source_path():
    return (ROOT / config()['source']).resolve()


def script_paths(group):
    return [e[0] for e in group.entries if e[0].endswith('.evt')]


def uml_paths(group):
    return [e[0] for e in group.entries if e[0].startswith('sed/umn/') and e[0].endswith('.uml')]


# archivos de datos sueltos: (patrón de la ruta, módulo con export_file/import_file)
DATA = [
    (re.compile(r'sed/umn/event\d+\.txt$'), evtxt),
]


def data_paths(group):
    out = [(e[0], mod) for e in group.entries for pat, mod in DATA if pat.search(e[0])]
    return out + [(e[0], mod) for e in group.entries for mod in (fixed, mapex, card, think) if mod.handles(e[0])]


def export_lines(iso):
    lines = []
    for n in GROUPS:
        g = xsarc.Group(iso, n)
        for path in script_paths(g):
            lines += scripts.export_file(path, g.file(path))
        for path in uml_paths(g):
            lines += uml.export_file(path, g.file(path))
        for path, mod in data_paths(g):
            lines += mod.export_file(path, g.file(path))
    lines += exe.export({n: iso.read(n) for n in exe.FILES})
    return lines


def export():
    iso = isomod.Iso(ORIGINAL)
    lines = export_lines(iso)
    keys = [x['key'] for x in lines]
    assert len(keys) == len(set(keys)), 'claves repetidas'
    out = source_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        for x in lines:
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
    print(f'{len(lines)} líneas -> {out}')


def encode(es, key=None):
    import hooks
    return hooks.encode(key, es)


def read_translation():
    os.chdir(ROOT)
    from lockit import corpus
    return corpus.translations()


# subtítulos de las escenas: hasta 3 renglones de unos 40 caracteres (prueba-4)
SUBTITLES = ('vda/scene/', 'mpeg2/scene/')
SUBTITLE_WIDTH = 40


def pseudo(lines, skip=()):
    """Pseudolocalización: cada texto termina con todas las letras españolas.

    Alarga el texto (para ver cortes y cajas) y muestra si la fuente dibuja
    bien los signos nuevos (T-5). El agregado es proporcional, un 40 % del
    largo (lo que suele crecer el español): con la muestra entera un rótulo
    corto se cuadruplica y no se sabe si el límite real alcanza. Los signos
    ya se probaron enteros en prueba-1 y prueba-2 (TECH.md).
    """
    import re
    sample = ' ¿Ñandú? ¡ÁÉÍÓÚÜ! «áéíóúü»'
    out = {}
    for x in lines:
        s = x['en']
        if x.get('note', '').startswith('nombre') or x['key'].startswith(tuple(skip)):
            out[x['key']] = s
            continue
        parts = re.split(r'(/\[[^\]]*\]|\{[0-9A-F]{2}(?::[0-9A-F]+)?\}|\n)', s)
        for i in range(0, len(parts), 2):
            if re.search('[A-Za-z]', parts[i]):
                n = max(3, round(len(parts[i]) * 0.4))
                if x['key'].startswith(SUBTITLES):
                    n = min(n, SUBTITLE_WIDTH - len(parts[i]))     # sin pasar el renglón (TECH.md)
                parts[i] += sample[:max(0, n)]
        es = ''.join(parts)
        if 'max' in x and len(encode(es, x['key'])) > x['max']:
            # no se puede mover: solo las vocales con tilde, si caben
            es = s.translate(str.maketrans('aeiou', 'áéíóú'))
            if len(encode(es, x['key'])) > x['max']:
                es = s
        out[x['key']] = es
    return out


def build(tr, out, fix_font=True):
    """fix_font: ordenar como font1 las vocales con tilde de font0 (font.py) y dar las letras
    españolas a las fuentes del combate y de los títulos (battlefont.py, tagfont.py);
    no en la ida y vuelta."""
    iso = isomod.Iso(ORIGINAL)
    changes = {}
    moved = 0
    for n in GROUPS:
        g = xsarc.Group(iso, n)
        files = {}
        for path in script_paths(g):
            data = g.file(path)
            new = scripts.import_file(path, data, tr, encode)
            if new != data:
                files[path] = new
        umls = {}
        for path in uml_paths(g):
            data = g.file(path)
            new = uml.import_file(path, data, tr, encode)
            umls[int(path[-8:-4])] = new
            if new != data:
                files[path] = new
        if fix_font and font.PATH in g.by_path:
            files[font.PATH] = font.patch(g.file(font.PATH))
        for path in tagfont.TEXTURES if fix_font else ():
            if path in g.by_path:
                files[path] = tagfont.patch_texture(g.file(path))
        thinks = []         # (original, traducido): sus copias en los paquetes de combate
        for path, mod in data_paths(g):
            data = g.file(path)
            new = mod.import_file(path, data, tr, encode)
            if new != data:
                files[path] = new
                if mod is think:
                    thinks.append((data, new))
        for path in (e[0] for e in g.entries if battlepack.handles(e[0])) if thinks else ():
            data = g.file(path)
            new = battlepack.import_file(data, thinks)
            if new != data:
                files[path] = new
        if any(p.endswith('.uml') for p in files):
            for lst in ('sed/umn/header.lst', 'sed/umn/dbheader.lst'):
                data = g.file(lst)
                new = uml.build_lst(data, umls)
                if new != data:
                    files[lst] = new
        if files:
            ch = g.changes(files)
            moved += sum(len(c.tail) for c in ch.values())
            changes.update(ch)
    files = {n: iso.read(n) for n in exe.FILES}
    built = exe.build(files, tr, encode, fix_font)
    g0 = xsarc.Group(iso, '0')
    _, starts = mapex.build(mapex.PATH, g0.file(mapex.PATH), tr, encode)
    built['SLUS_204.69'] = mapex.patch_slus(built['SLUS_204.69'], exe.Elf(files['SLUS_204.69']), starts)
    for n, data in built.items():
        if data != files[n]:
            changes[n] = isomod.Replace(data)
    out.parent.mkdir(parents=True, exist_ok=True)
    iso.write(out, changes)
    print(f'ISO -> {out} ({moved // 1024} KB movidos al final de su grupo)')


def sha1(path):
    h = hashlib.sha1()
    with open(path, 'rb') as f:
        while chunk := f.read(1 << 24):
            h.update(chunk)
    return h.hexdigest()


def roundtrip():
    iso = isomod.Iso(ORIGINAL)
    lines = export_lines(iso)
    tr = {x['key']: x['en'] for x in lines}
    out = BUILD / 'roundtrip.iso'
    build(tr, out, fix_font=False)
    a, b = sha1(ORIGINAL), sha1(out)
    print('original ', a)
    print('ida/vuelta', b)
    if a != b:
        sys.exit('La ida y vuelta NO es idéntica.')
    out.unlink()
    print('Ida y vuelta idéntica.')


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('export')
    p = sub.add_parser('import')
    p.add_argument('--out', default=str(BUILD / 'xenosaga-es.iso'))
    p.add_argument('--pseudo', action='store_true')
    p.add_argument('--skip', nargs='*', default=[])
    sub.add_parser('roundtrip')
    a = ap.parse_args()
    if a.cmd == 'export':
        export()
    elif a.cmd == 'roundtrip':
        roundtrip()
    else:
        if a.pseudo:
            tr = pseudo(export_lines(isomod.Iso(ORIGINAL)), a.skip)
        else:
            tr = read_translation()
        build(tr, Path(a.out))


if __name__ == '__main__':
    main()
