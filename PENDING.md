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

Lote u-m-n-002, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `sed/umn/0024#012` (delicadas, E-23, E-20): «I wanted to send you a photo of my last fight in the King of Iron Fist Tournament! It was no match...I was far too powerful and skilled for him!» → «¡Quería enviarte una foto de mi último combate en el Torneo del Rey del Puño de Hierro! No hubo competencia... ¡Mi poder y mi habilidad eran demasiado para él!». Por qué: es el torneo de Tekken (el correo lo firma Kazuya Mishima) y «Torneo del Rey del Puño de Hierro» es como suele citarse en español; coincide con el glosario («Iron Fist» → «Puño de Hierro»). El renglón se parte en «Rey del / Puño de Hierro», sin dejar «Hierro!» suelto; el original también parte nombres en color entre renglones. El aviso de `glosario` («King» → «King») es falso: aquí *King* es «rey», no el personaje. Alternativa: dejar el nombre en inglés, «King of Iron Fist Tournament», como nombre propio de otro juego (igual que «Mr. Driller»).

Lote u-m-n-002, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] `sed/umn/0010`, `0012`, `0017` a `0020`, `0025` (traductor, E-): tratos. De usted: publicidad firmada desde una empresa (aunque informal), correos de inversiones y el aviso de la Primera División de I+D. `0024#010` a `#018`: de tú. → confirmar.
- [ ] `sed/umn/0012` y otros (traductor, G-): «anomalías de estado», «insumos médicos», «medicamento para recuperar la salud», «fuerza mental», «empresa conjunta», «Aviso de inversión», «Dividendo», «Monto de inversión», «Grupo Comercial del U.M.N.» (el original dice *Group* solo en `0019#020`), «Centro de atención al cliente», «Dämmerung DRL (laboratorio de investigación de fármacos)», «Nueva Sendai», «botón Triángulo», «placa del EVS», «★ Complemento», «acelerador de partículas», «arma láser», «robots multiuso», «Prêt-à-porter». → aprobar y pasar al glosario.
- [ ] `sed/umn/0011#002` (traductor): «Here's a Sprinkle» → «Aquí tienes un Sprinkle». Si juega con el sentido común de *sprinkle*, se pierde.
- [ ] `translation/` (revisor y corrector, G-3): conviven «del U.M.N.» (nombres de departamentos y otros) y «de la U.M.N.» (la red). → confirmar el criterio y revisar los casos de fuera del lote.

Lote u-m-n-002, para ver en pantalla:

- [ ] `sed/umn/0010#002`, `#008`, `0024#002`, `0018#010`, `0020#012` (traductor): códigos `#47`, `#52`, `#49`, `#821`, `#822` dejados tal cual; ver qué dibujan.
- [ ] `sed/umn/0023#010`, `0024#012` (traductor): ver que se dibujen la ê y la à de «Prêt-à-porter» y el corte del nombre del torneo.

Lote u-m-n-003, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `sed/umn/0035#010` (delicadas, E-23, E-20, E-1): «I am a fan of Dr. Andreas, a mere lowbrow who has decided to invest in ACM.» → «Admiro al Dr. Andreas y, superficial como soy, decidí invertir en ACM.» Antes: «Soy admiradora del Dr. Andreas, una simple inculta que ha decidido invertir en ACM.» Por qué: es una de las tres respuestas de Shion a la oferta de inversión de `0034`, y cada una da su motivo; el de ACM es ser fan del doctor, y *a mere lowbrow* es ella burlándose de sí misma por invertir por eso. La versión japonesa lo confirma (E-1, sujeto): *ミーハーな私*, algo como «la fan superficial que soy». «Inculta» sonaba a insulto y, pegada al doctor, parecía describirlo a él; «superficial como soy» hace el mismo chiste, es claramente ella y no marca género. El japonés también explica quién es el doctor, pero el inglés no lo dice y no se agrega (E-3). Alternativa: «Soy admiradora del Dr. Andreas, una simple fanática que decidió invertir en ACM», más cerca de la forma del original.
- [ ] `sed/umn/0030#018` (delicadas, E-23, E-20): «mined planets are prone to being targets of yakuza» → «los planetas donde hay minas suelen ser blanco de la yakuza» (sin cambios). Por qué: *yakuza* se usa en español igual que en inglés y se entiende en toda América, así que la referencia funciona sin adaptarla; el mundo del juego ya tiene nombres de raíz japonesa (Sugiyama Securities, New Sendai), y la versión japonesa también dice *ヤクザ*. Alternativa: «suelen ser blanco de las mafias», un término general sin el matiz japonés (en el japonés, *ヤクザ* va junto a «asaltantes armados», que el inglés no trae y no se agrega).

Lote u-m-n-003, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] `sed/umn/0025` a `0048` (traductor, E-): tratos. De usted: correos de inversiones y dividendos (`0025`, `0034`, `0038`-`0040`, `0045`-`0047`), avisos de Vector N.S.S. (`0029`), informe de la IA (`0030#022`), publicidad (`0042`) y avisos de I+D (`0043`, `0044`, `0048`). Las respuestas del remitente van en primera persona, con asuntos en futuro (`0026`-`0028`, `0035`-`0037`). → confirmar.
- [ ] `sed/umn/0029`-`0048` (traductor y revisor, G-): términos sin glosario. «IA Extraordinaria», «satélite generador de energía» (en la tabla, «Satélite gen. de energía LS13»), *Site* → «Zona» en el rótulo, «impulsores de masa», «naves Battle Free Gate», «acorazados espaciales», «concentrador del muelle», «placa EC», «Artículos de la Federación Galáctica», «planeta gaseoso Zol», «carguero (espacial)», «guardián», *I.T.* → «TI», «Grupo de Investigación de Computación Dispersa» (¿o «distribuida»?), «Universidad Dobson», «middleware», «mainframe», «OEM», «matriz» (*array*), «A quien corresponda:», «Permiso para usar Técnica», «Feria Encephareaks», «Nuevo mapa añadido»; quedan en inglés «Chemical Union Distribution Center», «R・DRILL» y «F・BSHOT». → aprobar y pasar al glosario.
- [ ] `sed/umn/0038#012` (revisor): *munitions appropriations* es ambiguo («partidas de armamento destinadas al acelerador» o destinar el acelerador a uso armamentístico). → confirmar la lectura.

