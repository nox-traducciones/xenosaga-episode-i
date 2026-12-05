# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí.

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] `think/` (orquestador, T-3): algunas etiquetas del original usan letras de ancho completo («Ｓ», «Ｅ», por ejemplo en «Mark of Hades» y «Shadow Rain»), y la traducción las pasó a letras normales. → ver que la alineación del combate no cambie. Por qué: se nota solo en pantalla.

- [ ] `think/think020#0294` y siguientes (traductor, E-42): «saved to memory» → «Guardado en memoria: {1E:XX}», con el icono al final. → ver qué muestra el icono. Por qué: sin verlo no se sabe a qué sustantivo acompaña.

- [ ] `sed/umn/0009`, `sed/umn/0006` (traductor, T-3): recuadros de menú rehechos (el de «Palabras clave», más ancho) y renglones largos, dentro del ancho de cada correo. → ver que se dibujen bien. Por qué: el ancho se comprobó fuera del juego.

- [ ] `vda/scene/SCE01001`, `vda/scene/SCE01002` (traductor, T-3): algunas frases se reparten en dos o más subtítulos, con el corte del original (por ejemplo SCE01001:1752/2477 y SCE01002:0618/0662). → ver cómo se leen en pantalla. Por qué: el orden del español puede no calzar con el corte.

- [ ] `exe/OV01`, `exe/SLUS_204` (técnico, fuente): ver en prueba-6, cuando toque pasar por un combate o un menú, que los comandos del combate y los títulos de los menús muestran bien las letras con tilde y la ñ (las de los títulos son nuevas, dibujadas para el juego; los títulos no tienen ¿ ¡ ? !, así que en la pseudo esos signos repiten la letra anterior). Por qué: el arreglo se comprobó fuera del juego.

- [ ] `enemy/carddata/card` (técnico, fuente): las cartas escriben «@» por la coma y «#» por el apóstrofo (el adaptador ya los cambia), y «$» parece forzar un renglón. No se vio en el juego si su fuente tiene las letras españolas ni si «$» es un salto. → mirarlo en Xeno Card cuando se llegue, con una ISO de prueba. Por qué: si la fuente no tiene tildes, pasa lo mismo que con el combate.

- [ ] Escenas, líneas sin hablante (lotes de escenas): el trato o el género se dedujo por el contexto y el japonés. → ver en el juego quién dice cada una y, si no coincide, corregir el trato. Claves: vda/scene/SCE01043:1260; SCE01044A:1115, 1140, 1164, 1169, 1189; SCE02008:0765, 1884, 1957, 2217, 2260; SCE02009:1984, 2002, 2224, 2447, 2532; SCE02012A:0343 (a quién le habla: «Así que tú eres...»); SCE02016:0643, 0655, 0657, 0658; SCE02029 (las que quedaron sin segunda persona); SCE02030:1949, 2204, 2361; SCE02040A:1926, 2012, 2013; SCE02047:0636 a 0649; mpeg2/scene/SCE02049:1729; SCE02050:0509 («¿Dices...?», MOMO diría «¿Dice...?»); SCE02056B (el monólogo); SCE03005:1718; SCE03013:1920; SCE03014:1694, 1792; SCE03021:1966; SCE03025; SCE03027:2517 (figura como de Nephilim, se tradujo como de Elly); SCE03041; SCE03051:2075. Por qué: el original no dice quién habla [DECISIONS 2026-12-01].
- [ ] `mpeg2/scene/SCE02050#SCE02050:0534` (delicadas): «está escrito en nuestro idioma». → ver qué texto muestra el letrero de la escena; si sale en inglés, volver a «en inglés». Por qué: depende de la imagen.

- [ ] Campo, líneas delicadas aprobadas que falta ver en pantalla: `ST1802:0961` (¿siempre se le habla a Jr.?); `ST0691:0563`, `ST1210:1090` y `1114`, `ST1211:0692` (si no se ven, a `excluded`, T-6); `ST2110:2321` (efecto de las sílabas); `ST2560:0363` y `0362` (el juego dibuja el espacio más ancho: ver si el segundo renglón se parte).

