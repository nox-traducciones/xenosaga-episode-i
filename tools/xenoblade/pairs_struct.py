"""Empareja inglés, español y japonés cuando las tablas BDAT no traen nombre de archivo (Xenoblade X DE).

Agrupa las copias convertidas (una carpeta por archivo, con sus tablas .json) por su estructura: el
nombre de cada tabla y los valores que no son texto de cada fila, que son iguales en todos los idiomas.
Dentro de cada grupo reconoce el idioma de cada copia por la escritura y las palabras más comunes.

Uso: python3 -I pairs_struct.py JUEGO CARPETA_JSON SALIDA.jsonl
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairs  # noqa: E402

HASH = re.compile(r'^<[0-9A-Fa-f]{8}>$')


def text(v):
    return isinstance(v, str) and not HASH.match(v)


def read(folder):
    """(clave de estructura, {tabla: {id: {col: texto}}})"""
    key, tables = [], {}
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith('.json'):
            continue
        d = json.load(open(os.path.join(folder, fn), encoding='utf-8'))
        rows, sig = {}, []
        for r in d.get('rows', []):
            rid = r.get('$id')
            sig.append((rid, tuple(sorted((k, json.dumps(v)) for k, v in r.items() if not text(v)))))
            cols = {k: v for k, v in r.items() if text(v)}
            if cols:
                rows[rid] = cols
        key.append((fn, tuple(sig)))
        if rows:
            tables[fn[:-5]] = rows
    return hash(tuple(key)), tables


def lang(tables):
    s = ' '.join(v for rows in tables.values() for cols in rows.values() for v in cols.values())
    if re.search(r'[぀-ヿ]', s):
        return 'ja'
    if re.search(r'[가-힯]', s):
        return 'ko'
    if re.search(r'[一-鿿]', s):
        return 'zh'
    return pairs.lang(tables)


def main(game, src, out):
    groups = collections.defaultdict(list)
    for d in sorted(os.listdir(src)):
        k, t = read(os.path.join(src, d))
        if t:
            groups[k].append(t)
    n, stats = 0, collections.Counter()
    with open(out, 'w', encoding='utf-8') as g:
        for copies in groups.values():
            by = {}
            for t in copies:
                by.setdefault(lang(t), t)
            if 'en' not in by or 'es' not in by:
                stats['sin en/es'] += 1
                continue
            stats['grupos'] += 1
            for table, rows in by['en'].items():
                for rid, cols in rows.items():
                    for col, v in cols.items():
                        w = by['es'].get(table, {}).get(rid, {}).get(col)
                        if w and v.strip():
                            rec = {'game': game, 'file': '', 'table': table, 'id': rid, 'col': col, 'en': v, 'es': w}
                            j = by.get('ja', {}).get(table, {}).get(rid, {}).get(col)
                            if j:
                                rec['ja'] = j
                            g.write(json.dumps(rec, ensure_ascii=False) + '\n')
                            n += 1
    print(n, 'pares', dict(stats), len(groups), 'grupos en total')


if __name__ == '__main__':
    main(*sys.argv[1:4])