Lote u-m-n-003, para ver en pantalla:

- [ ] `sed/umn/0030`, `0041`, `0044#016`, `0047#014`, `0048#010` (traductor y revisor, T-3): tablas y cajas.
- [ ] `sed/umn/0030#014` (corrector): paréntesis que abre en ancho normal y cierra en ancho completo, como en el original; `0028#010`, nombre propio partido con guion.
- [ ] `sed/umn/0042` (traductor): código `#48` en «PAC-MAN#48».

Lote u-m-n-004, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `sed/umn/0061#044` (delicadas, E-23, E-20, T-1): «There are @<no prison cells.@>» → «{0C:808040}@<No hay celdas de prisión.@>». Antes: «No hay {0C:808040}@<celdas de prisión.@>». Por qué: en el acertijo, lo que va entre `@( @)` y `@< @>` sale codificado y hay que descifrarlo; en el original, la negación (*no*) va dentro del código y a la vista solo queda *There are*. Con «No hay» afuera, esa pista se leía sin descifrarla. En español la negación va delante del verbo, así que «No hay» entra entero en el código; los colores quedan en el mismo orden (T-1) y la viñeta empieza con texto codificado, como las del puente y el casino. Las otras pistas ya ocultan lo mismo que el original: «Hay una» deja ver el género de «fuente», como el *a* del inglés deja ver que la palabra empieza con consonante. Alternativa: dejar «No hay» a la vista, como estaba, si se prefiere que cada viñeta tenga una parte legible (la pista pierde lo que había que descifrar).
- [ ] `sed/umn/0061#046` (delicadas, E-23, G-3): «Possible Answers: (1) U-TIC Battleship (2) Durandal (3) Pleroma» → «Respuestas posibles: (1) Acorazado U-TIC (2) Durandal (3) Pleroma» (sin cambios). Por qué: los nombres son los del glosario y los mismos de los asuntos de los correos de respuesta (`0063`, `0064` y `0065`), así que cada opción se reconoce al responder. Alternativa: «Opciones:», más corto.
- [ ] `sed/umn/0061#002` (delicadas, E-23, E-3): «Nishikigi Flower» → «Flor de nishikigi» (sin cambios). Por qué: el nishikigi es un arbusto japonés (*Euonymus alatus*); el inglés dejó el nombre japonés sin explicarlo, como un asunto enigmático, y el español hace lo mismo. En Japón las flores tienen un significado (*hanakotoba*) y el asunto quizá alude al de esta, pero el original no lo dice y no se agrega. Va en minúscula, como «flor de cerezo». Alternativa: «Flor de evónimo», el nombre del género en español, menos exótico e igual de poco conocido.
- [ ] `sed/umn/0075#014` (delicadas, E-23, E-20): «"Transcending history and the world, a tale of souls and swords, eternally retold."» → «Más allá de la historia y del mundo, un relato de almas y espadas que se vuelve a contar eternamente». Antes: «...un relato de almas y espadas, contado eternamente». Por qué: es el lema de la serie SoulCalibur, citado en un anuncio que solo está en la versión estadounidense (el correo japonés con ese número es otro). *Retold* dice que el relato se cuenta otra vez, una y otra vez; «contado eternamente» perdía esa vuelta. «Historia» queda porque el anuncio empieza con «escenario de la historia». Si la serie tiene una versión oficial del lema en español, convendría usarla (no se pudo comprobar). Alternativa: «Trascendiendo la historia y el mundo, un relato de almas y espadas eternamente contado», más cerca de la forma del original.
- [ ] `sed/umn/0077#014` (delicadas, E-23, E-20, G-3): «FNM...Faith No Man, or a man without faith.» → «FNM... Faith No Man, o un hombre sin fe.» (sin cambios). Por qué: las siglas quedan (glosario: FNM), así que el desarrollo tiene que empezar con F, N y M, y uno en español sonaría forzado. Queda el inglés, que quizá además juega con el nombre de la banda Faith No More, y el original ya trae su traducción («a man without faith»). La «o» es explicativa, como el *or* del original. Alternativa: «FNM... Faith No Man, es decir, un hombre sin fe», por si la «o» se lee como si fueran dos nombres.

### Lote u-m-n-004 (2026-12-04)

- [ ] `sed/umn/0058#010` (reviewer, sin regla): «{0C:808080}Sin embargo, no encontramos ningún rastro del
  intruso en el {0C:782A2A}satélite generador de energía
  13{0C:808080} de Light Spindle. {0C:545448}Las tomas de conexión
  de cables del exterior del satélite estaban
  tan impecables como cuando se construyó, sin
  un solo rasguño.» → «  {0C:808080}Sin embargo, no encontramos ningún rastro
  del intruso en el {0C:782A2A}satélite generador de
  energía 13{0C:808080} de Light Spindle. {0C:545448}Las tomas
  de conexión de cables del exterior del
  satélite estaban tan impecables como cuando
  se construyó, sin un solo rasguño.». El primer renglón perdió los dos espacios de sangría del original, que la nota de la línea pide conservar; ninguna regla numerada cubre la sangría.