- [ ] Campo, posible relleno de desarrollo (T-6): ver si aparece en pantalla y, si no, pasarlo a `excluded`. `small/scene/`: ST0010:1040 y 1041; ST0060:1414 y 1411; ST0070:0649 y 0647; ST0120:0839 y 0840; ST0130:0621; ST0140:0747, 0834, 0692, 0837, 0790; ST0160:1223, 1346, 1569, 1179, 1572, 1568, 1342, 1343, 1506, 1439; ST0260:0199 y 0204; ST0261:0204; ST0269:0241; ST0380:0304; ST0510:0810; ST0849 (ST0840:0640 a 0665); ST1210:1000, 1342, 0954, 1314, 1098; ST1220:0919, 0918, 0920; ST2090:0463; ST2091:0436.
- [ ] Campo, ver en pantalla (`small/scene/`): quién habla en ST0020:0395 y 0399; qué precede a ST0240:0731 y qué llave nombra ST0350$People:0087 (género); el letrero «DRILL» de ST0160:1354 y 1570; qué signo dibuja `#93` en ST2040:0683.

## De los lotes

- [ ] `think/` (orquestador, G-): la letra «S» de las etiquetas («Hyper-rocket Launcher P/S», «E/B/S») no se sabe a qué tipo corresponde (la llevan los ataques que causan un estado: ¿«Special» o «Status»?). → mirarlo en el juego o en el tutorial del combate; si es la inicial de un tipo, adaptarla como las demás (DECISIONS 2026-12-01). Por qué: sin saberlo no se puede adaptar.

- [ ] `golden.jsonl` O-1 (set de oro, E-40): el caso exige «preocupada», pero el traductor evitó marcar el género («me preocupan todos») y es válido. → la próxima vez que se toque el set, dejar solo `no_debe: ["preocupado"]`. Por qué: cambiar el set obliga a aprobarlo y probarlo otra vez; la prueba oro-001 se aceptó así.

Lote interfaz-001, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `endou/mapex#desc.11` (delicadas, E-23, E-50): `"Confusion" against B, G types` → `«Confusión» contra tipos B y G`. Antes: «...tipos B, G». Por qué: las letras quedan, porque el glosario fija «Tipo Bio» y «Tipo Gnosis», con la misma inicial, y coinciden con los iconos del combate (`{1E:3A}`...). La coma sola entre las dos letras era un calco; «B y G» es lo natural. Conviene lo mismo en las 13 líneas de `exe/OV01` con «B, G types» y «B & G enemies». El estado «Confusion» no está en el glosario: «Confusión» va en la línea de «Anticonfusión». Alternativa: ««Confusión» contra tipos B, G», como el original, si se prefiere el formato de lista.
- [ ] `endou/mapex#desc.04` (delicadas, E-23, E-2): «□○○, △○○ 2x Tech Attack possible» → «□○○, △○○ Permite Técnica x2». Antes: «□○○, △○○ Posible Técnica x2», que se leía como «una Técnica posible». Por qué: en el tutorial de combate, las técnicas terminan en ○ (□□○, △△○), así que «□○○» parece encadenar dos. «Permite» empieza con verbo, como las demás descripciones («Reduce», «Aumenta», «Evita»), y «x2» sigue la notación del original y del glosario («Recuperación x2»). Los botones quedan delante y en el mismo orden, como en la lista de técnicas del tutorial. Alternativa: «□○○, △○○ Permite usar Técnica 2 veces», más explícita y en la línea de «1 vez por combate» del glosario.

