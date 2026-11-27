# Reglas técnicas

Lo que el juego necesita para que el texto no se rompa. Cada regla tiene un número para citarla, y la mayoría la controla `loc.py check` (el chequeo va entre paréntesis). Salen de cómo está hecho el juego, del adaptador y de la sección 8 del encargo: una traducción nunca puede romper el archivo.

Plantilla del kit: los números quedan; lo de cada regla se completa con lo que muestre la prueba técnica de este juego (PLAN, fase 1). Lo que no aplique se borra.

## Cómo está hecho el juego

Lo que mostró la prueba técnica (fase 1). Las herramientas están en `tools/`; lo extraído y la ISO, en `../local/xenosaga-episode-i/` (fuera del repo).

- **Disco:** DVD de doble capa, USA (SLUS-20469). Cada capa tiene su propio ISO9660; la segunda empieza en un sector múltiplo de 16 y su descriptor de volumen está 16 sectores después; el de la primera capa declara como tamaño el inicio de la segunda más 16. También hay un puente UDF, que no se actualiza (PCSX2 y el juego leen ISO9660). `tools/iso.py` lee y reconstruye la ISO.
- **Contenedores:** tres grupos, `XENOSAGA.00`–`.02` (capa 1), `.10`–`.13` (capa 1) y `.20`–`.24` (capa 2). El primero de cada grupo es el índice y los demás, los datos, leídos como un solo archivo. Índice (`tools/xsarc.py`): un primer byte con el tamaño del índice en sectores; carpetas `0x80|L, nivel, nombre`; archivos `L (bit 0x40: comprimido), nombre, sector (3 bytes), tamaño (4 bytes)` y, si está comprimido, el tamaño sin comprimir (3 bytes). Las posiciones son en sectores desde el inicio del índice. Los grupos están llenos, sin un sector libre: un archivo que crece va al final del último contenedor de su grupo y se corrige su entrada en el índice; la ISO se reconstruye corriendo lo que sigue.
- **Guiones (`.evt`):** contenedores `FL00` de clases Java compiladas (versión 45.3; el juego tiene su propia máquina virtual). `FL00`: cabecera, carpetas (nombre, cantidad de archivos), archivos (nombre, offset, tamaño), datos alineados a 4 y la tabla de nombres al final (`tools/fl00.py`). En las clases, las cadenas UTF8 del constant pool llevan un NUL que cuenta en el largo. El texto visible son las String que el código guarda en arreglos (diálogos de campo, que recibe `Window.print(String[], int)`) o pasa a un método de mensaje (`Window.print`, `MSG`, `MSGW`, `_MSG`, `iMSG`, `sMSG`, `msg_print`, `Menu.addItem`). Las cadenas con kana, kanji o letras de ancho completo son depuración. Cambiar el largo de una cadena no rompe el bytecode (usa índices del pool). Hay 388 en `small/scene` (campo), 92 en `vda/scene` y 89 en `mpeg2/scene` (escenas). `tools/scripts.py`.
- **Correo y base de datos de la U.M.N.:** `sed/umn/NNNN.uml` (correos 0000–0999, base de datos 9000–9999) e índices `header.lst` y `dbheader.lst`. `tools/uml.py` explica el formato.
- **Fuente:** `font0.tex` y `font1.tex` (raíz del grupo 0): cabecera de 0x40, dos imágenes de 0x3C000 bytes (cada una se sube a la GS como PSMCT32 de 320×192, DBW 5, y se lee como PSMT4 de 640×768; los datos de cada píxel son dos fuentes de 2 bits, que la CLUT separa) y, desde 0x78040, la tabla de 256 extensiones (izquierda, derecha) de la fuente proporcional. La fuente kanji (celdas de 20×24, 32 por fila, 1024 por plano) sigue el orden JIS (`xglFontGetKanjiClutUV`, 0x218ab0). La fuente proporcional, la que usa el inglés, está en la imagen 2, plano alto, filas 22 a 29: 256 signos que **ya incluyen Latin-1** (á é í ó ú ñ ü, mayúsculas, ¡ ¿ « » — € ™...). `xglFontCheckProp` (0x21ab78) manda a ella las letras y números (0xA3xx, tabla en 0x490a70) y los códigos con primer byte ≥ 0xD0 (ver `tools/hooks.py`).
- **Ejecutable y overlays:** `SLUS_204.69` (ELF con símbolos) y `OV01`, `OV02`, `OV10`, `OV11`, `OV12.OVL` (ELF que `xglCdLoadOverlay` carga en 0xA00000 con `sceSifLoadElf`; la zona llega a 0xA80000, donde empieza la memoria del juego): menús, objetos, éteres, habilidades, el juego de cartas y la galería, unas 2 300 cadenas. El ejecutable trae una copia de OV02 (sección `ov02`). Las cadenas que crecen se mueven a un segmento nuevo del ejecutable en 0x9C0000 (el heap de crt0 termina en 0x9AD910 y nada apunta a esa zona; *por confirmar en el juego*) y se corrigen sus referencias (punteros, pares lui/addiu). Las que no se pueden mover (sin referencias: registros de largo fijo, como las cartas y la galería; usadas por gp; o con un lui compartido) llevan `max`. `tools/exe.py` y `tools/elfstr.py`.
- **Otros datos con texto:** `enemy/carddata/card.dat` (cartas), `enemy/robo/tanaka/CASINO.res`, `muobj/.../evtitem.dat` (objetos de evento), `endou/mapex.bin`, `tec/umn/umntxt.bin`, `endou/savemap.bin` (lugares del guardado), `think/thinkNNN.bin` (combate), `sed/umn/eventNN.txt`. *Pendiente.*
- **Adaptador** (`tools/adapter.py`): `export` escribe el original en el formato común; `import` arma la ISO traducida (`--pseudo`: pseudolocalización); `roundtrip` exporta, importa sin cambios y compara la ISO byte a byte (idéntica).