- [ ] `sed/umn/0077#024` (reviewer, E-40): el alias fijado en el glosario va en masculino en esa línea; decidir si cambia de género o se deja (afecta también las firmas).
- [ ] `sed/umn/0061#032` (corrector, C-8, no aplicado): paréntesis que abre en ancho completo y cierra en normal, como en el original; decidir si se unifica.

Lote u-m-n-004, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] De usted: remitentes de `0049`, `0053`–`0055`, `0057`–`0060`, `0066`, `0069`–`0074`; remitente «FNM» en `0068` y `0077` (el más dudoso, sin precedente).
- [ ] De tú: remitente de `0061` y `0067`, respuestas de `0063` (y copias), `0071` (según DECISIONS) y remitente de `0076`. `0056` no se dirige a nadie; `0075#010` saluda en plural.
- [ ] Género marcado sin ficha ni apoyo: `0061#010`, `0067#012`, `0068#022`.
- [ ] Términos de tecnología: «IA mejorada», «AG coevolutivo», «doble de IA», «nanomáquina interna», «biofiltración», «nanoensamblador», «nanorreactor», «biorreactor», «nanoterapia», «mainframe».
- [ ] Armas e inversión: «subarma», «rayo sensor», «armas de rayos» (en `0044` quedó «arma láser»: unificar), «empaquetado de partículas con carga eléctrica», «planta satelital», «Inversión: manufactura».
- [ ] Nombres y rótulos: «Alianza Abierta de la U.M.N.», «Rebelión de Panspelmia», «Centro de Control», «Monto del dividendo», «Información extra sobre el…», «Tarea / Pista / Respuestas posibles», «Juego de disparos aéreos en 3D», «Complemento descifrador» (`0061#040`).
- [ ] Sin traducir: F・SCYTHE, F・RSHOT, F・BSHOT y las demás técnicas, «shatteredskies», nombres de empresas.
- [ ] `0048#012`: el original dice «Industies»; se escribió «Industries».

Lote u-m-n-004, para ver en pantalla:

- [ ] Recuadros y tablas: `0049`, `0053#014`, `0054#016`, `0055#016`, `0066#016`, `0069#010`, `0070#012`, `0072#010`, `0074#012`.
- [ ] Árboles de menú `0060#014`, `0066#022`; acertijo `0061#044` y `#046`; columna estrecha `0076#010`–`#014`.
- [ ] Párrafos que pueden crecer: `0059#012`, `0067`, `0075#010`. Códigos `#47` y `#49` (`0056`, `0075`) y la «ä» de `0077`.

Lote u-m-n-005, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `sed/umn/9063#005` (delicadas, E-23, E-3): «Short for "Especial Theory of Rudimentary."» → «Abreviatura de «Especial Theory of Rudimentary» (teoría especial de lo rudimentario).» Antes: «Abreviatura de «Especial Theory of Rudimentary».» Por qué: es un acrónimo inventado en inglés (É-T-eR), y también va en inglés en la versión japonesa, así que se deja; se le agrega la traducción entre paréntesis, como en las otras siglas de la base de datos (`9004` A.G.W.S., `9049` D.S.S.S., `9053` ECM), para que se entienda lo que el lector inglés lee de corrido. No es un dato nuevo: es la traducción de las mismas palabras. «Especial» queda como en el original, aunque no es inglés. Un acrónimo en español que formara «ÉTER» (por ejemplo, «Estudio Teórico Especial de lo Rudimentario») cambiaría el contenido y no se propone. Alternativa: sin la traducción, como estaba, igual que el desarrollo de KOS-MOS en `9108#011`.
- [ ] `sed/umn/9064#005` (delicadas, E-23, E-11): «Verily, verily, I say unto you, Except a corn of wheat fall into the ground and die, it abideth alone: but if it die, it bringeth forth much fruit. (John 12:24)» → «De cierto, de cierto les digo que si el grano de trigo no cae en la tierra y muere, queda solo; pero si muere, lleva mucho fruto. (Juan 12:24)» (sin cambios). Por qué: el original cita la versión King James, la Biblia clásica en inglés; el equivalente es la Reina-Valera 1960, la más conocida en América, que dice «os digo, que si...». Se cambió solo «os» por «les» (E-11) y se quitó la coma antigua delante de «que»; el resto es el texto de la Reina-Valera, con su tono solemne. Hay versiones recientes que también usan «les digo», pero no se pudo cotejar el texto exacto. Alternativa: «De cierto, de cierto os digo que...», la cita textual, si se acepta una excepción a E-11 para las citas de textos conocidos (hoy no hay regla).
- [ ] `sed/umn/9064#001` (delicadas, E-23): «Except a corn of wheat fall into the ground...» → «Si el grano de trigo no cae en la tierra...» (sin cambios). Por qué: es el comienzo de la misma cita de `9064#005`, con las mismas palabras, así que el título y la cita se reconocen como una sola. Alternativa: «Si el grano de trigo no muere...», más breve, pero ya no repite el comienzo de la cita.
- [ ] `sed/umn/9075#001` (delicadas, E-23, E-20): «Frailty, thy name...» → «Fragilidad, tu nombre...» (sin cambios). Por qué: es la frase de *Hamlet* («Frailty, thy name is woman!»), que en español circula como «Fragilidad, tu nombre es mujer»; el título la corta en el mismo punto que el original. Alternativa: «Flaqueza, tu nombre...», la palabra de algunas traducciones de la obra, menos conocida como cita.
- [ ] `sed/umn/9085#007` (delicadas, E-23, E-20): «[Is] not the whole land before thee? separate thyself, I pray thee, from me: if [thou wilt take] the left hand, then I will go to the right; or if [thou depart] to the right hand, then I will go to the left. (Genesis 13:9)» → «¿No está toda la tierra delante de ti? Yo te ruego que te apartes de mí. Si fueres a la mano izquierda, yo iré a la derecha; y si tú a la derecha, yo iré a la izquierda. (Génesis 13:9)». Antes: «...Si te vas a la izquierda, yo iré a la derecha; y si tú te vas a la derecha, yo iré a la izquierda.» Por qué: el original cita palabra por palabra la versión King James, con su lenguaje antiguo (*thee*, *thou wilt*); la versión anterior tomaba la primera mitad de la Reina-Valera 1960 y modernizaba la segunda, así que no era ninguna de las dos cosas. Ahora es el versículo de la Reina-Valera, la misma Biblia que `9064#005`, y el «fueres» antiguo hace lo mismo que el *thou wilt* del inglés. Los corchetes del original marcan las palabras que agregaron los traductores de la King James; en español no significan nada y se quitan. Está citado de memoria: conviene cotejarlo con una Reina-Valera 1960. Todos los renglones caben en 59 columnas. Alternativa: la versión anterior, modernizada, si se prefiere evitar el futuro de subjuntivo.
- [ ] `sed/umn/9097#005` (delicadas, E-23, E-58): «"It was very dark, and the wind howled horribly around her..."» → ««Estaba muy oscuro, y el viento aullaba horriblemente a su alrededor...».» (sin cambios). Por qué: es una frase del primer capítulo de *El maravilloso mago de Oz* (el ciclón); el libro no tiene una traducción al español de referencia, así que se traduce del original con el mismo tono. La coma delante de «y» sigue al original y separa dos oraciones con sujetos distintos; el punto tras las comillas sigue E-58, como en `9040#007` y `9047#009`. Alternativa: ««Estaba muy oscuro y el viento aullaba espantosamente a su alrededor...».», sin la coma (y entonces también sin ella en el título, `9097#001`).
- [ ] `sed/umn/9097#001` (delicadas, E-23): «It was very dark, and the wind...» → «Estaba muy oscuro, y el viento...» (sin cambios). Por qué: corta la cita de `9097#005` en el mismo punto que el original y con las mismas palabras. Alternativa: «Estaba muy oscuro y el viento...», si se quita la coma en la cita.