Lote cartas-002, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] `enemy/carddata/card` (traductor, E-59): nombres de carta traducidos sin entrada en el glosario (Nave Santuario, Correo de Miyuki, Mary y Shelley —«&» pasó a «y»—, Abrirse paso por *Break Through*, Baja de guerra, Colectivo, Gnosificar, Una rata atrapada, ¡Qué débil!, entre otros); se dejaron sin traducir Gaignun, Testament, Kobold, Kirschwasser, Curry, Rhine Maiden, Wilhelm, Cherenkov, Tony y Pellegri. → revisar la lista en `translation/enemy/carddata/card.jsonl`, cartas 057 a 147, y pasar al glosario los que se aprueben. Por qué: el glosario no los cubre.
- [ ] `enemy/carddata/card` (traductor, corrector y revisor, E-59): la mayúscula dentro de los nombres de carta no es pareja: «Cráneo de Dragón» y «Crucero de la Federación», frente a «Hombre lagarto» y «Cañón de fase». Tampoco «Pérdidas» (fijada así en el glosario) frente a «la chatarra», «el mazo» y «la mano» en minúscula. → decidir si se escribe en mayúscula solo la primera palabra salvo los nombres propios. Por qué: no hay regla para la mayúscula en los nombres de carta ni en los nombres de las pilas.
- [ ] `enemy/carddata/card` (traductor): verbos de reglas sin glosario: *revive* → «reanima», *swap/trade* → «intercambia», *stack* → «acumular», *round* → «ronda», *withdraw from the field* → «retirarse del campo», *deploy* → «desplegar» (concuerda con «Fase de despliegue»). Los efectos usan *tú* en imperativo, como las cartas 000 a 056. → confirmar y pasar al glosario o a STYLE. Por qué: sin regla escrita.
- [ ] `enemy/carddata/card#058.efecto` (traductor, E-1): el inglés dice «removed from this hand», que parece una errata de *card*; se tradujo «de esta carta». Alternativa: «de esta mano», literal. Por qué: corregir el original no está cubierto.
- [ ] `enemy/carddata/card#092.efecto` (traductor, corrector): *hand attack cards* → «cartas de ataque de mano», que suena calcado. → ver en Xeno Card qué son. Por qué: no se sabe el término del juego.

Lote interfaz-002, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] `exe/`, `endou/` (traductor, E-): tratos. Menús, ayudas, objetos y mensajes de guardado tutean en imperativo; opciones y rótulos van en infinitivo; las descripciones de efectos, en tercera persona. → confirmar y pasar a STYLE. Por qué: sin regla escrita.
- [ ] `exe/SLUS_204#4c6c48`, `4c9380`, `4c9460` (revisor): descripciones de menú que mezclan imperativo e infinitivo. → unificar según el trato que se apruebe.
- [ ] `exe/SLUS_204`, `exe/OV01` (traductor, G-): términos sin glosario. *Set* «Asignar»; *Draw/Set* «Retirar/Colocar» (sentido de *Draw* dudoso, `4c6058`); *Unequip* «Quitar»; *Ether skill* «habilidad de Éter»; *evolve* «evolucionar»; *Slot range* «alcance de la casilla»; slot de la tarjeta «Ranura N de MEMORY CARD»; *Off/Default: On* «Desactivado/Predeterminado: Activado»; *AG/VX Series* «Serie AG/VX»; recuperación «Baja/Media/Alta/Máx.»; *Status Clear* «Cura estados...». → aprobar y pasar al glosario.
- [ ] `exe/SLUS_204` (traductor, T-3): abreviaturas por límite de bytes: «Datos rotos» (`4c48d8`), «No se guarda» (`4c48e8`), «：Busc. asig.» (`4c82de`, sentido dudoso), «Asig. Habilidad» (`4c99f8`), «Anular» (`4daa58`), «Result.» (`4db2f8`). → revisarlas al verlas en pantalla.
- [ ] `exe/OV01#a46c40` a `a48530` (traductor y revisor, E-59): nombres de técnicas, Éter y objetos de lenguaje común traducidos sin glosario; quedan como en el original Misty y Medica. «Éter DES Le/Fa/Ra» (`a47510`, `a47540`, `a47570`): sufijos sin identificar. «Cierre de moneda» (`a46e80`) podría aludir a una consigna de monedas. Confirmar los nombres sin traducir de `a47968` y `a47a38`. → revisar la lista y pasar al glosario lo aprobado.
- [ ] `enemy/robo/tanaka/CASINO#000c`, `0088`, `031c` y `muobj/mobj000/karakama/evtitem#069.desc` (traductor, G-): «Set de recuperación», «Set de escape y descanso», «Boceto de diseño secreto», «Datos de relleno». → confirmar.
- [ ] `exe/OV01#a48100`, `a48158` (revisor): «que queda KO» (glosario) se lee como presente o futuro y el original habla de alguien que ya está KO. → ver si el glosario admite «que está KO».
- [ ] `exe/SLUS_204#4c8cd0`, `4c8d40` (corrector): «choca con el alcance de la casilla» es forzado. Opción: «no es compatible con».
- [ ] `exe/SLUS_204#4cbf38`, `4cc870`, `4d7258`, `4da718`, `4da720` (traductor y revisor, T-6): parecen mensajes de depuración. → si no se ven en el juego, pasarlos a `excluded`.

