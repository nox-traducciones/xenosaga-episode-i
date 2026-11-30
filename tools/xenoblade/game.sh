#!/bin/bash
# Uso: game.sh CARPETA_SALIDA RUTA.nsp
# Extrae el NSP, el NCA más grande (el del juego), su árbol y los paquetes .ard/.arh o los .bdat sueltos.
set -e
O="$1"; NSP="$2"
# nstool (github.com/jakcron/nstool) y las claves de la consola, fuera del repo
N=${NSTOOL:-$(dirname "$0")/../../../local/tools/nstool/nstool}; K=${PROD_KEYS:?falta PROD_KEYS (ruta de prod.keys)}
mkdir -p "$O/nsp"
$N -k $K -x / "$O/nsp" "$NSP" 2>&1 | grep -v WARNING || true
NCA=$(ls -S "$O"/nsp/*.nca | head -1)
TIK=$(ls "$O"/nsp/*.tik 2>/dev/null | head -1 || true)
OPT=""; [ -n "$TIK" ] && OPT="--tik $TIK"
$N -k $K $OPT --fstree "$NCA" 2>&1 | grep -v WARNING > "$O/tree.txt"
echo "árbol: $(wc -l < "$O/tree.txt") líneas"
grep -n -E '\.ar[dh]$|\.bdat$' "$O/tree.txt" | head -20
