"""Versión de apoyo: la japonesa (SLPS-29002), solo para género, sujeto omitido y
trato (E-1, DECISIONS.md).

  support.py      ISO japonesa -> ../local/xenosaga-episode-i/support.jsonl ({key, ja})

Se arma para los guiones (campo y escenas) y las conversaciones de la U.M.N.,
donde están los diálogos. Los guiones de las dos versiones tienen el mismo
código: en cada clase, las cadenas de texto (con las japonesas, que en la USA
son depuración) salen en el mismo orden, así que la n-ésima de la USA es la
n-ésima de la japonesa. Una clase que no tiene la misma cantidad de cadenas en
las dos versiones se deja sin apoyo (se cuenta al final). Las conversaciones de
la U.M.N. se emparejan por número de <msg>, si las dos tienen los mismos.

La interfaz, el correo, el combate y las cartas no llevan apoyo: sus textos no
tienen trato ni personajes que hablen, o no se pueden emparejar línea a línea.

Rutas (fuera del repo): ../local/xenosaga-episode-i/ja/original.iso
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import iso as isomod    # noqa: E402
import xsarc            # noqa: E402
import scripts          # noqa: E402
import evtxt            # noqa: E402
from fl00 import FL00, JavaClass   # noqa: E402

LOCAL = (HERE / '../../local/xenosaga-episode-i').resolve()
USA = LOCAL / 'original.iso'
JA = LOCAL / 'ja' / 'original.iso'
OUT = LOCAL / 'support.jsonl'
GROUPS = '012'
EVTXT = re.compile(r'sed/umn/event\d+\.txt$')


def classes(data):
    return {c.split('/')[-1].rsplit('.', 1)[0]: JavaClass(d) for c, d in FL00(data).files()}


def units(texts):
    """Agrupa las cadenas de una conversación en mensajes: en los diálogos de
    campo, el japonés guarda cada renglón aparte y el que termina en salto sigue
    en la cadena siguiente; el inglés, casi siempre el mensaje entero.
    [(tipo, [índices], texto)]"""
    out = []
    for idx, s, _, kind, _ in texts:
        if out and out[-1][0] == kind == 'text' and out[-1][2].endswith('\n'):
            out[-1][1].append(idx)
            out[-1][2] += s
        else:
            out.append([kind, [idx], s])
    return out


def conversations(jc):
    """Las cadenas de una clase por método ({nombre: [conversación]}); cada
    conversación (un arreglo o una llamada) es una lista de cadenas, en orden."""
    out = {}
    for t in scripts.class_texts(jc, japanese=True, groups=True):
        m, name, n = t[4]
        out.setdefault(name, {}).setdefault(n, []).append(t)
    return {name: list(c.values()) for name, c in out.items()}


def _features(conv):
    text = ''.join(t[1] for t in conv if t[3] != 'label')
    plain = re.sub(r'/\[[^\]]*\]|\s', '', text)
    return (conv[0][3] == 'label', len(plain), bool(re.search('[?？]', text)),
            bool(re.search('[!！]', text)), not re.sub(r'[.…・ー\-]', '', plain))


def _score(fa, fb, ratio):
    if fa[0] != fb[0]:
        return -9.0
    s = 2.0 - abs(math.log(max(fa[1], 1) / max(fb[1], 1) / ratio))
    for x, y in zip(fa[2:], fb[2:]):
        s += 0.5 if x == y else -0.7
    return s


RATIO = 2.3
MIN_SCORE = 0.0


def align(a, b, ratio=RATIO, gap=-1.0):
    """Alineamiento de secuencias (Needleman-Wunsch) de las conversaciones de un
    método, cuando una versión tiene alguna de más: compara el largo (el inglés
    mide unas `ratio` veces el japonés) y si llevan ¿?, ¡! o son solo puntos
    suspensivos. Devuelve [(i, j)] de las que se emparejan."""
    fa, fb = [_features(c) for c in a], [_features(c) for c in b]
    n, m = len(a), len(b)
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = i * gap
    for j in range(1, m + 1):
        dp[0][j] = j * gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            dp[i][j] = max(dp[i - 1][j - 1] + _score(fa[i - 1], fb[j - 1], ratio),
                           dp[i - 1][j] + gap, dp[i][j - 1] + gap)
    out = []
    i, j = n, m
    while i and j:
        if dp[i][j] == dp[i - 1][j - 1] + _score(fa[i - 1], fb[j - 1], ratio):
            out.append((i - 1, j - 1))
            i, j = i - 1, j - 1
        elif dp[i][j] == dp[i - 1][j] + gap:
            i -= 1
        else:
            j -= 1
    return out[::-1]


def script_pairs(path, us, ja, stats):
    base = path.rsplit('.', 1)[0]
    ja_classes = classes(ja)
    for cname, jc in classes(us).items():
        keep = {idx for idx, *_ in scripts.class_texts(jc)}
        if not keep:
            continue
        jj = ja_classes.get(cname)
        b_all = conversations(jj) if jj else {}
        for mname, a in conversations(jc).items():
            b = b_all.get(mname, [])
            n_keep = sum(t[0] in keep for c in a for t in c)
            if not n_keep:
                continue
            # siempre se alinea: con la misma cantidad, las conversaciones pueden ir corridas
            # (una juntada y otra partida); las parejas que no se parecen quedan sin apoyo
            matched = [(a[i], b[j]) for i, j in align(a, b) if _score(_features(a[i]), _features(b[j]), RATIO) > MIN_SCORE]
            got = {t[0] for ca, _ in matched for t in ca}
            stats['líneas sin apoyo'] += sum(t[0] in keep and t[0] not in got for c in a for t in c)
            for ca, cb in matched:
                ua, ub = units(ca), units(cb)
                if len(ua) == len(ub) and all(x[0] == y[0] for x, y in zip(ua, ub)):
                    pairs = [(idxs, ja_text) for (_, idxs, _), (_, _, ja_text) in zip(ua, ub)]
                else:
                    # la localización juntó o partió mensajes: toda la conversación
                    whole = '\n'.join(u[2].rstrip('\n') for u in ub if u[0] != 'label')
                    pairs = [(idxs, whole) for _, idxs, _ in ua]
                    stats['líneas con la conversación entera'] += sum(i in keep for idxs, _ in pairs for i in idxs)
                for idxs, ja_text in pairs:
                    for idx in idxs:
                        if idx in keep:
                            yield f'{base}#{cname}:{idx:04d}', ja_text


def evtxt_pairs(path, us, ja, stats):
    a = evtxt.export_file(path, us)
    b = evtxt.export_file(path, ja)
    if len(a) != len(b):
        stats['líneas sin apoyo'] += len(a)
        return
    for x, y in zip(a, b):
        yield x['key'], y['en']


def build():
    us_iso, ja_iso = isomod.Iso(USA), isomod.Iso(JA)
    stats = {'líneas sin apoyo': 0, 'líneas con la conversación entera': 0}
    out = {}
    for n in GROUPS:
        gu, gj = xsarc.Group(us_iso, n), xsarc.Group(ja_iso, n)
        for path in scripts_paths(gu):
            if path not in gj.by_path:
                continue
            for k, v in script_pairs(path, gu.file(path), gj.file(path), stats):
                out.setdefault(k, v)
        for e in gu.entries:
            if EVTXT.search(e[0]) and e[0] in gj.by_path:
                out.update(evtxt_pairs(e[0], gu.file(e[0]), gj.file(e[0]), stats))
    with open(OUT, 'w', encoding='utf-8') as f:
        for k, v in out.items():
            f.write(json.dumps({'key': k, 'ja': v}, ensure_ascii=False) + '\n')
    print(f'{len(out)} líneas -> {OUT}')
    for k, v in stats.items():
        print(f'  {k}: {v}')


def scripts_paths(group):
    return [e[0] for e in group.entries if e[0].endswith('.evt')]


if __name__ == '__main__':
    build()