Lote u-m-n-005, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] Trato: `0077` de usted, como el resto del correo; tutoriales `0078`–`0080` de tú; base de datos `9000`–`9120` en tercera persona (`9093#005` se dirige al lector de tú).
- [ ] Equipo: «posición de equipo», «casilla», «subarma», «Armadura / Casco / Auxiliar», «casco» (*headgear*), «pile bunkers», «Puntos de Ataque», «un turno sí y otro no», «※ Nota», «※ Aclaración»; comandos «Equipar» y «Piloto».
- [ ] Sin traducir: TECH, SPEED, WAIT, LW, HI, DPOW, R ARM y demás rótulos de posición; «Kindling»; palabras extranjeras que el original explica (`9063#009`, `9112#009` y otras).
- [ ] Fichas de la base de datos: «NACIMIENTO / EDAD / se desconoce»; títulos con mayúscula inicial.
- [ ] Mundo: «unidad central madre», «estado autónomo», «dominio imaginario», «columna / tecnología de transferencia», «Generador de Transmisión», «warp», «warp-in», «warp-out», «Terminal Auto-Tech».
- [ ] Instituciones y cargos: «Quinta Jerusalén», «Carta Federal de Emergencia», «Ley de Poderes de Emergencia de la Federación», «Subcomité de Encuentros Cercanos», «Comando de Operaciones Especiales», «Infantería de Marina», «contraalmirante», «jefe / subjefe de ingeniería», «director del Comité Ejecutivo».
- [ ] Entradas: «Sujeción», «Partición de celdas», «Protocolo ficticio», «Protección de doble fase», «Aproximación directa», «Interenlace», «Difusión de la identidad», «Código de anulación de emergencia», «Variante del Reciclaje de Vida», «Meca», «Instalado de fábrica».
- [ ] Obras: «La Eva futura», «El maravilloso mago de Oz», «Psicología y alquimia».
- [ ] `9101#009`: «Gaignun Sr.» puede leerse como «señor». `9077#011`: errata del original en un nombre, escrita corregida.

Lote u-m-n-005, dudas del revisor y del corrector (sin hallazgo):

- [ ] `9051#007`: «alimentación externa» puede ser entrada de datos y no energía.
- [ ] `9054#011`: «la convierte» sin antecedente femenino a la vista (el glosario fija «el Elsa»).
- [ ] `9040#007`: «un aficionado» marca un género que el original no marca (E-40).
- [ ] `9006#009`, `9077#005`: «n.º ##667/669» puede duplicar el signo de número en pantalla.
- [ ] `9043`: «DIG-#91» y «Dig-#91». `9035#005`: «un PDA» o «una PDA». `9063#002`: «Especial» en la expansión de la sigla.
- [ ] `0078#018`–`#038`: «casillas que se pueden equipar» / «que puedes equipar».

Lote u-m-n-005, para ver en pantalla:

- [ ] Recuadros de título `0078#008`, `0079#008`, `0080#008`; rayas de los encabezados `▼` de `0078` y `0079`.
- [ ] Rótulos junto a imágenes: `0078#014`, `#022`, `#030`, `0079#008`, `#016`, `#024`, `0080#012`, `#018`, `#022`, `#034`. Comparar «R ARM», «R ALT» (`0078#008`, `#046`, `#048`) con el rótulo del juego.
- [ ] Párrafos que crecen en `0078`–`0080` y entradas largas `9004#007`, `9032#007`, `9061#013`, `9068`; título de 50 columnas `9109#001`; códigos de `9042#001` y `9043#001`.