Lote interfaz-002, para ver en pantalla:

- [ ] `exe/SLUS_204` (traductor, T-3): frases que el juego parece unir con nombres o números (`4c5a80`-`4c5bc0`, `4c6d80`-`4c6e00`, `4c75b0`-`4c7610`, `4c8b70`-`4c8bc8`), «ranura 1/2» tras `4da9f8` y `4daa00`, «Ordenar por » con `4c4e80`-`4c4ea8` y «La munición sola no se puede quitar.» (`4c6d28`). → ver orden y concordancia.
- [ ] `exe/OV01#a43ec0`, `a44028`, `a44058` (traductor): «Cambió a», «Obtiene», «Robó», sin saber qué las rodea.
- [ ] `CASINO#11f8` a `129c` (`#821`, `#822`) y `evtitem#071.desc` (`#62`): códigos dejados tal cual; ver qué dibujan.
- [ ] `enemy/robo/tanaka/CASINO#1900`, `1920` (editor, E-64): ver que los precios con punto de millar queden alineados.

Lote u-m-n-002, para ver en pantalla:

- [ ] `sed/umn/0010#002`, `#008`, `0024#002`, `0018#010`, `0020#012` (traductor): códigos `#47`, `#52`, `#49`, `#821`, `#822` dejados tal cual; ver qué dibujan.
- [ ] `sed/umn/0023#010`, `0024#012` (traductor): ver que se dibujen la ê y la à de «Prêt-à-porter» y el corte del nombre del torneo.

Lote u-m-n-003, para ver en pantalla:

- [ ] `sed/umn/0030`, `0041`, `0044#016`, `0047#014`, `0048#010` (traductor y revisor, T-3): tablas y cajas.
- [ ] `sed/umn/0028#010`: nombre propio partido con guion.
- [ ] `sed/umn/0042` (traductor): código `#48` en «PAC-MAN#48».

Lote u-m-n-004, para ver en pantalla:

- [ ] Recuadros y tablas: `0049`, `0053#014`, `0054#016`, `0055#016`, `0066#016`, `0069#010`, `0070#012`, `0072#010`, `0074#012`.
- [ ] Árboles de menú `0060#014`, `0066#022`; acertijo `0061#044` y `#046`; columna estrecha `0076#010`–`#014`.
- [ ] Párrafos que pueden crecer: `0059#012`, `0067`, `0075#010`. Códigos `#47` y `#49` (`0056`, `0075`) y la «ä» de `0077`.

Lote u-m-n-005, para ver en pantalla:

- [ ] Recuadros de título `0078#008`, `0079#008`, `0080#008`; rayas de los encabezados `▼` de `0078` y `0079`.
- [ ] Rótulos junto a imágenes: `0078#014`, `#022`, `#030`, `0079#008`, `#016`, `#024`, `0080#012`, `#018`, `#022`, `#034`. Comparar «R ARM», «R ALT» (`0078#008`, `#046`, `#048`) con el rótulo del juego.
- [ ] Párrafos que crecen en `0078`–`0080` y entradas largas `9004#007`, `9032#007`, `9061#013`, `9068`; título de 50 columnas `9109#001`; códigos de `9042#001` y `9043#001`.

Lote u-m-n-006, para ver en pantalla:

- [ ] Cita `9145#009`, título largo `9137#001`, «ê» y «é» en `9151` y `9152`, y los párrafos que crecen.

Lote u-m-n-007, para ver en pantalla:

- [ ] Código `#ad` en `9216#007`, «ä» en `9193#009`, título partido en `9179#007`, cita a 60 columnas `9227#009` y los párrafos que crecen.

Lote u-m-n-008, para ver en pantalla:

