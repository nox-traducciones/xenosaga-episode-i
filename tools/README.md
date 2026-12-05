# Herramientas

Lo que se programó para este juego: el adaptador del kit y lo propio. Lo que se corre a mano va con su comando.

| Script | Qué hace |
|---|---|
| `adapter.py` | Adaptador del kit. `python3 tools/adapter.py export` escribe el texto original en el formato común; `import [--pseudo] [--out ISO]` arma la ISO traducida (o pseudolocalizada); `roundtrip` comprueba que exportar e importar sin cambios da la ISO idéntica. |
| `release.py` | Paquete de una versión (parche `.xdelta`, instalador y LEEME): `python3 -I tools/release.py VERSIÓN ISO_ORIGINAL`. Las plantillas van en `release/`. |
| `iso.py` | Lee y reconstruye la ISO de doble capa. |
| `xsarc.py` | Índices y grupos de los contenedores `XENOSAGA.NN`. |
| `fl00.py`, `scripts.py` | Guiones de campo y escenas (clases Java dentro de contenedores `FL00`). |
| `uml.py` | Correo y base de datos de la U.M.N. |
| `evtxt.py` | Conversaciones de la U.M.N. (`sed/umn/eventNN.txt`). |
| `exe.py`, `elfstr.py` | Texto del ejecutable y de los overlays: cadenas, referencias y reubicación. |
| `fixed.py` | Archivos de registros fijos: lugares de guardado, complementos de la U.M.N., casino y objetos de evento. |
| `mapex.py` | Textos de las salas de los segmentos. |
| `card.py` | Cartas del juego de cartas. |
| `think.py` | Mensajes del combate (bytecode `think`). |
| `support.py` | Versión de apoyo (la japonesa): `python3 tools/support.py` escribe `support.jsonl` (ver `support` en `loc.json`). |
| `battlefont.py` | Letras españolas en la fuente del combate (tabla nueva de OV01). Lo aplica `import`. |
| `tagfont.py` | Letras españolas en la fuente de los títulos de los menús (letras dibujadas y sprites nuevos). Lo aplica `import`. |
| `hooks.py` | Ganchos del kit: codificación EUC-JP, letras españolas de la fuente y chequeos de espacio (T-3). |
| `gs.py` | Memoria de la GS, para leer la fuente. Solo para análisis. |
| `eedis.py`, `mips_base.py` | Desensamblador mínimo del EE. Solo para análisis: `python3 tools/eedis.py ARCHIVO DESDE HASTA`. |