Lote u-m-n-006, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `sed/umn/9128#005` (delicadas, E-23, E-3, E-2): «From Grimm's Marienkind (Mary's Child), a story about a girl who received from the Virgin Mary, the keys to the 13 doors in heaven.» → «De Marienkind (La hija de María), de los hermanos Grimm, un cuento sobre una niña que recibió de la Virgen María las llaves de las 13 puertas del cielo.» Antes: «De Marienkind (La hija de la Virgen María), de los Grimm, un cuento...». Por qué: el paréntesis del original no cita un título publicado, sino que traduce el alemán (*Mary's Child*). «La hija de María» hace lo mismo sin agregar «Virgen», que el original no pone ahí, y así no se repite «la Virgen María» dos veces en la misma frase. «La hija de la Virgen María» puede ser el título de alguna edición en español, pero estaba citado de memoria y no se pudo cotejar. «Los hermanos Grimm» es como se los nombra en español; «de los Grimm» sonaba recortado. La forma «De X, de autor» sigue a `9075#005` («De Hamlet, de Shakespeare»). Los renglones caben en 56 columnas. El aviso de `glosario` («Mary» → «Mary») es falso: aquí es la Virgen, no el personaje. Alternativa: «Marienkind (La hija de la Virgen María)», si se confirma que es el título con que se conoce el cuento en español; entonces, en el cuerpo, «recibió de la Virgen las llaves», para no repetir.
- [ ] `sed/umn/9145#009` (delicadas, E-23, E-20, G-3): «The Nephilim were on the earth in those days, and also afterward, when the sons of God came in to the daughters of men, and they bore {children} to them. Those were the mighty men who {were} of old, men of renown. (Genesis 6:4)» → «Los Nephilim estaban en la tierra en aquellos días, y también después, cuando los hijos de Dios se llegaron a las hijas de los hombres, y ellas les dieron hijos. Estos fueron los valientes de la antigüedad, varones de renombre. (Génesis 6:4)». Antes: «...y ellas les dieron a luz hijos...». Por qué: el original no cita la King James, como `9064` y `9085`, sino una versión moderna (la New American Standard Bible), que deja «Nephilim» sin traducir. La Reina-Valera 1960 dice «gigantes», y con esa palabra la cita dejaría de nombrar a los Nephilim, que son el tema de la entrada (glosario: Nephilim). Por eso se traduce del original, con el tono de las Biblias en español: «se llegaron a» es, de memoria, la forma de la Reina-Valera en este mismo versículo y equivale al *came in to* del inglés; «valientes» y «varones de renombre» también son suyos. «Les dieron a luz hijos» se entendía, pero era forzado; «les dieron hijos» es lo natural. Las llaves de {children} y {were} marcan las palabras que agregaron los traductores de esa Biblia (que las pone en cursiva); en español no significan nada y se quitan, como los corchetes de `9085#007`. No son códigos del juego: el visor las muestra tal cual. Los renglones siguen la forma del original («Estos fueron» abre el cuarto y «renombre.» queda solo) y caben en 61 columnas. Alternativa: «...cuando los hijos de Dios se unieron a las hijas de los hombres...», más moderno, en la línea de La Biblia de las Américas (la versión hermana de la NASB; sin cotejar).
- [ ] `sed/umn/9146#007` (delicadas, E-23, E-58): «"Nero is an angler in the lake of darkness..." William Shakespeare, King Lear 3:6 (1605)» → ««Nerón es pescador de caña en el lago de las tinieblas...». William Shakespeare, El rey Lear 3:6 (1605)». Antes: ««Nerón es un pescador en el lago de las tinieblas...».». Por qué: es una frase de Edgar en la escena 6 del acto III. *Angler* es el que pesca con caña, y «pescador de caña» lo dice sin agregar nada; puede que sea también la forma de la traducción clásica de Astrana Marín, pero no se pudo cotejar con una edición en español. «El rey Lear» es el título con que se conoce la obra; «3:6» queda como en el original. El punto tras las comillas sigue E-58, como en `9097#005`. La cita ocupa dos renglones porque en uno no cabe (48 columnas). El aviso de `glosario` («King» → «King») es falso: aquí es «rey», no el personaje. Alternativa: ««Nerón es un pescador en el lago de las tinieblas...».», como estaba, más corto.
- [ ] `sed/umn/9148#009` (delicadas, E-23, E-20): «...is also the name of King Marsil's horse in the 11th century French epic: "Song of Roland."» → «...es también el nombre del caballo del rey Marsil en la epopeya francesa del siglo XI: «Cantar de Roldán».». Por qué: *La Chanson de Roland* se conoce en español como *Cantar de Roldán*, y el rey de Zaragoza del poema es «Marsil» en las obras de referencia en español, igual que en el inglés (en francés antiguo es *Marsilie*, y en italiano, *Marsilio*); las dos formas van de memoria. El nombre del caballo queda «Gaignun», como en el resto de la entrada. El punto pasó fuera de las comillas (E-58) y, por eso, fuera del código de color, que sigue en su orden (T-1). Dos cambios más en la misma línea: en la primera frase, «tuvo» → «tenía» (es posesión; «que tuvo con» podía leerse como otra cosa), y «siglo XI» ya no se parte entre dos renglones. Caben en 59 columnas. El aviso de `glosario` («King» → «King») es falso: aquí es «rey». Alternativa: «La canción de Roldán», el otro título que circula en español, o «Marsilio» por el rey, la forma italiana, que también se usa.
- [ ] `sed/umn/9151#005` (delicadas, E-23, E-10): «French for "peach."» → ««Durazno» en francés.» (sin cambios). Por qué: el juego de palabras está en los títulos de esta entrada y de `9152`, que quedan en francés (*pêche* y *péché* solo se distinguen por los acentos). El cuerpo solo dice qué significa cada uno, y en español la pareja se ve igual que en inglés. «Durazno» es la palabra de casi toda América (E-10); «melocotón» es la de España. Alternativa: ««Melocotón» en francés.».
- [ ] `sed/umn/9152#005` (delicadas, E-23, E-1): «French for "sinner."» → ««Pecador» en francés.» (sin cambios). Por qué: es la pareja de `9151` y traduce lo que dice el original. Pero en francés *péché* es «pecado» (el pecador es *pécheur*), así que el inglés puede ser un error o una elección de la localización; corregir el original no está cubierto y se deja «Pecador». Alternativa: ««Pecado» en francés.», el significado real de la palabra, si se decide corregir el original.

Lote u-m-n-006, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] Trato: base de datos en tercera persona; la primera persona del plural del original se mantiene.
- [ ] Títulos con mayúscula inicial, salvo los que empiezan con «...» y `9151#001` y `9152#001` (palabras en francés): decidir si estas la llevan.
- [ ] Tecnología: «generadores de transferencia», «cañón de transferencia de fase», «cartucho PT», «masa de transferencia de fase», «fase espacial», «desplazamiento de fase espacial», «escala de Planck», «espacio real», «torpedo de fotones», «Área MT», «ceguera al movimiento», «Mapeo de Penfield», «Nanomáquina», «Nanoterapia», «objetos de recuperación», «habilidades de Éter», «puños de combate», «bastones eléctricos».
- [ ] Instituciones: «Centro de Investigación de Ciencias Cerebrales Mizrahi», «Instituto Yuriev», «Grupo Hyams», «División de Estrategia de la Fundación Kukai», «departamento de salud de la Federación», «Centro de reacondicionamiento de la personalidad», «procedimiento de corrección de la personalidad».
- [ ] Rótulos: «Hombre de la capa escarlata», «Marca en la frente», «Servicio conmemorativo», «Aviso de finalización del proceso de clonación», «carguero de pasajeros», «comerciante de chatarra».
- [ ] Siglas en inglés con la expansión traducida entre paréntesis (`9123#005`, `9138#005`, `9141#005`, `9157#005`).
- [ ] Género marcado por el original, en femenino: `9136` y `9153#007`.