- [ ] Conversaciones `event01` a `event18` (renglones a unas 58 columnas; sobre todo `event01#32`, `event02#03`, `event06#06`, `event07#13`), párrafo `9239#007`, títulos con dígitos de ancho completo (`9238` a `9240`, `9243`, `9244`), signos sueltos `event07#04` y `#05`, botón en `event01#36` y anchos de `tec/umn/umntxt`.

U.M.N., lo que queda después de revisar las dudas:

- [ ] `sed/umn/9006#009`, `9077#005`: «n.º ##667/669» puede duplicar el signo de número. → verlo en pantalla y, si se duplica, quitar «n.º».
- [ ] `sed/umn/9140#001`, `9147#007`, `9156#011`, `9158#001`, `9200#007`, `9224#001`, `9224#005`, `9191#009`: citan frases del juego que no aparecen en los textos extraídos. → cotejar al oírlas o verlas en el juego.


Lote interfaz-003, decisiones del traductor sin regla (ya guardadas en `translation/`; claves de `exe/OV01` salvo indicación):

- [ ] `exe/OV02` (traductor y revisor, E-): las ayudas del menú de la U.M.N. van en imperativo con tú (`a11f58`-`a12000`, `a12488`, `a12eb0`, `a12ee0`); las acciones y opciones del correo, en infinitivo (`a12420`-`a12458`, `a12aa8`-`a12ac0`, `a123f8`); los efectos y ataques, en tercera persona. → decidir junto con el trato de interfaz-002.
- [ ] (traductor, E-59): sin entrada en el glosario: nombres de equipo (`a492a8`-`a4b750`), armas y munición (`a4a908`, `a4b800`-`a4c128`; «Armor» del A.G.W.S. → «Blindaje», *chaff box* → «Caja de señuelos»), técnicas (`a4c328`-`a4d1e0`) y enemigos (`a4d260`-`a4d978`). Los nombres propios y los modelos de arma quedan como en el original. → revisar y pasar al glosario lo aprobado.
- [ ] (traductor, T-3): formas cortas: «Reduce N% el daño de tipo L/R/H/F/Cort./Perf.», «Espada-20», «Daño-10», «Combate BC+1», «Pts.T +25», «Buscar índ.:» (`exe/OV02#a1073a`).
- [ ] (traductor, G-): siglas sin identificar, dejadas igual: AC, AE, UD, U/D, BG, EA%, S, DEFE+4, DEFF+4 y BC.
- [ ] (traductor, G-): «Focus … Atk» → «Foco en…» y «Engine Stop» → «Motor parado», pero el glosario tiene además «Concentra…» y «Motor detenido» para `think/`. → unificar o confirmar que son cosas distintas.
- [ ] `exe/OV10` (revisor y corrector, T-4): los rótulos de fase quedan mezclados: «Fase de robo», «de evento» y «de ajuste» enteras (caben), las demás con «F.». → confirmar o abreviar todas.
- [ ] `a4ce90`, `a47580` (revisor, G-3): *beam* es «rayos» en el glosario, que reserva «Rayo» para *Lightning*; `a47580` (interfaz-002) dice «Arma láser satelital». → decidir el término y unificar.
- [ ] `a49a48` (revisor y corrector): «la Barra de Impulso se llena 1/2» es ambiguo (hasta la mitad o a la mitad del ritmo). → ver en el juego.
- [ ] `a4b708` (revisor): «Guantes de la marina»: puede ser la Marina (en la U.M.N., *The Navy* es «La Armada») o el color. → decidir.
- [ ] `a49b40` (revisor, E-1): *Kobold Ring* parece errata del original por *Cobalt*; se siguió el original.
- [ ] `a4a908`, `a4cc40`, `a4d0b8`, `a4ce38`, `a4b620`, `a48f78` (traductor y corrector): sentido dudoso o forma rara («Antenas», bombas «x2», «chi gigante», «Varios estados en tipos…», «Guantes agujereados», «daño a EP»). → revisar al verlas.
- [ ] `exe/OV02#a113c8` (revisor, T-3): sin punto final por el límite de 31 bytes. → decidir si se reformula.
- [ ] `sed/umn/9171#011` (revisor, G-3): dice «simulador ambiental» y el glosario fija «Simulador de entornos». → corregir con los pendientes.

Lote interfaz-003, para ver en pantalla:

