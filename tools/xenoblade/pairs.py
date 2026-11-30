"""Empareja el texto en inglés y en español de las tablas BDAT de un Xenoblade (legacy: XC1 DE, XC2, X DE).

Entrada: la carpeta de ardscan.py (copias de cada *_ms.bdat, una por idioma, sin decir cuál).
Convierte cada copia con bdat-toolset, reconoce el idioma por las palabras más comunes y escribe
un JSONL con {game, file, table, id, col, en, es} por cada cadena con las dos versiones.

Uso: python3 -I pairs.py JUEGO(xc2de...) CARPETA_BDAT CARPETA_TRABAJO SALIDA.jsonl
"""
import collections
import json
import os
import re
import subprocess
import sys

# bdat-toolset (github.com/roccodev/bdat-rs), fuera del repo
BDAT = os.environ.get('BDAT_TOOLSET', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'local', 'tools', 'bdat', 'bdat-toolset'))
ORDER = ('fr', 'en', 'de', 'it', 'es')                           # XC2 (5 copias)
ORDERS = {5: ORDER, 9: ('zh', 'fr', 'en', 'de', 'it', 'ja', 'ko', 'es', 'tw')}  # XC3 (9 copias)
WORDS = {
    'en': {'the', 'and', 'of', 'to', 'you', 'is', 'with', 'for', 'your', 'this'},
    'es': {'el', 'la', 'de', 'que', 'y', 'los', 'las', 'con', 'para', 'del', 'por', 'una'},
    'fr': {'le', 'la', 'de', 'et', 'les', 'des', 'du', 'vous', 'est', 'une', 'pour'},
    'de': {'der', 'die', 'das', 'und', 'ist', 'zu', 'den', 'mit', 'ein', 'nicht', 'sie'},
    'it': {'il', 'di', 'che', 'e', 'la', 'per', 'un', 'del', 'non', 'della', 'con'},
}


def load(folder):
    """{tabla: {id: {col: texto}}} de una copia convertida."""
    out = {}
    for root, _, files in os.walk(folder):
        for fn in files:
            if not fn.endswith('.json'):
                continue
            d = json.load(open(os.path.join(root, fn), encoding='utf-8'))
            rows = {}
            for r in d.get('rows', []):
                cols = {k: v for k, v in r.items() if isinstance(v, str) and k != '$id'}
                if cols:
                    rows[r.get('$id')] = cols
            if rows:
                out[fn[:-5]] = rows
    return out


def lang(tables):
    c = collections.Counter()
    for rows in tables.values():
        for cols in rows.values():
            for v in cols.values():
                c.update(w for w in re.findall(r"[a-zà-ÿ]+", v.lower()))
    score = {k: sum(c[w] for w in ws) for k, ws in WORDS.items()}
    if re.search(r'[ñ¿¡]', ' '.join(v for rows in tables.values() for cols in rows.values() for v in cols.values())):
        score['es'] += 5
    best = max(score, key=score.get)
    return best if score[best] else None


DIRS = {'en': 'gb', 'es': 'sp', 'ja': 'jp'}


def main_dirs(game, src, work, out):
    """Tablas separadas por idioma en carpetas (gb, sp, jp): se emparejan por nombre de archivo."""
    n = 0
    with open(out, 'w', encoding='utf-8') as g:
        for fn in sorted(os.listdir(os.path.join(src, 'gb'))):
            if not fn.endswith('.bdat'):
                continue
            t = {}
            for lg, d in DIRS.items():
                path = os.path.join(src, d, fn)
                if not os.path.exists(path):
                    continue
                dst = os.path.join(work, d, fn)
                if not os.path.isdir(dst):
                    subprocess.run([BDAT, 'extract', '-g', game, '-f', 'json', '-u', '-s', '-o', dst, path],
                                   check=False, capture_output=True)
                t[lg] = load(dst)
            if 'es' not in t:
                continue
            for table, rows in t['en'].items():
                for rid, cols in rows.items():
                    for col, v in cols.items():
                        w = t['es'].get(table, {}).get(rid, {}).get(col)
                        if w and v.strip():
                            rec = {'game': game, 'file': fn, 'table': table, 'id': rid, 'col': col, 'en': v, 'es': w}
                            j = t.get('ja', {}).get(table, {}).get(rid, {}).get(col)
                            if j:
                                rec['ja'] = j
                            g.write(json.dumps(rec, ensure_ascii=False) + '\n')
                            n += 1
    print(n, 'pares')


def main(game, src, work, out):
    if os.path.isdir(os.path.join(src, 'gb')):
        return main_dirs(game, src, work, out)
    groups = collections.defaultdict(list)
    for fn in sorted(os.listdir(src)):
        groups[fn.split('_', 1)[1]].append(fn)
    # el texto va en los *_ms.bdat (XC2); si no hay ninguno (XC3), en todos
    if any(b.endswith('_ms.bdat') for b in groups):
        groups = {b: c for b, c in groups.items() if b.endswith('_ms.bdat')}
    n = 0
    stats = collections.Counter()
    with open(out, 'w', encoding='utf-8') as g:
        for base, copies in sorted(groups.items()):
            by_lang = {}
            for fn in copies:
                dst = os.path.join(work, fn)
                if not os.path.isdir(dst):
                    subprocess.run([BDAT, 'extract', '-g', game, '-f', 'json', '-u', '-s', '-o', dst,
                                    os.path.join(src, fn)], check=False, capture_output=True)
                t = load(dst)
                # con las cinco copias, el orden del paquete (fr, en, de, it, es); si no, el contenido
                order = ORDERS.get(len(copies))
                lg = order[copies.index(fn)] if order else lang(t)
                if lg and lg not in by_lang:
                    by_lang[lg] = t
            if 'en' not in by_lang or 'es' not in by_lang:
                stats['sin en/es'] += 1
                continue
            en, es = by_lang['en'], by_lang['es']
            for table, rows in en.items():
                for rid, cols in rows.items():
                    for col, v in cols.items():
                        w = es.get(table, {}).get(rid, {}).get(col)
                        if w and v.strip():
                            rec = {'game': game, 'file': base, 'table': table, 'id': rid, 'col': col, 'en': v, 'es': w}
                            j = by_lang.get('ja', {}).get(table, {}).get(rid, {}).get(col)
                            if j:
                                rec['ja'] = j
                            g.write(json.dumps(rec, ensure_ascii=False) + '\n')
                            n += 1
            stats['archivos'] += 1
    print(n, 'pares', dict(stats))


if __name__ == '__main__':
    main(*sys.argv[1:5])