Lote u-m-n-006, dudas del traductor, el revisor y el corrector (sin hallazgo):

- [ ] `9132#001` y `#005`: «Servicio conmemorativo»; el glosario fija «Memorial → memorial», quizá solo para la escena.
- [ ] `9123#009` y `#011`: comprobar el sentido; «la interferencia para los Gnosis» suena a calco.
- [ ] `9155#009`: «criminales peligrosos» (*vicious*) o «violentos».
- [ ] `9136#009`: «la compañera más joven» puede leerse como la más joven de sus compañeras (en `9141#007` ya se cambió).
- [ ] `9146#007`: espacio doble antes del año. `9148#005`: concordancia de «simbolizado». `9161#007`: «cuando se presente a Jr.» ambiguo. `9162#009`: «usurpar los derechos adquiridos del planeta».
- [ ] `9244#001` (sin traducir): nombra la misma flota que `9161#005`; usar la misma forma.
- [ ] `9140#001`, `9147#007`, `9156#011`, `9158#001`: citan frases que, cuando se traduzcan, deben coincidir.

Lote u-m-n-006, para ver en pantalla:

- [ ] Cita `9145#009`, título largo `9137#001`, «ê» y «é» en `9151` y `9152`, y los párrafos que crecen.

Lote u-m-n-007, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `sed/umn/9179#007` (delicadas, E-23, E-20): «Named after Wagner's Ring of the Nibelung: Prelude - Rhinegold, in which the Rhinemaidens are three naiads who guard the magic Rhinegold lying at the bottom of the river.» → «Su nombre viene de El anillo del nibelungo: Prólogo - El oro del Rin, de Wagner, en el que las hijas del Rin son tres náyades que custodian el mágico oro del Rin, que yace en el fondo del río.» Antes: el mismo texto, con «El / oro del Rin» partido entre dos renglones y sin coma delante de «que yace». Por qué: *El anillo del nibelungo* y *El oro del Rin* son los títulos con que se conocen las óperas en español, y las *Rheintöchter* (*Rhinemaidens*) son «las hijas del Rin». Wagner llamó a *El oro del Rin* «víspera» (*Vorabend*) del ciclo, y en español se la suele presentar como su prólogo (el ciclo, «un prólogo y tres jornadas»); «Preludio» se leería como la introducción orquestal con que empieza la ópera. Todo va de memoria, sin cotejar con una fuente en español. El renglón se corta ahora como el original («Prólogo - / El oro del Rin»), sin dejar «El» suelto al final; la coma marca que «que yace...» es explicativa (hay un solo oro del Rin), y «mágico oro» deja entero «oro del Rin». Los códigos `{15:...}` siguen envolviendo el título, en su orden (T-1). Caben en 55 columnas. Alternativa: «Preludio», calco del *Prelude* inglés.
- [ ] `sed/umn/9179#009` (delicadas, E-23, E-20, G-3): «...are called Woglinde, Wellgunde, and Flosshilde (after the original Rhinemaidens).» → «...se llaman Woglinde, Wellgunde y Flosshilde (por las hijas del Rin originales).» (sin cambios). Por qué: son los nombres de las tres hijas del Rin en la ópera y quedan como en el original, igual que «Woglinde» en el glosario. «Llamarse X por Y» es la forma natural de *named after*, y «originales» distingue a los personajes de Wagner de las naves. «Hijas del Rin», como en `#007`. Ojo: el título de la entrada queda «Rhine Maiden» (glosario, todavía por decidir), así que en español no se ve el eco entre el nombre del arma y las «hijas del Rin» que el inglés sí tiene. Alternativa: «(como las hijas del Rin originales)».
- [ ] `sed/umn/9227#001` (delicadas, E-23, G-3): «Wells' Aliens» → «Los marcianos de Wells» (sin cambios). Por qué: es la forma del glosario; los invasores de *La guerra de los mundos* se conocen en español como «los marcianos», y la misma entrada aclara que son los marcianos de H. G. Wells (`#005`). El artículo va con mayúscula por abrir el título. Alternativa: «Marcianos de Wells», sin artículo.
- [ ] `sed/umn/9227#009` (delicadas, E-23, E-58): «"You're usually so hardheaded with your logic and preconceptions, I was a little worried that you'd become like one of Wells' aliens."» → ««Normalmente eres tan terco con tu lógica y tus prejuicios que estaba un poco preocupada de que te volvieras como uno de los marcianos de Wells».» Antes: el mismo texto, con un solo espacio de sangría en el segundo y el tercer renglón. Por qué: cita la línea `small/scene/ST0520:0977` y copia su traducción palabra por palabra, para que se reconozca; el punto va fuera de las comillas (E-58), como en `9097#005` y `9146#007`. Los tres renglones llevan ahora los dos espacios de sangría del original, como las otras citas de la base de datos (`9145#009`, `9146#007`); los dos primeros llegan justo a 60 columnas. Alternativa: la de `#011`, con «cabeza dura».
- [ ] `sed/umn/9227#011` (delicadas, E-23, E-20): «For better or worse, it appears as though Shion believes that Wells' Aliens have very hard heads.» → «Para bien o para mal, parece que Shion cree que los marcianos de Wells tienen la cabeza muy dura.» (sin cambios). Por qué: el chiste toma al pie de la letra el *hardheaded* («terco») de la cita, porque los marcianos de Wells son casi pura cabeza. «Tener la cabeza dura» hace lo mismo en español: se entiende como «ser terco» y, al pie de la letra, como una cabeza dura. Pero la cita (`#009`) dice «terco», como la línea del juego, así que el lector une las dos por el sentido y no por la palabra repetida, como en inglés. Alternativa: que la línea del juego y la cita digan «cabeza dura» en lugar de «terco» («Normalmente eres tan cabeza dura con tu lógica y tus prejuicios que...»), y el chiste queda igual de directo que en inglés. Habría que cambiar a la vez `small/scene/ST0520:0977` (fuera de este lote) y `#009`, que se partiría así: «  «Normalmente eres tan cabeza dura con tu lógica y tus / prejuicios que estaba un poco preocupada de que te / volvieras como uno de los marcianos de Wells».» (hasta 55 columnas). La versión japonesa de la línea del juego también habla de la cabeza (*頭ガチガチ*), aunque por E-1 eso no decide el texto.