- [ ] `exe/OV02#a123e8`, `a123f8`, `a12488`, `a13220` (se unen con un nombre), `exe/OV10` (rótulos de fase) y `exe/OV01#a4a050`, `a4a3a8`, `a49ee8`, `a4b760`-`a4b7f0` (parecen entradas sin uso, posible T-6).

Lote interfaz-005 (extracción ampliada, ya guardada en `translation/`):

- [ ] `exe/OV02#a12268`, `a13028` (técnico, T-4): «Correo» (6 bytes) y «Menú» (5) en cadenas que el juego copia con largo fijo (caben 4); **la ISO no se puede armar** hasta resolverlo. Opciones: «Mail» y «Menu» (sin tilde), o dejar el inglés.
- [ ] `exe/SLUS_204#4c0650` (traductor, revisor y corrector, T-4): «Save clear data?» quedó «¿Guardar final?», ambiguo; «¿Guardar datos?» cabe justo pero pierde *clear*.
- [ ] (traductor, T-4): `4c4310` sin artículos («Inserta Memory Card (PS2) en ranura...»); `4ca4e0` «Obtienes %s.» sin los dos puntos de `4ca508`/`4ca530`; `4c80a0` « listo.».
- [ ] (traductor, G-, E-): sin regla: tipos de ataque «De mano», «Balístico», «Dispersión», «Autoguiado»; atributos «Humano», «Mec», «Arma», «Desconocido»; *Condition/Requirements* «Requisitos»; «Desarrollo de la partida»; «despliegue»/«retirada»; «Conservar / Cambiar»; *Set* «Aceptar»; «Historial», «Girar», «Acercar», «Alejar»; «error de búsqueda»; «PAUSA».
- [ ] `exe/OV10#a45cc0`, `a45df0` (traductor y revisor): «PLAYER 1/2» y «１P/２P TURN» en inglés, como si fueran rótulos gráficos. → confirmar en pantalla.
- [ ] `exe/OV10#a4f330` (corrector): «Si aceptas, elige carta» se lee raro.
- [ ] `exe/OV02#a114c8`, `OV10#a4f330`, `OV11#a0cc30`, `a0cdd0`, `a0db70` (revisor, sin regla): espacio final que el original no tiene.

Lote interfaz-005, para ver en pantalla:

- [ ] Frases que el juego une: `4c5ac8`/`4c5ae0` cierran con «?» y el trozo anterior no abre con «¿» (E-52); concordancia con lo insertado en `4c4278`, `4c42d0`, `4c5be0`, `4c74e0`, `4c7590`, `4c7630`, `4c80a0`, `4c8a90`, `4c96f8`, `4db128` (E-42). En `4c8a90` «XX» cambió de posición (igual que `4c8a80`): ver que el valor salga bien.
- [ ] Ayuda de Xeno Card (`exe/OV10`): `a43ef0` con renglones de 35 a 37 columnas; `a43db8` y `a450f8` con un renglón más; alineación de `a43db8`/`a43ef0`; que el punto no tape el icono del botón (`a45bd8`, `a461d0`, `a46368`, `a468d0`, `a47160`).

Lote interfaz-004, decisiones sin regla (ya guardadas en `translation/`; claves de `exe/OV10` salvo indicación):