## Códigos y saltos

- **T-1** Los códigos (variables, etiquetas, colores, nombres insertados) quedan intactos y en el mismo orden que en el original. Los reconoce la lista `codes` de `loc.json`. (`codigos`)
  - Completar: qué hace cada código de este juego.
- **T-2** Saltos de línea: los fijos (`fixed_break` en `loc.json`) van exactamente donde están en el original, ni más ni menos. Los demás, si el adaptador parte los renglones, los pone el adaptador. (`saltos`)

## Espacio

- **T-3** La caja: ningún renglón puede pasar del ancho que permite el juego. Si el límite medido es el del original y no el de la pantalla, el aviso no obliga a recortar: se permiten abreviaturas reconocibles, pero nunca se quitan palabras ni se acorta de forma que se pierda el sentido. Si la forma completa no cabe, va completa y con su aviso, y se revisa en el juego. [IVA] (chequeo del proyecto, en `hooks`)
- **T-4** Los textos con largo máximo en bytes (`max` en el lote) no pueden pasarlo: es un límite duro. Completar: cuántos bytes ocupa cada letra en este juego. (`bytes`)

## Caracteres

- **T-5** Solo se usan caracteres que tiene la fuente del juego. Completar: si la fuente tiene las letras españolas (á é í ó ú ü ñ, sus mayúsculas, ¿ ¡) o hay que agregarlas, y qué comillas y apóstrofo tiene. (`caracteres`)

## Qué se traduce

- **T-6** Lo que no se traduce ni cuenta (restos sin localizar, textos de prueba) va en `excluded` de `loc.json`. Completar: qué es en este juego.
- **T-7** Solo se traducen los textos que ve el jugador. Los nombres internos (archivos, etiquetas) no se exportan y no se tocan.
- **T-8** Toda línea del lote se traduce completa: ninguna queda vacía, igual al original ni con frases del original (o de la versión de apoyo) mezcladas. (`vacia`, `sin_traducir`, `ingles_mezclado`, `japones_mezclado`)