### Lote u-m-n-007 (2026-12-05)

- [ ] `sed/umn/9173#001` (reviewer, sin regla): «Espolón» → «Ariete». La entrada define una parte de una nave que el diálogo de campo ya llama «ariete» (small/scene/ST1780:0452, original «battering ram»), así que el jugador ve dos nombres para lo mismo.
- [ ] `sed/umn/9173#007` (reviewer, sin regla): «su espolón» → «su ariete». Misma parte de la nave que el diálogo de campo llama «ariete» (small/scene/ST1780:0452); va junto con R-1.
- [ ] `sed/umn/9168#001` (reviewer, sin regla): «Fenómenos potenciales» → «Fenómenos posibles». La entrada explica un término que ya está traducido como «fenómenos posibles» en la escena donde se dice (mpeg2/scene/SCE03027:2226, original «potential phenomena»).

Lote u-m-n-007, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] Títulos: «Reparaciones de posguerra», «Fenómenos potenciales», «Cargador mecánico», «Espolón», «Sala del reactor», «Modo real», «Reciclador», «Recarga», «Equipo secundario», «Señal de rastreo S.M.S.», «Laboratorio de simulación táctica», «Sistema de transferencia», «Onda de transferencia», «Superhumanos», «Hilbert de rango ultraamplio», «Cabalgar la ola», «Blanqueamiento», «Variante», «Campo V4».
- [ ] Instituciones: «Agencia de Administración de la U.M.N.», «Instituto de Neurociencia Mizrahi» (cotejar con «Centro de Investigación de Ciencias Cerebrales Mizrahi» de u-m-n-006), «Departamento de diseño de flotas», «Tercera División de I+D», «Laboratorio de Investigación de Tecnología de Combate», «Oficina de Policía de la Federación», «Ministerio de Energía de la Federación», «Cuerpo de Infantería de Marina».
- [ ] Tecnología: «portal de transporte» (distinto de «portal de transferencia»), «drones remotos», «hangar de popa», «no localidad», «warps espaciales», «FTL», «UA».
- [ ] Siglas con la expansión traducida entre paréntesis (`9189#005`, `9214#005`, `9215#005`, `9216#005`; este último da aviso de `largo`). En `9210#005` queda sin traducir.
- [ ] «Rios» como lo escribe el original, aunque el glosario trae «RIOS».

Lote u-m-n-007, dudas del traductor, el revisor y el corrector (sin hallazgo):