- [ ] (traductor, E-): ayudas, descripciones de menú y mensajes en imperativo con tú; opciones y rótulos en infinitivo; mensajes de turno «１P puede...». → decidir junto con el trato de interfaz-002 y 003.
- [ ] (traductor, G-): sin glosario: «pila/zona de Pérdidas», «la chatarra», «zona de descarte», *draw* «robar», *open* «abrir», *neutralize* «anular», *deploy/set* «desplegar», «ATRAVESAR», «DERRIBO», «tapete», «rival», «control 2P», «Desconocido», «MODO DIFÍCIL»; en la galería (`exe/OV11`), «ilustración conceptual», «diseño», «muchos polígonos», «fundas». → aprobar y pasar al glosario.
- [ ] (traductor y corrector): la misma zona aparece como «zona de descarte», «zona de Pérdidas» y «pila de Pérdidas». → ver si el original también varía y unificar.
- [ ] (traductor, T-3): formas cortas por bytes: «U.M.N.» (`a4c938`), «¿Cargar?», «¿Salir?», «Guardado», «Crear mazo», «Giro aut.: sí», «¿Terminar fase?», «cartas vend. a», «arte conceptual» (`exe/OV11#a0d984`) y «desc.», «est.», «descon.», «selec.», «mat.» en `exe/OV12`.
- [ ] `a47818` (traductor, revisor y corrector): cita «Canción de la chica misteriosa», pero la carta 116 se llama «Canción» (el original difiere igual); «la carta bloqueada primero se activa» es ambiguo.
- [ ] `a4cdad`, `a4cdd5` (corrector, E-59): «1 Sobre de cartas #82x» conserva la mayúscula como nombre de objeto; en `a4cb50`–`a4cbe0` quedó en minúscula. → confirmar.
- [ ] `exe/OV12#a56820` (revisor, E-40): «No se pueden equipar juntos» sin saber el referente (si son armas, «juntas»). `a54028`, `a54038`: «atrás izquierda/derecha», sentido dudoso.
- [ ] `a494f5` (corrector): «¿Tirar esta carta?» frente a «descartar» en el resto. `a45788` deja «cost» como en la carta. → confirmar.
- [ ] `exe/OV12#a517d8`–`a589d8` (traductor, revisor y corrector, T-6, T-7): en buena parte parecen mensajes de depuración. → confirmar antes de importar si van en `excluded`.

Lote interfaz-004, para ver en pantalla:

- [ ] Páginas de ayuda a 32 columnas (`a44918` y `a44a88` con un renglón más), renglón «Automático» (`a428d8`, `a42930`, `a42990`), galería de `exe/OV11` (renglones de unos 50 caracteres; «？» en `a0c130`–`a0c190`), frases partidas entre cajas (`a491e5`/`a49205`, `a49485`/`a494a5`, `a49645`–`a496a5`, `a4dcfd`) y si los títulos en mayúsculas (`a47f00`–`a482d0`) dibujan ¿ y tildes.

Lote combate-002, líneas delicadas (solución provisional, ya guardada en `translation/`; las mismas frases de `think/think050` —`#0a6c`, `#0abc`, `#0b22`, `#0b6c`, `#0c02`— reciben el mismo texto como copias idénticas):

- [ ] `think/think089#05a0` (delicadas, E-23, E-20): `"I HATE ♂!"` → `«¡ODIO a los ♂!»`. Sin cambios. Por qué: el símbolo ♂ como palabra es un rasgo de Mintia que ya trae el japonés («♂はキライ！») y el inglés lo conservó. En español se lee igual («los machos»), así que dejarlo es el equivalente natural; el artículo «los» lo hace gramatical y marca el plural. «ODIO» va en mayúsculas como el original (E-56). La fuente ya lo dibuja, porque el inglés lo usa. Alternativa: «¡ODIO a los hombres!», sin el símbolo, si se prefiere que se lea sin esfuerzo.
- [ ] `think/think089#05f0` (delicadas, E-23, E-30): `"Didn't you hear me?! I HATE ♂!"` → `«¡¿No me oyeron?! ¡ODIO a los ♂!»`. Antes: «¡¿No me oíste?!...». Por qué: ♂, como en `#05a0`. En esta pelea, Mintia le habla al grupo de «ustedes» («que usan», «no pueden usarlas», de «あんたたち» en el japonés), y el plural sirve tanto si le reclama al grupo como si va por uno solo; el singular solo sirve en el segundo caso. Alternativa: «¡¿No me oíste?!», si en el juego se ve que se lo dice a un solo personaje.
- [ ] `think/think089#0656` (delicadas, E-23): `"Bibo!"` → `«¡Bibo!»`. Sin cambios. Por qué: el japonés solo dice «ビボ！！» y la palabra no aparece en ningún otro texto. Puede ser un nombre, porque la línea siguiente es una orden a alguien («¡Absórbele la vida...!»), o un grito sin significado. Si se adapta, se inventa un dato (E-23). Alternativa: ninguna que no agregue datos. Si en el juego resulta ser un nombre (aparece o actúa algo al decirlo), pasarlo al glosario sin traducir.
- [ ] `think/think089#06a0` (delicadas, E-23): `"Drain the life of this wretched ♂!"` → `«¡Absórbele la vida a ese miserable ♂!»`. Sin cambios. Por qué: ♂, como en `#05a0`; «miserable» sigue al inglés (el japonés trae un insulto tapado, «○○な»), y «absorber» va con «Absorción de EP» del glosario. El imperativo con tú supone que le ordena a uno solo (quizá a quien llama en `#0656`). Alternativa: «¡A absorberle la vida a ese miserable ♂!», que no dice a cuántos les ordena.
- [ ] `think/think089#0736` (delicadas, E-23): `" What a pathetic ♂!"` → `«¡Qué ♂ tan patético!»`. Sin cambios. Por qué: ♂, como en `#05a0`; «patético» concuerda en masculino con el símbolo (E-40). La comilla mal puesta del original (`\n" What`) quedó como en los demás mensajes (`\n «`), sin tocar el salto. Alternativa: «¡Qué hombre tan patético!», si se quita el símbolo en todas.