- [ ] `9165#011` («una SPP-1»), `9175#007` («carbono y silicio»), `9178#005` («carga de munición»), `9187#009` (antigüedad), `9188#005` («funcionario»).
- [ ] `9190#009`: «uno de los siete miembros», dicho de una mujer.
- [ ] `9203#005`: «especifica» o «especifican»; «las terminales» aquí y masculino en `small/scene/ST0670:0520`.
- [ ] `9208#005`: «visión futurista» puede leerse como estilo y no como visión del futuro.
- [ ] `9210#007`: «warps espaciales» junto a «espacio warp».
- [ ] `9234#011`: «un equipo» puede leerse como grupo de personas. `9234#015`: «los consejos que le dan sus años de experiencia» puede leerse al revés.
- [ ] `9032#007` (fuera del lote): usa «Durante la historia», que en este lote pasó a «En la historia».
- [ ] `9200#007`, `9224#001`, `9224#005`, `9207#007`, `9191#009`: citan frases o términos que deben coincidir con la escena cuando se traduzca.

Lote u-m-n-007, para ver en pantalla:

- [ ] Código `#ad` en `9216#007`, «ä» en `9193#009`, título partido en `9179#007`, cita a 60 columnas `9227#009` y los párrafos que crecen.

Lote u-m-n-008, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `sed/umn/9236#007` (delicadas, E-23, E-50, E-2, G-3): «The word originates from Zohar ('Book of Splendor'), a central literary work of the Kabbalah.» → «La palabra proviene del Zohar («Libro del Esplendor»), una obra literaria fundamental de la cábala.» Antes: «...una obra literaria central de la Cábala.» Por qué: es el libro real que da nombre al término de la serie, así que se escribe «Zohar», como en el glosario y en el título de la entrada (en español también circula «Zóhar», con tilde). «Libro del Esplendor» es el nombre con que se lo conoce en español; va con mayúsculas, como los nombres de libros sagrados («el Cantar de los Cantares»), y entre « » porque el original lo pone entre comillas simples (T-5: no hay otras). «Cábala» pasó a minúscula, como escribe la RAE los nombres de doctrinas y religiones («el judaísmo», «la mística»); el código de realce la sigue envolviendo, en su orden (T-1). «Central» pasó a «fundamental», que es lo que se dice en español de un libro clave, y así no se repite el «punto central» del párrafo anterior (`#005`), que el original no repite (*focal point* / *central*). No se agrega nada más sobre el libro (E-3). El corte de renglón sigue al original («, una» al final del primero) y llega a 59 columnas de 61. De memoria, sin cotejar con una fuente en español. Alternativa: «...una obra literaria central de la Cábala», como estaba: la mayúscula es habitual en los textos sobre el tema y separa la tradición de «hacer cábalas»; o «Libro del esplendor», con minúscula, como los títulos de obras de la base de datos («Psicología y alquimia», «El rey Lear»).

### Lote u-m-n-008 (2026-12-05)

- [ ] `sed/umn/event10#02` (reviewer, sin regla): «ruta falsa» → «ruta señuelo». «dummy route» se tradujo antes como «rutas señuelo» (sed/umn/0006#024 y #036), sobre el mismo asunto; no está en el glosario.
- [ ] `sed/umn/event10#03` (reviewer, sin regla): «ruta falsa» → «ruta señuelo». Mismo caso que en event10#02: «dummy route» ya aparece como «ruta señuelo» en sed/umn/0006.

Lote u-m-n-008, decisiones del traductor sin regla (ya guardadas en `translation/`):

- [ ] Tratos: Ukun y Shion se tutean (Ukun no tiene ficha); la base de datos va en tercera persona y `9237#007` tutea al lector.
- [ ] Ukun no tiene ficha en `characters/`: faltan su género y su voz.
- [ ] Rótulos: «Unidad de observación serie １００», «Realian serie １００», «Nivel ４００ del programa», «División １１７ de Infantería de Marina», «Flota de Operaciones Especiales ４７４»; los títulos conservan los dígitos de ancho completo.
- [ ] Términos: «sistema serie 100», «Libro del Esplendor», «supersoldado», «adicción al DME», «Porter de ID», «IA tipo agente», «Máquina de inferencia», «modo furtivo», «front-end», «ruta falsa», «red en bucle», «salto cuántico», «nanomáquina letal», «multimatriz», «correo publicitario», «Instituto Tecnológico de Antwerpen».

Lote u-m-n-008, dudas del traductor, el revisor y el corrector (sin hallazgo):

- [ ] `9241#001`, `9242#001`: «Teniente primero Virgil» conserva el grado del original; el glosario trae «teniente Virgil» y el control avisa.
- [ ] `event01#21`: «del U.M.N.» (glosario) frente a «de la U.M.N.» en `9166#007`; decidir junto con la duda de género de «U.M.N.».
- [ ] `event07#00`: dos rótulos difieren entre el inglés y el japonés, y «Complemento» coincide con el término del glosario para *Plug-in*.
- [ ] `event08#02`, `event14#02`, `event18#02`: el inglés y el japonés difieren; se siguió el inglés. En `event14#02`, «perversa» o «está más...».
- [ ] `event14#01`: el parentesco se reparte distinto en el japonés; cotejar con `sed/umn/0061#010`.
- [ ] `event01#14` («Q... qué», E-55), `event02#00` (mayúscula en la caja siguiente), `event03#06` («como yo tanto como tú»), `event10#02` («fuera penetrado»), `event01#40` (posición de un código).

Lote u-m-n-008, para ver en pantalla:

- [ ] Conversaciones `event01` a `event18` (renglones a unas 58 columnas; sobre todo `event01#32`, `event02#03`, `event06#06`, `event07#13`), párrafo `9239#007`, títulos con dígitos de ancho completo (`9238` a `9240`, `9243`, `9244`), signos sueltos `event07#04` y `#05`, botón en `event01#36` y anchos de `tec/umn/umntxt`.