Lote combate-002, decisiones sin regla (ya guardadas en `translation/`; claves de `think/`):

- [ ] (traductor, E-): tutoriales con tú; en los gritos y órdenes, tú o plural según a quién parece hablar el personaje (`think000#17c6`-`#24c0`, `think011`, `think057`, `think089`).
- [ ] (traductor, G-): «Counter Boost» → «Impulso de contraataque», «Booster» → «propulsor», «Ether str down» → «Fue. etérica baja», «Stamina Down» → «Resistencia baja», «Poison atk» → «Atq. venenoso», «Instant KO (Rare)» → «KO instantáneo (raro)», «Special Points» → «Puntos especiales».
- [ ] (traductor, G-): nombres de ataques enemigos fuera del glosario, propuestos en este lote; quedan sin traducir *Aird*, *Gigapure*, R・BLADE, R・CANNON, F・GSHOT y F・MSHOT. → revisarlos antes de pasarlos al glosario.
- [ ] `think040#0ae4`, `#0b2c`, `#0b78`, `#0bb0` (revisor y corrector, E-2): sentido dudoso de «one move ago» (quedó «un movimiento antes») y de «consciousness». → verlo en el juego.
- [ ] `think003#014a` (corrector, E-50): los iconos quedan entre el verbo y el sustantivo, como en el original. → ver si se lee bien. No se movieron.
- [ ] `think042#0446`, `#052a`, `think006#026e`, `think059#03ac` (revisor, G-3): «Beam» en nombres de ataque pasó a «Láser»; para *beam weapon* DECISIONS fija «arma de rayos». → confirmar el término.
- [ ] `think000#219a`, `#21bc`, `#245a`, `think011#0706`, `#073a` (traductor y revisor, E-40): género sin datos del destinatario o del hablante.
- [ ] `think001#174a`, `#17a8` (revisor y corrector, E-59): «Golpes críticos» con mayúscula a media frase.
- [ ] (corrector, E-50): «Embestida campeona» (`think051#0238`), «Shion y Jr...» (`think040#0be6`), «Haaa... haaa...» (`think000#247e`), «los Éter» (`think001#0d22`).

Lote combate-002, para ver en pantalla:

- [ ] (traductor, T-3): etiquetas de ataque y avisos más anchos que el original, sobre todo `think021` y `think008`; alineación de la tabla de técnicas (`think001#0a72`).

Lote combate-003, decisiones sin regla (ya guardadas en `translation/`; claves de `think/`):

- [ ] (traductor, G-): sin glosario: *Dispell* → «[Disipar]» (`think000#2a8c`; la doble «l» parece errata del original), *Insanity Punch* → «Puñetazo demencial», *Gravity Punch* → «Puñetazo gravitatorio», *Psychowave* → «Psicoonda», *Extra* → «Extra». → revisar antes de pasarlos al glosario.
- [ ] `think039#06a6`, `#06d6`, `#0708`, `#0742` (traductor, revisor y corrector, E-2): la misma duda de «consciousness» que en `think040`. → verlo en el juego.

Lote combate-003, para ver en pantalla:

- [ ] `think039#077a` (traductor, T-3): aviso algo más ancho que el original.
