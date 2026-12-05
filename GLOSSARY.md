# Glosario

Términos fijos de la traducción. La guía de estilo está en [STYLE.md](STYLE.md).

## Reglas

- **G-1** Si la serie tiene una traducción oficial al español (otro juego, el anime, un manual), los términos que comparte con este juego llevan el nombre oficial. Se toma solo el término; el registro es siempre el de esta traducción. Fuente: los Xenoblade (1 DE, 2, 3 y X DE), en los términos que comparten con este juego [DECISIONS 2026-11-30]. [IVA]
- **G-2** Lo propio de este juego se decide aquí. Hasta que esté decidido, el término va a [PENDING.md](PENDING.md) con una propuesta. [IVA]
- **G-3** Un término de esta tabla se usa igual en todo el juego. `loc.py check` avisa cuando el original lo tiene y la traducción no (`glosario`). [Encargo §6]

## Cómo se arma

1. El terminólogo revisa los candidatos (los de la fuente oficial, si hay, y los términos de sistema del juego) y propone las filas: *oficial* si es el mismo término, o *por decidir* si significa otra cosa en este juego.
2. Las filas *oficial* entran a la tabla. Las *por decidir* van a [PENDING.md](PENDING.md) para que las decida el usuario.

## Términos

Por sección. *Oficial* (G-1) o *decidido* por el usuario (G-2), con fecha. La primera columna es el original en inglés; `loc.py` lee toda tabla cuya cabecera empiece por `| Inglés |`.

### Nombres propios y términos de la serie

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| KOS-MOS | KOS-MOS | DECISIONS 2026-11-27 | Personaje: androide de combate desarrollado por Vector. Femenino. En mayúsculas y con guion. |
| Shion Uzuki | Shion Uzuki | DECISIONS 2026-11-27 | Personaje: protagonista, ingeniera de Vector. Femenino. Se la nombra «Shion» o «Uzuki». |
| MOMO | MOMO | DECISIONS 2026-11-27 | Personaje: Realian. Femenino. Siempre en mayúsculas. |
| Allen Ridgeley | Allen Ridgeley | DECISIONS 2026-11-27 | Personaje: ingeniero de Vector, del equipo de Shion. Se lo nombra «Allen». |
| Ziggy | Ziggy | DECISIONS 2026-11-27 | Personaje: cyborg. Apodo de «Ziggurat 8». |
| Ziggurat 8 | Ziggurat 8 | DECISIONS 2026-11-27 | Designación completa de Ziggy; también nombre de quien habla. |
| Ziggurat | Ziggurat | DECISIONS 2026-11-27 | Modelo de cyborg («Ziggurat Industries»); también Ziggy cuando se presenta. |
| Jr. | Jr. | DECISIONS 2026-11-27 | Personaje. Siempre con punto (el script cortó «Jr»). |
| Gaignun Kukai | Gaignun Kukai | DECISIONS 2026-11-27 | Personaje: director de la Kukai Foundation. Se lo nombra «Gaignun». |
| Kukai | Kukai | DECISIONS 2026-11-27 | Apellido y nombre de la Kukai Foundation. |
| chaos | chaos | DECISIONS 2026-11-27 | Personaje, tripulante del Elsa. Siempre en minúscula, como en el original. Ojo: el original también usa *chaos* como palabra común («It was utter chaos.» → *caos*). No estaba en la lista del script (69 veces). |
| Matthews | Matthews | DECISIONS 2026-11-27 | Personaje: capitán del Elsa. |
| Hammer | Hammer | DECISIONS 2026-11-27 | Personaje: tripulante del Elsa (navegante). |
| Tony | Tony | DECISIONS 2026-11-27 | Personaje: tripulante del Elsa (piloto). |
| Cherenkov | Cherenkov | DECISIONS 2026-11-27 | Personaje: oficial de la Woglinde (comandante). |
| Virgil | Virgil | DECISIONS 2026-11-27 | Personaje: oficial de la Woglinde (teniente). |
| Togashi | Togashi | DECISIONS 2026-11-27 | Personaje del equipo de Shion. |
| John Bell | John Bell | DECISIONS 2026-11-27 | Personaje secundario de la Woglinde. |
| Swaine | Swaine | DECISIONS 2026-11-27 | Personaje: sargento. Habla como «Sgt. Swaine». |
| Miyuki Itsumi | Miyuki Itsumi | DECISIONS 2026-11-27 | Personaje. Se la nombra «Miyuki». |
| Albedo | Albedo | DECISIONS 2026-11-27 | Personaje. |
| Margulis | Margulis | DECISIONS 2026-11-27 | Personaje (comandante). |
| Joachim Mizrahi | Joachim Mizrahi | DECISIONS 2026-11-27 | Personaje, científico. «Mizrahi» solo es el apellido. |
| Juli Mizrahi | Juli Mizrahi | DECISIONS 2026-11-27 | Personaje. |
| Shelley | Shelley | DECISIONS 2026-11-27 | Personaje: secretaria de Gaignun, en la Kukai Foundation. |
| Mary | Mary | DECISIONS 2026-11-27 | Personaje: secretaria de Gaignun, en la Kukai Foundation. |
| Helmer | Helmer | DECISIONS 2026-11-27 | Personaje: representante de Second Miltia. |
| Luty | Luty | DECISIONS 2026-11-27 | Personaje secundario (niña) de la Kukai Foundation. |
| Tom | Tom | DECISIONS 2026-11-27 | Personaje secundario. |
| Johnny | Johnny | DECISIONS 2026-11-27 | Personaje secundario de la Kukai Foundation. |
| Mina | Mina | DECISIONS 2026-11-27 | Personaje secundario: la chica del mostrador. |
| Mayumi | Mayumi | DECISIONS 2026-11-27 | Personaje secundario: camarera. |
| Mintia | Mintia | DECISIONS 2026-11-27 | Personaje secundario (nombre de quien habla). |
| King | King | DECISIONS 2026-11-27 | Personaje: jefe de una pandilla. Es su nombre, no se traduce («Mr. King» → ver tratamientos en PENDING). |
| Hollyanna | Hollyanna | DECISIONS 2026-11-27 | Personaje del minijuego de perforación. |
| Holgar | Holgar | DECISIONS 2026-11-27 | Personaje del minijuego de perforación. Habla también como «Mr. Holgar». |
| Bunnie | Bunnie | DECISIONS 2026-11-27 | Nombre de la máquina del minijuego de perforación. |
| Scott | Scott | DECISIONS 2026-11-27 | Personaje: ayudante del Profesor (habla como «Assistant Scott»). |
| Febronia | Febronia | DECISIONS 2026-11-27 | Personaje. |
| Pellegri | Pellegri | DECISIONS 2026-11-27 | Personaje (también nombre de carta). |
| Kevin | Kevin | DECISIONS 2026-11-27 | Nombre propio (base de datos de la U.M.N.). |
| Wilhelm | Wilhelm | DECISIONS 2026-11-27 | Personaje (base de datos de la U.M.N.). |
| Jin | Jin | DECISIONS 2026-11-27 | Nombre propio (correo y base de datos de la U.M.N.). |
| Yuriev | Yuriev | DECISIONS 2026-11-27 | Apellido (base de datos de la U.M.N.). |
| Lev Vandevorst | Lev Vandevorst | DECISIONS 2026-11-27 | Personaje de los correos de la U.M.N. Se lo nombra «Lev». |
| Raz Vandevorst | Raz Vandevorst | DECISIONS 2026-11-27 | Personaje de los correos de la U.M.N. Se la nombra «Raz». |
| Ange Roppa | Ange Roppa | DECISIONS 2026-11-27 | Firma de correos de la U.M.N. (Vector N.S.S.). |
| Boris | Boris | DECISIONS 2026-11-27 | Nombre en correos de la U.M.N. |
| Ross | Ross | DECISIONS 2026-11-27 | Contacto en correos de la U.M.N. («Contact: Ross»). |
| Lane | Lane | DECISIONS 2026-11-27 | Contacto en correos de la U.M.N. («Contact: Lane»). |
| K.T. | K.T. | DECISIONS 2026-11-27 | Contacto en correos de la U.M.N. Con punto final (el script cortó «K.T»). |
| FNM | FNM | DECISIONS 2026-11-27 | Firma en correos de la U.M.N. |
| François | François | DECISIONS 2026-11-27 | Nombre propio. En el original se escribe `Fran#27ois` (`#27` = ç, TECH.md); en español se escribe «François», sin el código [DECISIONS 2026-12-01]. |
| C.G. Jung | C.G. Jung | DECISIONS 2026-11-27 | Psicólogo real, citado en la base de datos de la U.M.N. |
| Woglinde | Woglinde | DECISIONS 2026-11-27 | Nave de la Federación. Artículo: «la Woglinde» [DECISIONS 2026-11-30]. |
| Elsa | Elsa | DECISIONS 2026-11-27 | Nave de Matthews. Artículo: «el Elsa» [DECISIONS 2026-11-30]. |
| Durandal | Durandal | DECISIONS 2026-11-27 | Nave de la Kukai Foundation. Artículo: «el Durandal» [DECISIONS 2026-11-30]. |
| Dämmerung | Dämmerung | DECISIONS 2026-11-27 | Sede de Vector. En el original se escribe `D#23mmerung` (`#23` = ä); el español escribe «Dämmerung» (TECH.md, T-1) [DECISIONS 2026-12-01]. No estaba en la lista del script (19 veces). Artículo: «la Dämmerung» [DECISIONS 2026-11-30]. |
| Proto Merkabah | Proto Merkabah | DECISIONS 2026-11-27 | Nombre propio de un lugar. |
| Encephalon | Encéfalo | DECISIONS 2026-11-30 | Espacio virtual de Vector al que se entra por inmersión («Encephalon dive» → «inmersión en el Encéfalo»); también rótulo de lugar en los mapas. Oficial en Xenoblade 2 («Encéfalo»). |
| Miltia | Miltia | DECISIONS 2026-11-27 | Planeta. Compuestos («Second Miltia», «Old Miltia», «Miltian Conflict»): ver PENDING. |
| Ariadne | Ariadne | DECISIONS 2026-11-27 | Planeta. |
| Pleroma | Pleroma | DECISIONS 2026-11-27 | Asteroide («Asteroid Pleroma»: ver PENDING). |
| Lutz | Lutz | DECISIONS 2026-11-27 | Asteroide («Asteroid Lutz»: ver PENDING). |
| Nephilim | Nephilim | DECISIONS 2026-11-27 | Nombre propio; también en «Song of Nephilim» (ver PENDING). |
| Gnosis | Gnosis | DECISIONS 2026-11-27 | Término de la serie. Igual en singular y plural («los Gnosis»). |
| Realian | Realian | DECISIONS 2026-11-27 | Término de la serie. Plural «Realians», como en el original. |
| A.G.W.S. | A.G.W.S. | DECISIONS 2026-11-27 | Sigla de «Anti-Gnosis Weapon System». Siempre con punto final (el script cortó «A.G.W.S»). Artículo: «el A.G.W.S., los A.G.W.S. (sistema)» [DECISIONS 2026-11-30]. |
| U.M.N. | U.M.N. | DECISIONS 2026-11-27 | Sigla de «Unus Mundus Network», la red. Con punto final. Siempre en femenino («la U.M.N.»), también en departamentos y organismos [DECISIONS 2026-11-30, 2026-12-05]. |
| U-TIC | U-TIC | DECISIONS 2026-11-27 | Nombre de una organización («U-TIC Organization»: ver PENDING). Artículo: «la U-TIC (organización)» [DECISIONS 2026-11-30]. |
| U.R.T.V. | U.R.T.V. | DECISIONS 2026-11-27 | Sigla de la serie (base de datos de la U.M.N.). Con punto final. |
| U-DO | U-DO | DECISIONS 2026-11-27 | Término de la serie (base de datos de la U.M.N.). |
| Zohar | Zohar | DECISIONS 2026-11-27 | Término de la serie. Compuestos («Zohar Emulator», «Zohar Project»): ver PENDING. |
| T.C. | T.C. | DECISIONS 2026-11-27 | Era del calendario («T.C. 4767»). Con punto final. |
| M.W.S. | M.W.S. | DECISIONS 2026-11-27 | Sigla de un sistema de combate que se compara con el A.G.W.S. Con punto final. |
| D.S.S.S. | D.S.S.S. | DECISIONS 2026-11-27 | Sigla de un equipo (base de datos de la U.M.N.). Con punto final. |
| S.O.C.E. | S.O.C.E. | DECISIONS 2026-11-27 | Sigla de un subcomité de la Federación. Con punto final. |
| C.U.D.C. | C.U.D.C. | DECISIONS 2026-11-27 | Sigla de una empresa farmacéutica (correos de la U.M.N.). Con punto final. |
| DME | DME | DECISIONS 2026-11-27 | Sigla de una droga («DME addict»). |
| ECM | ECM | DECISIONS 2026-11-27 | Sigla de contramedidas electrónicas; en español se usa igual. |
| EPR | EPR | DECISIONS 2026-11-27 | Sigla de física («EPR radar»; «EPR Paradox»: ver PENDING). |
| Panspelmia | Panspelmia | DECISIONS 2026-11-27 | Nombre de un grupo en los correos de la U.M.N. Así escrito en el original. |
| Mercury | Mercury | DECISIONS 2026-11-27 | Nombre de un clúster de computadoras de Vector. Es un nombre propio: no se traduce como el planeta. |
| Rigel | Rigel | DECISIONS 2026-11-27 | En «Rigel particle» (correos de la U.M.N.). |
| RIOS | RIOS | DECISIONS 2026-11-27 | Serie de modelos de Connection Gear («RIOS 680RR», «RIOS 650RS»). |
| ANGE | ANGE | DECISIONS 2026-11-27 | Nombre de un Procurator de los RIOS. |
| CLAN | CLAN | DECISIONS 2026-11-27 | Nombre de un servicio de la U.M.N. («CLAN/ForThinClient»). |
| Vector | Vector | DECISIONS 2026-11-27 | Empresa (Vector Industries). El nombre de la empresa completa: ver PENDING. |
| Hasegawa | Hasegawa | DECISIONS 2026-11-27 | Empresa (forma corta de Hasegawa Biochemical). |
| Hamilton | Hamilton | DECISIONS 2026-11-27 | Empresa (forma corta de Hamilton Heavy Industries). |
| Shijima | Shijima | DECISIONS 2026-11-27 | Empresa (forma corta de Shijima Steel Manufacturing). |
| Alkimia | Alkimia | DECISIONS 2026-11-27 | Empresa (forma corta de Alkimia Industries). |
| Mercedes | Mercedes | DECISIONS 2026-11-27 | Empresa (forma corta de Mercedes Technologies). |
| Dawson | Dawson | DECISIONS 2026-11-27 | Empresa (forma corta de Dawson Pharmaceuticals). |
| Namco | Namco | DECISIONS 2026-11-27 | Empresa real; firma de correos de la U.M.N. |
| Xenosaga | Xenosaga | DECISIONS 2026-11-27 | Título de la serie. |
| ACECOMBAT 04 | ACECOMBAT 04 | DECISIONS 2026-11-27 | Título real de un juego (correos de la U.M.N.). En el original se escribe `ACECOMBAT#49 04` (`#49`, un signo de la fuente); el código queda. |
| SoulCalibur II | SoulCalibur II | DECISIONS 2026-11-27 | Título real de un juego (correos de la U.M.N.). En el original se escribe `SoulCalibur#47 II` (`#47`, un signo de la fuente); el código queda. |

### Sistema

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| EVS | EVS | DECISIONS 2026-11-27 | Sigla del simulador de entornos (complemento de la U.M.N., puntos de los minijuegos). La forma larga «Environmental Simulator» se traduce (PENDING). Artículo: «el EVS (simulador)» [DECISIONS 2026-11-30]. |
| Xeno Card | Xeno Card | DECISIONS 2026-11-27 | Nombre del juego de cartas (menú, ayuda y salida). Sus términos internos se traducen (PENDING). |
| Erde Kaiser | Erde Káiser | DECISIONS 2026-11-30 | Nombre propio de un robot gigante; es un éter de Shion y aparece en diálogos, salas de los segmentos y menú. Oficial en Xenoblade 2 («Erde Káiser»). |
| Seraphim Bird | Seraphim Bird | DECISIONS 2026-11-27 | Nombre propio de una de las piezas del robot gigante; invocación en combate, diálogos y salas de los segmentos. |
| Throni Blade | Throni Blade | DECISIONS 2026-11-27 | Nombre propio de una de las piezas del robot gigante; invocación en combate, diálogos y salas de los segmentos. |
| Dominion Tank | Dominion Tank | DECISIONS 2026-11-27 | Nombre propio de una de las piezas del robot gigante; invocación en combate, diálogos y salas de los segmentos. |
| Kelbim Dragon | Kelbim Dragon | DECISIONS 2026-11-27 | Nombre propio de una de las piezas del robot gigante (no se invoca); diálogos y salas de los segmentos. |
| Magnum Joe | Magnum Joe | DECISIONS 2026-11-27 | Técnica que invoca a Great Joe (nombre propio); se aprende en un diálogo y está en el menú. |
| Buster Joe | Buster Joe | DECISIONS 2026-11-27 | Técnica que invoca a Great Joe, de la misma serie que Magnum Joe. |
| BLOOD9 | BLOOD9 | DECISIONS 2026-11-27 | Modelo de pistola (nombre de objeto y munición). Los demás modelos en mayúsculas (CROSS, SAIFAR, ROOK505, MAKAROV) también quedan igual. |
| Sprinkle | Sprinkle | DECISIONS 2026-11-27 | Nombre comercial de un complemento de la U.M.N. (`max` 31); se nombra también en el correo. |
| Simeon | Simeon | DECISIONS 2026-11-27 | Nombre propio de un enemigo; también es carta de Xeno Card. |
| Proto Dora | Proto Dora | DECISIONS 2026-11-27 | Nombre propio de un enemigo; también es carta de Xeno Card. |

### Lenguaje común

Las propuestas del terminólogo, aprobadas en bloque [DECISIONS 2026-11-30].

#### Cargos y tratamientos

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Chief | jefa | DECISIONS 2026-11-30 | Grupo «Chief». lenguaje común; casi siempre es el trato de Allen a Shion (femenino). En minúscula a media frase, también como vocativo («Sí, jefa»). Otros usos llevan el género de quien tiene el cargo («Chief Navigator» → «jefe de navegación»). |
| Chief Uzuki | jefa Uzuki | DECISIONS 2026-11-30 | Grupo «Chief». |
| Assistant Chief | subjefe | DECISIONS 2026-11-30 | cargo en la Woglinde; el texto dice «he isn't here» (masculino). |
| Captain | capitán | DECISIONS 2026-11-30 | Grupo «Captain». cargo común; minúscula a media frase. |
| the Captain | el capitán | DECISIONS 2026-11-30 | Grupo «Captain». |
| Captain Matthews | capitán Matthews | DECISIONS 2026-11-30 | Grupo «Captain». |
| Commander | comandante | DECISIONS 2026-11-30 | Grupo «Commander». cargo común. |
| Commander Cherenkov | comandante Cherenkov | DECISIONS 2026-11-30 | Grupo «Commander». |
| Commander Margulis | comandante Margulis | DECISIONS 2026-11-30 | Grupo «Commander». |
| Lieutenant Commander | capitán de corbeta | DECISIONS 2026-11-30 | es el grado naval equivalente y se usa igual en las armadas de España y América; también nombre de quien habla (ahí, «Capitán de corbeta»). |
| Lieutenant | teniente | DECISIONS 2026-11-30 | Grupo «Lieutenant». grado común. |
| Lieutenant Virgil | teniente Virgil | DECISIONS 2026-11-30 | Grupo «Lieutenant». |
| Sgt. Swaine | Sargento Swaine | DECISIONS 2026-11-30 | grado común; como nombre de quien habla, sin abreviar si cabe (si no, «Sgto. Swaine»). |
| Director Gaignun | director Gaignun | DECISIONS 2026-11-30 | cargo común. («Representative Director Gaignun», una vez: «director representante Gaignun».) |
| Representative Helmer | representante Helmer | DECISIONS 2026-11-30 | cargo común (de Second Miltia). |
| Executive Committee | Comité Ejecutivo | DECISIONS 2026-11-30 | órgano del gobierno de la Federación; nombre descriptivo. |
| Professor | Profesor | DECISIONS 2026-11-30 | Grupo «Professor». lenguaje común; es también el nombre de quien habla (105 líneas), y ahí va con mayúscula. |
| the Professor | el profesor | DECISIONS 2026-11-30 | Grupo «Professor». |
| Assistant Scott | Ayudante Scott | DECISIONS 2026-11-30 | es el ayudante del Profesor; «asistente» también vale, pero «ayudante» es más claro para un laboratorio. |
| Little Master | joven amo | DECISIONS 2026-11-30 | trato que la gente de Gaignun le da a Jr.; lenguaje común, en español neutro. «Señorito» suena a España. Minúscula a media frase, también como vocativo. |
| Master Gaignun | señor Gaignun | DECISIONS 2026-11-30 | trato de la misma gente que dice «Little Master»; «amo Gaignun» haría pareja con «joven amo», pero suena forzado. Por decidir junto con «Little Master». |
| Little Captain | capitancito | DECISIONS 2026-11-30 | apodo cariñoso para un tripulante joven; el diminutivo es neutro y natural. |
| Miss Uzuki | señorita Uzuki | DECISIONS 2026-11-30 | Grupo «Miss Uzuki». tratamiento común (E-31). |
| Ms. Uzuki | señorita Uzuki | DECISIONS 2026-11-30 | Grupo «Miss Uzuki». |
| Ms. Vector | señorita Vector | DECISIONS 2026-11-30 | apodo burlón con el que llaman a Shion; se mantiene el tratamiento y la marca. |
| Mr. Holgar | señor Holgar | DECISIONS 2026-11-30 | Grupo «Mr.». tratamiento común (E-31). «Mr. Holgar» es también nombre de quien habla («Sr. Holgar» si no cabe). |
| Mr. King | señor King | DECISIONS 2026-11-30 | Grupo «Mr.». |
| Mommy | mami | DECISIONS 2026-11-30 | Cómo nombra MOMO a su madre; infantil, como el inglés. |
| Daddy | papi | DECISIONS 2026-11-30 | Cómo nombra MOMO a su padre; también Shion, de niña, en su recuerdo [DECISIONS 2026-12-01]. |
| Roger | Recibido | DECISIONS 2026-12-01 | respuesta por radio (escenas, combate). |
| Affirmative | Afirmativo | DECISIONS 2026-12-01 | respuesta militar (escenas); no se confunde con «Entendido». |

#### Organizaciones

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Federation | Federación | DECISIONS 2026-11-30 | Grupo «Federation». nombre descriptivo, lenguaje común. «Federation Army» sale también en las descripciones de armas del ejecutable. |
| Galaxy Federation | Federación Galáctica | DECISIONS 2026-11-30 | Grupo «Federation». |
| Federation government | gobierno de la Federación | DECISIONS 2026-11-30 | Grupo «Federation». |
| Federation Army | Ejército de la Federación | DECISIONS 2026-11-30 | Grupo «Federation». |
| Federation Fleet | Flota de la Federación | DECISIONS 2026-11-30 | Grupo «Federation». |
| Kukai Foundation | Fundación Kukai | DECISIONS 2026-11-30 | Grupo «Kukai Foundation». nombre descriptivo (es a la vez organización y lugar). Ojo: «Kukai Foundation» también está en la sección «Nombres de sistema». |
| the Foundation | la Fundación | DECISIONS 2026-11-30 | Grupo «Kukai Foundation». |
| Foundation Robot Academy | Academia de Robots de la Fundación | DECISIONS 2026-11-30 | nombre descriptivo; sigue a «Kukai Foundation». |
| U-TIC Organization | Organización U-TIC | DECISIONS 2026-11-30 | «U-TIC» queda; «Organization» es lenguaje común. |
| Vector First R&D Division | Primera División de I+D de Vector | DECISIONS 2026-11-30 | Grupo «Vector First R&D Division». lenguaje común; «I+D» se entiende en España y América. El script lo cortó en el «&»: «D Division», «Vector First R», «Second R», «First R». |
| First R&D | Primera División de I+D | DECISIONS 2026-11-30 | Grupo «Vector First R&D Division». |
| Second R&D | Segunda División de I+D | DECISIONS 2026-11-30 | Grupo «Vector First R&D Division». |
| Second Division | Segunda División | DECISIONS 2026-11-30 | Grupo «Second Division». lenguaje común (correos de la U.M.N. y escenas). |
| Third Division | Tercera División | DECISIONS 2026-11-30 | Grupo «Second Division». |
| Investigations Unit | Unidad de Investigación | DECISIONS 2026-11-30 | nombre descriptivo de una unidad de la Woglinde. |
| Marine | infante de marina | DECISIONS 2026-11-30 | Grupo «Marine». lenguaje común; «marine» es anglicismo. |
| Marines | infantes de marina | DECISIONS 2026-11-30 | Grupo «Marine». |
| Headquarters | sede central | DECISIONS 2026-11-30 | Grupo «Headquarters». lenguaje común; el sentido depende de quién habla. |
| HQ | cuartel general | DECISIONS 2026-11-30 | Grupo «Headquarters». |
| U.M.N. Administration | Administración de la U.M.N. | DECISIONS 2026-11-30 | Grupo «U.M.N. Administration». nombres descriptivos. |
| U.M.N. Business Department | Departamento Comercial de la U.M.N. | DECISIONS 2026-11-30 | Grupo «U.M.N. Administration». |
| U.M.N. Control Center | Centro de Control de la U.M.N. | DECISIONS 2026-11-30 | Grupo «U.M.N. Administration». |
| Vector Industries, Inc. | Vector Industries, Inc. | DECISIONS 2026-11-30 | Grupo «Empresas». son razones sociales, y las marcas no se traducen; pero llevan palabras comunes («Industries», «Securities»), y la regla dice que el lenguaje común se traduce. |
| Vector Com., Inc. | Vector Com., Inc. | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Vector Net Secure Service, Inc. | Vector Net Secure Service, Inc. | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Vector N.S.S. | Vector N.S.S. | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Sugiyama Securities | Sugiyama Securities | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Hamilton Heavy Industries | Hamilton Heavy Industries | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Hasegawa Biochemical | Hasegawa Biochemical | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Vector-Tenan Pharmaceuticals | Vector-Tenan Pharmaceuticals | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Dawson Pharmaceuticals | Dawson Pharmaceuticals | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Tesla Instruments | Tesla Instruments | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Mercedes Technologies | Mercedes Technologies | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Shijima Steel Manufacturing | Shijima Steel Manufacturing | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Hyams Heavy Industries | Hyams Heavy Industries | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Alkimia Industries | Alkimia Industries | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Omega Byte Store | Omega Byte Store | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Venture Link | Venture Link | DECISIONS 2026-11-30 | Grupo «Empresas». |
| ACM | ACM | DECISIONS 2026-11-30 | Grupo «Empresas». |
| Quad Inventor | Quad Inventor | DECISIONS 2026-11-30 | Grupo «Empresas». |
| UM Fund | Fondo UM | DECISIONS 2026-11-30 | «Fund» es lenguaje común (correos de inversiones de la U.M.N.). |
| Seraphim Sisters | Seraphim Sisters | DECISIONS 2026-11-30 | nombre artístico de un grupo musical; se deja como marca. |
| Shelley & Mary Fan Club | Club de Fans de Shelley y Mary | DECISIONS 2026-11-30 | nombre descriptivo. |
| Small Munitions Group | Grupo de Armamento Ligero | DECISIONS 2026-12-01 | unidad de la Segunda División de I+D (correo de la U.M.N.). |

#### Lugares

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Second Miltia | Segunda Miltia | DECISIONS 2026-11-30 | Grupo «Second Miltia». «Miltia» queda; el ordinal es lenguaje común. |
| Second Miltian | de Segunda Miltia | DECISIONS 2026-11-30 | Grupo «Second Miltia». |
| Old Miltia | Antigua Miltia | DECISIONS 2026-11-30 | igual que «Second Miltia». |
| Miltian Conflict | Conflicto de Miltia | DECISIONS 2026-11-30 | Grupo «Miltian Conflict». lenguaje común; «de Miltia» evita inventar un gentilicio («miltiano»). |
| Miltian | de Miltia | DECISIONS 2026-11-30 | Grupo «Miltian Conflict». |
| Miltian Charter | Carta de Miltia | DECISIONS 2026-11-30 | Grupo «Miltian Charter». nombre descriptivo de una ley. |
| the Charter | la Carta | DECISIONS 2026-11-30 | Grupo «Miltian Charter». |
| Life Recycling Act | Ley de Reciclaje de Vida | DECISIONS 2026-11-30 | nombre descriptivo de una ley. |
| Song of Nephilim | Song of Nephilim | DECISIONS 2026-11-30 | Grupo «Song of Nephilim». es el nombre propio de un lugar de la serie, como «Proto Merkabah»; pero son palabras comunes. |
| Song of Nephilim System | Sistema Song of Nephilim | DECISIONS 2026-11-30 | Grupo «Song of Nephilim». |
| Lost Jerusalem | Jerusalén Perdida | DECISIONS 2026-11-30 | término de la serie hecho de palabras comunes, y «Jerusalén» tiene forma española. |
| Cathedral Ship | Nave Catedral | DECISIONS 2026-11-30 | nombre descriptivo de un lugar. Ojo: también está en «Nombres de sistema». |
| Dock Colony | Colonia Muelle | DECISIONS 2026-11-30 | nombre descriptivo de una zona de la Fundación. Ojo: también está en «Nombres de sistema». |
| Asteroid Lutz | asteroide Lutz | DECISIONS 2026-11-30 | Grupo «Asteroid». lenguaje común; minúscula a media frase (E-59). |
| Asteroid Pleroma | asteroide Pleroma | DECISIONS 2026-11-30 | Grupo «Asteroid». |
| Residential Area | Zona Residencial | DECISIONS 2026-11-30 | Grupo «Zonas del Durandal». lenguaje común; salen en un menú de destinos y en los diálogos (mayúscula en el menú, minúscula a media frase, E-59). |
| Isolation Area | Zona de Aislamiento | DECISIONS 2026-11-30 | Grupo «Zonas del Durandal». |
| Dock Area Station | Estación Zona del Muelle | DECISIONS 2026-11-30 | Grupo «Area Station». carteles del metro de la Fundación; siguen los nombres de las zonas. |
| Subway North City Line | Metro, Línea Ciudad Norte | DECISIONS 2026-11-30 | Grupo «Area Station». |
| Monitoring Room | Sala de Vigilancia | DECISIONS 2026-11-30 | Grupo «Rótulos de lugar». lenguaje común en carteles y diálogos; «monitoreo» sería americano y «monitorización», de España. |
| Realian Infirmary | Enfermería de Realians | DECISIONS 2026-11-30 | Grupo «Rótulos de lugar». |
| Miltia Park | Parque de Miltia | DECISIONS 2026-11-30 | Grupo «Rótulos de lugar». |
| Wells' Aliens | los marcianos de Wells | DECISIONS 2026-11-30 | referencia a H. G. Wells; en español se conocen como «los marcianos» (*La guerra de los mundos*). |
| Foundation | Fundación | DECISIONS 2026-12-01 | zona (rótulos de las salas de los segmentos), como «Fundación Kukai». |
| Roof of the Inn | Azotea de la posada | DECISIONS 2026-12-01 | rótulo de lugar. |
| Cleaners | Tintorería | DECISIONS 2026-12-01 | rótulo de lugar. |
| U-TIC Battleship | Acorazado U-TIC | DECISIONS 2026-12-01 | rótulo de lugar. |
| Department Warehouse | Almacén del departamento | DECISIONS 2026-12-01 | rótulo de lugar. |
| Catapult Deck | Cubierta de la catapulta | DECISIONS 2026-12-01 | rótulo de lugar. |
| Subway Ticket Booth | boletería del metro | DECISIONS 2026-12-01 | rótulo de lugar («Near Subway Ticket Booth» → «Cerca de la boletería del metro»). |
| Shion's Quarters | camarote de Shion | DECISIONS 2026-12-01 | rótulo de lugar en la Woglinde. |

#### Términos de la serie

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Ether | Éter | DECISIONS 2026-11-30 | Término de la serie (las habilidades), pero es una palabra común con traducción directa; la regla traduce el lenguaje común. En los compuestos va el adjetivo «etérico», como en los Xenoblade («Ether Def» → «Def. etérica»). |
| A.I. | IA | DECISIONS 2026-11-30 | Grupo «A.I.». lenguaje común; en español la sigla es «IA». |
| AI | IA | DECISIONS 2026-11-30 | Grupo «A.I.». |
| Unus Mundus Network | Unus Mundus Network | DECISIONS 2026-11-30 | es la forma larga de U.M.N.; si se traduce «Network», la sigla deja de cuadrar. |
| Connection Gear | Connection Gear | DECISIONS 2026-11-30 | término de la serie (el dispositivo para el U.M.N., con modelos como «RIOS 680RR»); por decidir porque son palabras comunes. |
| 100-Series Observational Unit | unidad de observación serie 100 | DECISIONS 2026-11-30 | Grupo «100-Series». lenguaje común; el script lo partió en «100-S» y «Observational Units». |
| Observational Realians | Realians de observación | DECISIONS 2026-11-30 | Grupo «100-Series». |
| Hilbert Effect | efecto Hilbert | DECISIONS 2026-11-30 | lenguaje común con nombre propio, como «efecto Doppler». Ojo: también está en «Nombres de sistema». |
| Zohar Emulator | Emulador Zohar | DECISIONS 2026-11-30 | «Zohar» queda; «Emulator» es lenguaje común. Ojo: también es nombre de carta («Nombres de sistema»). |
| Zohar Project | Proyecto Zohar | DECISIONS 2026-11-30 | Grupo «Zohar Project». lenguaje común. |
| Project Zohar | Proyecto Zohar | DECISIONS 2026-11-30 | Grupo «Zohar Project». |
| elevator | ascensor | DECISIONS 2026-12-04 | También «ascensor de carga»; no «elevador». |
| Segment Address | Segment Address | DECISIONS 2026-11-30 | mecánica de la serie (puertas que se abren con objetos «Segment»); queda en inglés [DECISIONS 2026-12-04]. «No.» → «n.º» también en «Door No. 4» → «puerta n.º 4». |
| Y Data | Datos Y | DECISIONS 2026-11-30 | Grupo «Y Data». lenguaje común con una letra; término de la serie. |
| the Y Data | los Datos Y | DECISIONS 2026-11-30 | Grupo «Y Data». |
| Procurator | procurador | DECISIONS 2026-11-30 | Grupo «Procurator». tipo de A.I. asistente de la U.M.N.; palabra latina con forma española. |
| Procurators | procuradores | DECISIONS 2026-11-30 | Grupo «Procurator». |
| Porter | Porter | DECISIONS 2026-11-30 | Grupo «Porter». tipo de A.I. de la U.M.N.; «portero» o «mozo» confundirían. |
| Porters | Porters | DECISIONS 2026-11-30 | Grupo «Porter». |
| Mail Porter | Porter de correo | DECISIONS 2026-11-30 | Grupo «Porter». |
| Logic Drive | Logic Drive | DECISIONS 2026-11-30 | nombre de un sistema de propulsión; el texto ya lo explica entre paréntesis. |
| EPR Paradox | paradoja EPR | DECISIONS 2026-11-30 | término real de física, con forma española fija. |
| CIC | CIC | DECISIONS 2026-11-30 | Grupo «CIC». es el nombre naval real en español y conserva la sigla. |
| Combat Intelligence Center | Centro de Información y Combate | DECISIONS 2026-11-30 | Grupo «CIC». |
| Rhine Maiden | Rhine Maiden | DECISIONS 2026-11-30 | nombre propio de un desarrollo de Vector, en la línea de «Woglinde» y «Dämmerung»; por decidir porque son palabras comunes. |
| Snake Charmer | Encantador de Serpientes | DECISIONS 2026-11-30 | alias de un hacker en los correos de la U.M.N.; lenguaje común. En femenino donde nombra a Raz como persona [DECISIONS 2026-12-05]. |
| Psychology and Alchemy | Psicología y alquimia | DECISIONS 2026-11-30 | libro real de C. G. Jung con título publicado en español (base de datos de la U.M.N.). |
| Environmental Simulator | Simulador de entornos | DECISIONS 2026-11-30 | Forma larga del EVS («EVS (Simulador de entornos)»); la sigla queda. `max` 23 en el menú de la U.M.N. |
| Objective Mode | Modo Objetivo | DECISIONS 2026-12-01 | modo de una prueba de combate (escenas); nombre de función, con mayúsculas. |
| A-LINE | A-LINE | DECISIONS 2026-12-01 | queda en inglés (escenas). |
| Type-G | Type-G | DECISIONS 2026-12-01 | drones de prueba («Type-G drones» → «drones Type-G»); queda en inglés porque suena más tecnológico. |
| VS Transmit Generator | Generador de Transmisión VS | DECISIONS 2026-12-01 | equipo experimental (correo de la U.M.N.). |
| imaginary machine | máquina imaginaria | DECISIONS 2026-12-01 | U.M.N.; también «imaginary processor» → «procesador imaginario». |
| cluster | clúster | DECISIONS 2026-12-01 | U.M.N. («imaginary machine cluster» → «clúster de máquinas imaginarias»). |
| Mainframe | computadora central | DECISIONS 2026-12-01 | escenas. |
| Aoi Kunoichi | Aoi Kunoichi | DECISIONS 2026-12-01 | nombre propio (U.M.N.). |
| Guncon | Guncon | DECISIONS 2026-12-01 | nombre propio de un periférico (U.M.N.). |

#### Términos de las escenas

Los que decidió el traductor en los lotes de escenas, aprobados en bloque [DECISIONS 2026-12-01].

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Weapons-Grade Realian | Realian de combate | DECISIONS 2026-12-01 | Realians militares; el japonés dice «de uso en combate». |
| Recon Realian | Realian de reconocimiento | DECISIONS 2026-12-01 |  |
| 100-Series Realian | Realian serie 100 | DECISIONS 2026-12-01 | «serie 100» en minúscula a media frase (E-59). |
| 100-Series Observational Realian | Realian de observación serie 100 | DECISIONS 2026-12-01 |  |
| Athens Column | columna Athens | DECISIONS 2026-12-01 | «Athens» queda como nombre propio. |
| Trade column | columna comercial | DECISIONS 2026-12-01 |  |
| hyperspace column | columna de hiperespacio | DECISIONS 2026-12-01 |  |
| Ganymede class | clase Ganímedes | DECISIONS 2026-12-01 |  |
| tramp freighter | carguero de ruta libre | DECISIONS 2026-12-01 |  |
| dock colony | colonia con muelles | DECISIONS 2026-12-01 |  |
| mock-up unit | unidad de simulación | DECISIONS 2026-12-01 |  |
| Dive Unit | unidad de inmersión | DECISIONS 2026-12-01 | También «unidad de inmersión simple». |
| Bypass connection | Conexión de derivación | DECISIONS 2026-12-01 |  |
| co-generator bypass | derivación del cogenerador | DECISIONS 2026-12-01 |  |
| oscillation pulse | pulso de oscilación | DECISIONS 2026-12-01 |  |
| Protection Level | Nivel de protección | DECISIONS 2026-12-01 | «Nivel de protección AAA». |
| Anti-Gnosis Humanoid Weapon System | Sistema de Armas Humanoide Anti-Gnosis | DECISIONS 2026-12-01 | «... KP-X». |
| anti-Gnosis materialization system | sistema de materialización anti-Gnosis | DECISIONS 2026-12-01 |  |
| Enemy sensor system | sistema de detección enemiga | DECISIONS 2026-12-01 |  |
| Startup experiment | experimento de arranque | DECISIONS 2026-12-01 |  |
| Cross-interference | interferencia cruzada | DECISIONS 2026-12-01 |  |
| Attract Inhibitor | Inhibidor de Atracción | DECISIONS 2026-12-01 |  |
| Compass of Order | Brújula del Orden | DECISIONS 2026-12-01 |  |
| Original Zohar | Zohar Original | DECISIONS 2026-12-01 |  |
| Zoar Incident | Incidente de Zoar | DECISIONS 2026-12-01 | «Zoar», como escribe el original (no «Zohar»). |
| Contact Subcommittee | Subcomité de Contacto | DECISIONS 2026-12-01 |  |
| Species Preservation Act | Ley de Preservación de Especies | DECISIONS 2026-12-01 |  |
| Federation Police | Policía de la Federación | DECISIONS 2026-12-01 |  |
| Special Forces | Fuerzas Especiales | DECISIONS 2026-12-01 |  |
| Spec Ops Fleet | Flota de Operaciones Especiales | DECISIONS 2026-12-01 | Con número detrás y sin ordinal: «474th Spec Ops Fleet» → «Flota de Operaciones Especiales 474». |
| Mizrahi Lab | Laboratorio Mizrahi | DECISIONS 2026-12-01 |  |
| environmental bugs | bichos ambientales | DECISIONS 2026-12-01 | Juega con *bug*; como «Bicho Rosa». |
| gate jump | salto por el portal | DECISIONS 2026-12-01 | *gate* → «portal». |
| gate out | salida del portal | DECISIONS 2026-12-01 |  |
| prime directive | directriz primordial | DECISIONS 2026-12-01 |  |
| managing director | director general | DECISIONS 2026-12-01 |  |
| New Year's Eve | Fin de Año | DECISIONS 2026-12-01 |  |
| Section D | sector D | DECISIONS 2026-12-01 | Las demás letras, igual. |
| Master Wilhelm | señor Wilhelm | DECISIONS 2026-12-01 | Como «señor Gaignun». |
| Captain Roman | capitana Roman | DECISIONS 2026-12-01 | Lapis Roman. |

#### Nombres de personaje con palabras comunes

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Great Joe | Gran Joe | DECISIONS 2026-11-30 | apodo de un personaje (44 líneas como nombre de quien habla); «Great» es lenguaje común. |
| Pink Bug | Bicho Rosa | DECISIONS 2026-11-30 | apodo de un personaje (60 líneas como nombre de quien habla); lenguaje común. |
| Temp Person | Temp Person | DECISIONS 2026-11-30 | parece un nombre provisional del equipo de desarrollo (23 líneas como nombre de quien habla); hay que ver en el juego si se muestra antes de traducirlo. |

#### Base (de estos dependen muchos otros)

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| HP | HP | DECISIONS 2026-11-30 | Grupo «HP». son siglas de lenguaje común (PV, PE, PA serían la traducción), pero el HUD del combate y las cartas son texturas que no se traducen y muestran estas siglas; si el texto dijera «PV» no coincidiría con la pantalla. «FHP» se explica en un diálogo como «Frame HP» → «HP del chasis». HP y EP también están en la sección de mayúsculas. |
| EP | EP | DECISIONS 2026-11-30 | Grupo «HP». |
| AP | AP | DECISIONS 2026-11-30 | Grupo «HP». |
| FHP | FHP | DECISIONS 2026-11-30 | Grupo «HP». |
| Tech Attack | Técnica | DECISIONS 2026-11-30 | Grupo «Tech Attack». categoría del menú principal, tutorial, correo y diálogos («Learned Tech Attack»); `exe/SLUS_204#4c88b0` tiene `max` 12 («Técnicas» = 9; «Ataques técnicos» no cabe). |
| Tech Attacks | Técnicas | DECISIONS 2026-11-30 | Grupo «Tech Attack». |
| Skill | Habilidad | DECISIONS 2026-11-30 | Grupo «Skill». menú principal, descripciones de accesorios («Has "EDEF+4" skill») y puntos S.Pts. |
| Skills | Habilidades | DECISIONS 2026-11-30 | Grupo «Skill». |
| E.Pts | Pts.E | DECISIONS 2026-11-30 | Grupo «E.Pts». se repiten en menús, objetos y tutorial; `S.Pts` tiene `max` 5 (`exe/SLUS_204#4c9a24`) y `T.Pts` `max` 7: «Pts.H» y «Pts.T» ocupan 5. «Special Points» (las tres juntas) → «Puntos especiales». |
| T.Pts | Pts.T | DECISIONS 2026-11-30 | Grupo «E.Pts». |
| S.Pts | Pts.H | DECISIONS 2026-11-30 | Grupo «E.Pts». |
| Boost | Impulso | DECISIONS 2026-11-30 | Grupo «Boost». mecánica del combate, se repite en tutorial, accesorios y estados («Block Boost», «Boost +1»). |
| Boost Gauge | Barra de Impulso | DECISIONS 2026-11-30 | Grupo «Boost». |
| Boost Counter | Contador de Impulso | DECISIONS 2026-11-30 | Grupo «Boost». |

#### Estadísticas y atributos

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Phys Atk | Atq. Fís. | DECISIONS 2026-11-30 | Grupo «Estadísticas». se repiten en cientos de descripciones de objetos, estados y habilidades; las abreviaturas deben ser siempre las mismas. «Ether Attack / Ether Defense» (pantalla de estado) → «Ataque etérico / Defensa etérica». |
| Phys Def | Def. Fís. | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Ether Atk | Atq. etérico | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Ether Def | Def. etérica | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Evade | Evasión | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Evasion | Evasión | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Str | Fue. | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Strength | Fuerza | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Critical Hit | Golpe crítico | DECISIONS 2026-11-30 | estado, accesorios y tutorial («Critical Hit Rate Up» → «Más golpes críticos»). «CRTC» (abreviatura en «CRTC Guard», «CRTC Mark») → «CRÍT.». |
| Instant KO | KO instantáneo | DECISIONS 2026-11-30 | Grupo «KO». |
| KO'd | queda KO | DECISIONS 2026-11-30 | Grupo «KO». |
| experience points | puntos de experiencia | DECISIONS 2026-11-30 | Grupo «Experiencia y botín». descripciones de accesorios repetidas en el menú, salas de los segmentos y casino. |
| rare item | objeto raro | DECISIONS 2026-11-30 | Grupo «Experiencia y botín». |
| Bio Type | Tipo Bio | DECISIONS 2026-11-30 | Grupo «Tipos de enemigo». tutorial y decenas de descripciones («against B & G enemies»); las letras coinciden con los iconos del combate (`{1E:3A}`...). |
| Mech Type | Tipo Mec | DECISIONS 2026-11-30 | Grupo «Tipos de enemigo». |
| Gnosis Type | Tipo Gnosis | DECISIONS 2026-11-30 | Grupo «Tipos de enemigo». |
| Non-elemental | No elemental | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». |
| One enemy | Un enemigo | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |
| One ally | Un aliado | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |
| One enemy/ally | Un enemigo o aliado | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |
| All enemies | Todos los enemigos | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |
| All allies | Todos los aliados | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |
| 1x per battle | 1 vez por combate | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |
| 1x only | 1 sola vez | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |

#### Estados

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Attack Disabled | Ataque anulado | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Attack Poison | Veneno de ataque | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Ether Poison | Veneno etérico | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| EP Overconsumption | Sobreconsumo de EP | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| HP Half | HP a la mitad | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| AP Half | AP a la mitad | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Block Boost | Impulso bloqueado | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Ether Bomb | Bomba etérica | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Phys Atk Down | Atq. Fís. bajo | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». estados y accesorios que los previenen; el adjetivo concuerda con la estadística. |
| Phys Def Down | Def. Fís. baja | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». |
| Ether Atk Down | Atq. etérico bajo | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». |
| Evade Down | Evasión baja | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». |
| Dexterity Down | Destreza baja | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». |
| Phys Atk Up | Atq. Fís. alto | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». |
| Phys Def Up | Def. Fís. alta | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». |
| Evade Up | Evasión alta | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». |
| Dexterity Up | Destreza alta | DECISIONS 2026-11-30 | Grupo «Estados de subida y bajada». |
| Focus Phys Atk | Foco en Atq. Fís. | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». estados del combate repetidos en descripciones («"Veil" support effect»). «ST» (estado) → «estado» en las descripciones. «AP MAX» está en `CAPS_UI`. |
| Focus Phys Def | Foco en Def. Fís. | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Focus Ether Atk | Foco en Atq. etérico | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Focus Ether Def | Foco en Def. etérica | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Speed 25 | Velocidad 25 | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Speed 50 | Velocidad 50 | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| AP MAX | AP MÁX. | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Auto Revive | Revivir auto. | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Recovery x2 | Recuperación x2 | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| ST Lock | Bloqueo de estado | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Ether Shield | Escudo etérico | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Anti-Veil | Antivelo | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| MOMO Guard | Protege a MOMO | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| CRTC Mark | Marca CRÍT. | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Ether Crash | Colapso etérico | DECISIONS 2026-11-30 | Grupo «Estados del A.G.W.S.». |
| Armor Failure | Fallo de blindaje | DECISIONS 2026-11-30 | Grupo «Estados del A.G.W.S.». |
| Power Loss | Sin energía | DECISIONS 2026-11-30 | Grupo «Estados del A.G.W.S.». |
| Engine Stop | Motor parado | DECISIONS 2026-11-30 | Grupo «Estados del A.G.W.S.». |
| Pilot Confusion | Piloto confundido | DECISIONS 2026-11-30 | Grupo «Estados del A.G.W.S.». |
| Pilot Sleep | Piloto dormido | DECISIONS 2026-11-30 | Grupo «Estados del A.G.W.S.». |
| Pilot KO | Piloto KO | DECISIONS 2026-11-30 | Grupo «Estados del A.G.W.S.». |
| Poison Guard | Antiveneno | DECISIONS 2026-11-30 | Grupo «X Guard». serie de 20 nombres con la misma regla («Prevents "X"»). |
| Sleep Guard | Antisueño | DECISIONS 2026-11-30 | Grupo «X Guard». |
| KO Guard | Anti-KO | DECISIONS 2026-11-30 | Grupo «X Guard». |
| Slow Guard | Antilentitud | DECISIONS 2026-11-30 | Grupo «X Guard». |
| Lost Guard | Antipérdida | DECISIONS 2026-11-30 | Grupo «X Guard». |
| Bind Guard | Antiatadura | DECISIONS 2026-11-30 | Grupo «X Guard». |
| Stop Guard | Antiparo | DECISIONS 2026-11-30 | Grupo «X Guard». |
| Confusion Guard | Anticonfusión | DECISIONS 2026-11-30 | Grupo «X Guard». |
| AP Guard | Anti-AP | DECISIONS 2026-11-30 | Grupo «X Guard». |
| EP Guard | Anti-EP | DECISIONS 2026-11-30 | Grupo «X Guard». |
| PATK Guard | Anti-ATQF | DECISIONS 2026-11-30 | Grupo «X Guard». |
| PDEF Guard | Anti-DEFF | DECISIONS 2026-11-30 | Grupo «X Guard». |
| EATK Guard | Anti-ATQE | DECISIONS 2026-11-30 | Grupo «X Guard». |
| EVA Guard | Anti-EVA | DECISIONS 2026-11-30 | Grupo «X Guard». |
| DEX Guard | Anti-DES | DECISIONS 2026-11-30 | Grupo «X Guard». |
| CRTC Guard | Anti-CRÍT. | DECISIONS 2026-11-30 | Grupo «X Guard». |
| A-Poison Guard | Antiveneno de ataque | DECISIONS 2026-11-30 | Grupo «X Guard». |
| EP Double Guard | Antisobreconsumo | DECISIONS 2026-11-30 | Grupo «X Guard». |
| Special Guard | Antiespecial | DECISIONS 2026-11-30 | Grupo «X Guard». |
| All Guard | Protección total | DECISIONS 2026-11-30 | Grupo «X Guard». |

#### Menús y categorías

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Battle Formation | Formación | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Game Options | Opciones | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Special Items | Objetos especiales | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Engine Unit | Unidad motriz | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| L. Shoulder | Hombro izq. | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| R. Shoulder | Hombro der. | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| L. Arm | Brazo izq. | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| R. Arm | Brazo der. | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| Lft. Arm | Brazo izq. | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| L. Alt | Alt. izq. | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| R. Alt | Alt. der. | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| Lft. Alt | Alt. izq. | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| [ETHER] | [ÉTER] | DECISIONS 2026-11-30 | Grupo «Comandos del combate». tutorial (`think001`, `think004`) y descripciones de armas («W-ACT»). |
| [ITEM] | [OBJETO] | DECISIONS 2026-11-30 | Grupo «Comandos del combate». |
| [MOVE] | [MOVER] | DECISIONS 2026-11-30 | Grupo «Comandos del combate». |
| [GUARD] | [DEFENSA] | DECISIONS 2026-11-30 | Grupo «Comandos del combate». |
| [A.G.W.S.] | [A.G.W.S.] | DECISIONS 2026-11-30 | Grupo «Comandos del combate». |
| W-ACT | W-ACT | DECISIONS 2026-11-30 | Grupo «Comandos del combate». |
| W-Item | Objeto W | DECISIONS 2026-11-30 | Grupo «Comandos del combate». |
| Normal Attack | Ataque normal | DECISIONS 2026-11-30 | Grupo «Comandos del combate». |
| sub-menu | submenú | DECISIONS 2026-11-30 | Grupo «Comandos del combate». |
| Group Turn Window | Ventana de turnos del grupo | DECISIONS 2026-11-30 | Grupo «Interfaz del combate». tutorial, correo de ayuda y menú de técnicas. Se dejan las siglas GTW, HI, LW y SPEED porque parecen rótulos gráficos; confirmar en el juego. |
| GTW | GTW | DECISIONS 2026-11-30 | Grupo «Interfaz del combate». |
| Event Slot | Casilla de evento | DECISIONS 2026-11-30 | Grupo «Interfaz del combate». |
| HI Slot | Casilla HI | DECISIONS 2026-11-30 | Grupo «Interfaz del combate». |
| LW Slot | Casilla LW | DECISIONS 2026-11-30 | Grupo «Interfaz del combate». |
| SPEED | SPEED | DECISIONS 2026-11-30 | Grupo «Interfaz del combate». |
| Plug-in | Complemento | DECISIONS 2026-11-30 | Grupo «Plug-in». menú de la U.M.N., correo, diálogos y objetos de evento. `max`: `tec/umn` 31 (los dos últimos: 23 y 24), «Vaporizer Plug-in» en `evtitem` 25 (23). |
| Plug-in Module | Módulo de complementos | DECISIONS 2026-11-30 | Grupo «Plug-in». |
| Mail Plug-in | Complemento de correo | DECISIONS 2026-11-30 | Grupo «Plug-in». |
| Database Plug-in | Complemento de base de datos | DECISIONS 2026-11-30 | Grupo «Plug-in». |
| Vaporizer Plug-in | Complemento vaporizador | DECISIONS 2026-11-30 | Grupo «Plug-in». |
| Code Disarm Key Plug-in | Complemento descifrador | DECISIONS 2026-11-30 | Grupo «Plug-in». |
| Code Disarm Key Support Plug-in | Compl. apoyo descifrador | DECISIONS 2026-11-30 | Grupo «Plug-in». |
| Environmental Simulator | Simulador de entornos | DECISIONS 2026-11-30 | Grupo «U.M.N.: servicios». |
| Memory Card | Memory Card | DECISIONS 2026-11-30 | Grupo «Memory Card y botones». unas 40 cadenas de guardado, opciones, tutorial y ayuda de Xeno Card. Se dejan «Memory Card (PS2)» y «MEMORY CARD» como marca de Sony. `max` 23 en las ranuras (20). |
| Hard Disk Drive | disco duro | DECISIONS 2026-11-30 | Grupo «Memory Card y botones». |
| ○ Button | botón ○ | DECISIONS 2026-11-30 | Grupo «Memory Card y botones». |
| SELECT Button | botón SELECT | DECISIONS 2026-11-30 | Grupo «Memory Card y botones». |
| R1 Button | botón R1 | DECISIONS 2026-11-30 | Grupo «Memory Card y botones». |
| Directional Button | botones de dirección | DECISIONS 2026-11-30 | Grupo «Memory Card y botones». |
| save point | punto de guardado | DECISIONS 2026-11-30 | diálogos y descripciones de objetos («Save Points only»). |
| Main Menu | Menú | DECISIONS 2026-12-01 | U.M.N. |

#### Objetos

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Med Kit | Botiquín | DECISIONS 2026-11-30 | Grupo «Med Kit». menú, diálogos, correo de inversiones y premio del casino. |
| Med Kit S | Botiquín S | DECISIONS 2026-11-30 | Grupo «Med Kit». |
| Med Kit DX | Botiquín DX | DECISIONS 2026-11-30 | Grupo «Med Kit». |
| Med Kit MAX | Botiquín MAX | DECISIONS 2026-11-30 | Grupo «Med Kit». |
| Ether Pack | Paquete etérico | DECISIONS 2026-11-30 | menú, correo y casino. |
| Revive DX | Reanimador DX | DECISIONS 2026-11-30 | Grupo «Curativos». |
| Cure-All | Panacea | DECISIONS 2026-11-30 | Grupo «Curativos». |
| Rejuvenator | Rejuvenecedor | DECISIONS 2026-11-30 | Grupo «Curativos». |
| Antidote | Antídoto | DECISIONS 2026-11-30 | Grupo «Curativos». |
| Neuro Stim | Neuroestimulante | DECISIONS 2026-11-30 | Grupo «Curativos». |
| Hemlock | Cicuta | DECISIONS 2026-11-30 | Grupo «Curativos». |
| Stim DX | Estimulante DX | DECISIONS 2026-11-30 | Grupo «Stim». |
| Speed Stim | Acelerador | DECISIONS 2026-11-30 | Grupo «Stim». |
| Speed Stim SX | Acelerador SX | DECISIONS 2026-11-30 | Grupo «Stim». |
| Speed Stim DX | Acelerador DX | DECISIONS 2026-11-30 | Grupo «Stim». |
| Escape Pack | Kit de escape | DECISIONS 2026-11-30 | Grupo «Escape Pack». tutorial («use either an "Escape Pack"…»), casino y menú; Booster Pack (objeto) y Boost Pack (accesorio) deben distinguirse entre sí y del sobre de cartas. |
| Bio Sphere | Biosfera | DECISIONS 2026-11-30 | Grupo «Escape Pack». |
| Booster Pack | Kit de Impulso | DECISIONS 2026-11-30 | Grupo «Escape Pack». |
| Boost Pack | Módulo de Impulso | DECISIONS 2026-11-30 | Grupo «Escape Pack». |
| Thief Ring | Anillo ladrón | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». cada uno aparece en dos o tres lugares (salas de los segmentos, casino, diálogos de premio y menú). «Rod» (armas de MOMO) → «Vara» en toda la serie. |
| Double Buster | Destructor doble | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Trauma Plate | Placa antitrauma | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Samurai Heart | Corazón samurái | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Speed Shoes | Zapatos veloces | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Angel Ring | Anillo de ángel | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| W Hammer Rod | Vara Martillo W | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Coat・Ice | Capa・Hielo | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Coat・Lightning | Capa・Rayo | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Golden Dice | Dados dorados | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Bravesoul | Alma valiente | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Yamato Belt | Cinturón Yamato | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Hunter Goggle | Lentes de cazador | DECISIONS 2026-12-04 | Grupo «Accesorios de las salas». |
| Swimsuit | Traje de baño | DECISIONS 2026-11-30 | Grupo «Accesorios de las salas». |
| Mission Key | Llave de misión | DECISIONS 2026-11-30 | Grupo «Objetos clave». objetos de evento (`max` 31 a 45, todos caben) nombrados en diálogos. «Jugo» se usa en América y «zumo» en España; «jugo» se entiende en todas partes, pero el usuario decide. |
| Master Key | Llave maestra | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Card No. 3 | Tarjeta núm. 3 | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| U-TIC Card | Tarjeta U-TIC | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Disarm Key | Llave de desbloqueo | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Armory Key | Llave de la armería | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Crewman's Key | Llave del tripulante | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Hazardous Area Map | Mapa de zonas peligrosas | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Fish Detector | Detector de peces | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Engagement Ring | Anillo de compromiso | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Flower Seed | Semilla de flor | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Maintenance Data | Datos de mantenimiento | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| S. Carrot Juice | Jugo S. de zanahoria | DECISIONS 2026-11-30 | Grupo «Objetos clave». |
| Segment File | Archivo segm. | DECISIONS 2026-11-30 | objeto de evento con `max` 15 (13), menú y diálogos; va abreviado también en los diálogos [DECISIONS 2026-12-04]. |
| Decoder | Decodificador | DECISIONS 2026-11-30 | serie numerada de objetos de evento (`max` 30; 16). |
| Robot Part | Pieza de robot | DECISIONS 2026-11-30 | objetos de evento y salas de los segmentos (el original alterna «Part» y «Parts»; se unifica). `max`: «Left Arm» 31 y la propuesta ocupa 31 justo; las demás caben. |
| Battle Passport | Pase de combate | DECISIONS 2026-11-30 | Grupo «Pases». objetos de evento (`max` 24 a 36, caben) y diálogos de los minijuegos. |
| Card Passport | Pase de cartas | DECISIONS 2026-11-30 | Grupo «Pases». |
| Casino Passport | Pase del casino | DECISIONS 2026-11-30 | Grupo «Pases». |
| Drill Passport | Pase del taladro | DECISIONS 2026-11-30 | Grupo «Pases». |
| Design sketch | Boceto de diseño | DECISIONS 2026-11-30 | serie numerada de premios del casino (`max` 39; 20). |
| coins | fichas | DECISIONS 2026-11-30 | Grupo «Coins». casino, póker de la galería y diálogos; «G» es la moneda y queda igual. |
| Driller Game | Driller Game | DECISIONS 2026-11-30 | Nombre del minijuego de perforación; queda en inglés por el guiño a *Mr. Driller* («¿Terminar el Driller Game?»). |
| Mr. Driller | Mr. Driller | DECISIONS 2026-11-30 | Como pide Holgar que lo llamen; título de un juego real de Namco. |
| Drill Key | Llave del taladro | DECISIONS 2026-11-30 | Objeto de evento del minijuego (`max` 39). |
| Robot Part | Pieza de robot | DECISIONS 2026-12-01 | «Robot Part(s) Head/Body/Right Arm/Left Arm/Right Leg/Left Leg» → «Pieza de robot: cabeza / torso / brazo derecho / brazo izquierdo / pierna derecha / pierna izquierda», también en los objetos de evento (máx. 29 a 35 bytes). |

#### Xeno Card

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Standby Area | Zona de espera | DECISIONS 2026-11-30 | Grupo «Zonas de Xeno Card». |
| Situation Area | Zona de situación | DECISIONS 2026-11-30 | Grupo «Zonas de Xeno Card». |
| battle card | carta de batalla | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». ayuda, textos de cartas, casino, objetos de evento y diálogos. `max` 18 en `exe/OV10#a4ccf5` y `#a4cd0d` («Card Pack #821»): «Sobre de cartas #821» ocupa 20; ahí iría «Sobre #821» (10). |
| event card | carta de evento | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| situation card | carta de situación | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| weapon card | carta de arma | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| special card | carta especial | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| Starter Set | Mazo de inicio | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| Card Pack | Sobre de cartas | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| booster pack | sobre | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| PM Card | Carta PM | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| Promotional Card | Carta promocional | DECISIONS 2026-11-30 | Grupo «Cartas de Xeno Card». |
| Draw Phase | Fase de robo | DECISIONS 2026-11-30 | Grupo «Fases de Xeno Card». ayuda, mensajes y textos de cartas. `max` 18 en «１P Draw Phase» y siguientes: caben «１P Fase de robo» (16), «…de evento» y «…de ajuste» (18); las demás necesitan «F.» («１P F. movimiento», «１P F. despliegue», «１P F. de bloqueo», «１P F. de batalla», 17). |
| Move Phase | Fase de movimiento | DECISIONS 2026-11-30 | Grupo «Fases de Xeno Card». |
| Set Phase | Fase de despliegue | DECISIONS 2026-11-30 | Grupo «Fases de Xeno Card». |
| Event Phase | Fase de evento | DECISIONS 2026-11-30 | Grupo «Fases de Xeno Card». |
| Block Phase | Fase de bloqueo | DECISIONS 2026-11-30 | Grupo «Fases de Xeno Card». |
| Battle Phase | Fase de batalla | DECISIONS 2026-11-30 | Grupo «Fases de Xeno Card». |
| Adjust Phase | Fase de ajuste | DECISIONS 2026-11-30 | Grupo «Fases de Xeno Card». |
| ATK | ATK | DECISIONS 2026-11-30 | Grupo «Reglas de Xeno Card». ayuda y textos de cartas. ATK, HP y la marca E se dejan porque están impresos en las cartas (textura). |
| down mark | marca de derribo | DECISIONS 2026-11-30 | Grupo «Reglas de Xeno Card». |
| E mark | marca E | DECISIONS 2026-11-30 | Grupo «Reglas de Xeno Card». |
| event block | bloqueo de evento | DECISIONS 2026-11-30 | Grupo «Reglas de Xeno Card». |
| 2-Player Battle | Duelo de 2 jugadores | DECISIONS 2026-11-30 | Grupo «Modos de Xeno Card». |
| 2P Battle | Duelo 2P | DECISIONS 2026-11-30 | Grupo «Modos de Xeno Card». |
| Swim Suit Shion | Shion en traje de baño | DECISIONS 2026-12-01 | nombre de carta; igual «Swim Suit MOMO» → «MOMO en traje de baño». |
| Civilian Child | Niño civil | DECISIONS 2026-12-01 | nombre de carta. |
| Civilian Boy | Chico civil | DECISIONS 2026-12-01 | nombre de carta. |
| Civilian Female | Mujer civil | DECISIONS 2026-12-01 | nombre de carta. |
| Civilian Male | Hombre civil | DECISIONS 2026-12-01 | nombre de carta. |
| Security Guard | Guardia de seguridad | DECISIONS 2026-12-01 | nombre de carta. |
| Realian Male | Realian (hombre) | DECISIONS 2026-12-01 | nombre de carta; «Realian Female» → «Realian (mujer)». |
| Combat Realian M | Realian de combate (hombre) | DECISIONS 2026-12-01 | nombre de carta; «Combat Realian F» → «Realian de combate (mujer)». La palabra entera, porque «M» ya es una letra de tipo. |
| Gov't Realian | Realian del gobierno | DECISIONS 2026-12-01 | nombre de carta. |
| 100 Series | Serie 100 | DECISIONS 2026-12-01 | nombre de carta. |
| Third Armament | Tercer armamento | DECISIONS 2026-12-01 | nombre de carta. |
| H, R, M, G | H, R, M, G | DECISIONS 2026-12-01 | letras de tipo de las cartas (Humano, Realian, Mec, Gnosis): coinciden con el español y quedan igual. |

#### Técnicas y éteres nombrados en diálogos

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Star Wind | Viento Estelar | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». se aprenden o se nombran en diálogos y en el tutorial («Learned Ether, "Star Wind."», «Shion's "Goodbye"») y están en los menús o en el combate. Los demás nombres de técnicas, éteres y accesorios salen una sola vez y se traducen en su lote con la misma regla (lenguaje común se traduce; nombres inventados como «Medica» quedan). |
| Starlight | Luz Estelar | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| Magic Caster | Lanzamagia | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| MOMO's Kiss | Beso de MOMO | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| Dark Scepter | Cetro Oscuro | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| Soul Rhapsody | Rapsodia del Alma | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| Lightning Blast | Estallido Relámpago | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| Spell Ray | Rayo Hechizo | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| Laser Blade | Hoja Láser | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| Transfiguration | Transfiguración | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |

#### Enemigos

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Cerberus | Cerbero | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». los mismos nombres son enemigos del combate y cartas de Xeno Card (y algunos salen en el correo). Los nombres propios (Tiamat, Azazel, Jaldabaoth...) quedan. |
| Minotaur | Minotauro | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Unicorn | Unicornio | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Gargoyle | Gárgola | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Golem | Gólem | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Ogre | Ogro | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Fairy | Hada | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Lizardman | Hombre lagarto | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Dragon | Dragón | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Demon | Demonio | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Basilisk | Basilisco | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Manticore | Mantícora | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Cyclops | Cíclope | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Troll | Trol | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Wyrm | Sierpe | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Drone | Dron | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| U-TIC Soldier | Soldado U-TIC | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Fed. Soldier | Soldado Fed. | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Goblin | Goblin | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Kobold | Kobold | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Gremlin | Gremlin | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |
| Bugbear | Bugbear | DECISIONS 2026-11-30 | Grupo «Enemigos con nombre común». |

#### Ataques enemigos y efectos del combate

Nombres de los ataques enemigos y de sus efectos (`think/`), del piloto. «Demonic Gaze - Mist» → «Mirada demoníaca: Niebla».

| Inglés | Español | Fuente | Nota |
|---|---|---|---|
| Hyper-rocket Launcher | Hipercohetes | DECISIONS 2026-12-01 | |
| Hyper-grenade | Hipergranada | DECISIONS 2026-12-01 | |
| Rapid Beam Gun | Pistola de rayos rápida | DECISIONS 2026-12-05 | |
| Laser Rifle | Rifle láser | DECISIONS 2026-12-01 | |
| Sonic Shot | Disparo sónico | DECISIONS 2026-12-01 | |
| Sonic Buster | Destructor sónico | DECISIONS 2026-12-01 | |
| Rocket Blaster | Cohete explosivo | DECISIONS 2026-12-01 | |
| Heart Shot Punch | Puñetazo al corazón | DECISIONS 2026-12-01 | |
| Gambler | Tahúr | DECISIONS 2026-12-01 | |
| Soul Crusher | Triturador de almas | DECISIONS 2026-12-01 | |
| Steel Press | Prensa de acero | DECISIONS 2026-12-01 | |
| Steel Crusher | Triturador de acero | DECISIONS 2026-12-01 | |
| Cerebration | Cerebración | DECISIONS 2026-12-01 | |
| Bloodlust | Sed de sangre | DECISIONS 2026-12-01 | |
| Power Sword | Espada de poder | DECISIONS 2026-12-01 | |
| Speed Sword | Espada veloz | DECISIONS 2026-12-01 | |
| Ice Brand | Filo de hielo | DECISIONS 2026-12-01 | |
| Necrolatry | Necrolatría | DECISIONS 2026-12-01 | |
| Hell Pyre | Pira infernal | DECISIONS 2026-12-01 | |
| Demon's Blood | Sangre de demonio | DECISIONS 2026-12-01 | |
| Cursed Chain | Cadena maldita | DECISIONS 2026-12-01 | |
| Blood of Hades | Sangre de Hades | DECISIONS 2026-12-01 | |
| Mark of Hades | Marca de Hades | DECISIONS 2026-12-01 | |
| Venom Claw | Garra venenosa | DECISIONS 2026-12-01 | |
| Death Spell | Hechizo de muerte | DECISIONS 2026-12-01 | |
| Blood Boil | Ebullición de sangre | DECISIONS 2026-12-01 | |
| Fury Rage | Furia desatada | DECISIONS 2026-12-01 | |
| Time Slip | Salto temporal | DECISIONS 2026-12-01 | |
| Temptation | Tentación | DECISIONS 2026-12-01 | |
| Abyss | Abismo | DECISIONS 2026-12-01 | |
| Ruby Fist | Puño rubí | DECISIONS 2026-12-01 | |
| Phoenix Wing | Ala de fénix | DECISIONS 2026-12-01 | |
| Demonic Gaze | Mirada demoníaca | DECISIONS 2026-12-01 | |
| Fallen Angel | Ángel caído | DECISIONS 2026-12-01 | |
| Spirit Rage | Furia espiritual | DECISIONS 2026-12-01 | |
| Demonic Illusion | Ilusión demoníaca | DECISIONS 2026-12-01 | |
| Swarm | Enjambre | DECISIONS 2026-12-01 | |
| Column of Light | Columna de luz | DECISIONS 2026-12-01 | |
| Shadow Rain | Lluvia de sombras | DECISIONS 2026-12-01 | |
| Dark Omen | Mal presagio | DECISIONS 2026-12-01 | |
| White Light | Luz blanca | DECISIONS 2026-12-01 | |
| Tremors | Temblor | DECISIONS 2026-12-01 | |
| Relief Goods | Suministros de emergencia | DECISIONS 2026-12-01 | |
| Amalthea | Amaltea | DECISIONS 2026-12-01 | |
| Armor failure | Fallo de blindaje | DECISIONS 2026-12-01 | |
| Focus Ether atk | Concentra Atq. etérico | DECISIONS 2026-12-01 | |
| Focus Phys atk | Concentra Atq. Fís. | DECISIONS 2026-12-01 | |
| Engine stop | Motor detenido | DECISIONS 2026-12-01 | |
| HP reverse | Inversión de HP | DECISIONS 2026-12-01 | |
| HP drain | Absorción de HP | DECISIONS 2026-12-01 | |
| EP drain | Absorción de EP | DECISIONS 2026-12-01 | |
| Pilot sleep | Piloto dormido | DECISIONS 2026-12-01 | |
| Push to the rear row | Empuja a la fila trasera | DECISIONS 2026-12-01 | |
| Beam Shield | Escudo de rayos | DECISIONS 2026-12-05 | |
| Strategic positioning | Posicionamiento estratégico | DECISIONS 2026-12-01 | |

### Rótulos de menú

Palabras sueltas de los menús, el combate y Xeno Card que también salen como palabras comunes en los diálogos («All», «Fire», «Hand»). Valen en los menús, el combate y las cartas; en un diálogo se traducen según el sentido. `loc.py` no las comprueba solo (la cabecera no empieza por «Inglés»): los lotes de interfaz, combate y cartas las consultan aquí.

#### Lugares

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Bridge | Puente | DECISIONS 2026-11-30 | Grupo «Zonas del Durandal». |
| Hangar | Hangar | DECISIONS 2026-11-30 | Grupo «Zonas del Durandal». |
| Park | Parque | DECISIONS 2026-11-30 | Grupo «Zonas del Durandal». |
| Dock | Muelle | DECISIONS 2026-11-30 | Grupo «Zonas del Durandal». |
| Forest | Bosque | DECISIONS 2026-11-30 | Grupo «Rótulos de lugar». |
| Church | Iglesia | DECISIONS 2026-11-30 | Grupo «Rótulos de lugar». |
| Lab | Lab. | DECISIONS 2026-12-01 | pantalla de guardado (`endou/savemap`), abreviado como el original; máx. 32 bytes. |
| ShionRm. | Hab. Shion | DECISIONS 2026-12-01 | pantalla de guardado. |
| CrewQtr | Cam. tripul. | DECISIONS 2026-12-01 | pantalla de guardado. |
| ComCtr | Ctro. Com. | DECISIONS 2026-12-01 | pantalla de guardado. |
| CmdCtr | Ctro. Mando | DECISIONS 2026-12-01 | pantalla de guardado. |
| Enc. | Encéf. | DECISIONS 2026-12-01 | pantalla de guardado. |
| U-TIC BS | Acor. U-TIC | DECISIONS 2026-12-01 | pantalla de guardado. |
| P.M. | P. Miltia | DECISIONS 2026-12-01 | pantalla de guardado (Miltia Park). |
| Respite | Descanso | DECISIONS 2026-12-01 | pantalla de guardado. |

#### Términos de la serie

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Hydra | Hidra | DECISIONS 2026-11-30 | el correo explica que es el dragón de nueve cabezas de la mitología griega, que en español es la Hidra. Ojo: también está en «Nombres de sistema». |

#### Base (de estos dependen muchos otros)

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Lv | Nv. | DECISIONS 2026-11-30 | nombres de cartas («Lv 1 Shion», 12 cartas) y mensajes de Xeno Card («Please select a Lv10 Shion», `max` 34); «Nv.» es la abreviatura usual de «nivel». |

#### Estadísticas y atributos

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Dexterity | Destreza | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Agility | Agilidad | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Speed | Velocidad | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| Vitality | Vitalidad | DECISIONS 2026-11-30 | Grupo «Estadísticas». |
| KO | KO | DECISIONS 2026-11-30 | Grupo «KO». estados, accesorios y mensajes del combate; «KO» es de uso común en español. |
| Slash | Corte | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». descripciones de armas, técnicas y éteres («Single/Line/Pierce»). El tipo de daño «Beam» → «Láser» para que «Rayo» quede para Lightning; fuera del tipo, *beam* va «de rayos» [DECISIONS 2026-12-05]. Las letras de daño se adaptan [DECISIONS 2026-12-01]: «B-type, L-type, I-type, F-type» → «de tipo L, R, H, F» (Láser, Rayo, Hielo, Fuego), y las etiquetas de los ataques enemigos (`think`), igual: «E/B» → «E/L», «E/L» → «E/R», «E/I» → «E/H», «E/F» → «E/F», «E/Sp» → «E/Esp»; E = Éter y P = Físico quedan; «S» («P/S», «E/B/S») queda igual hasta saber qué tipo es (PENDING.md). Abreviaturas del combate («Slsh, Prce, Hit, Beam, Sprt, Ltng, Fire, Ice», 4 letras) → «Cort., Perf., Golpe, Láser, Esp., Rayo, Fuego, Hielo» (ancho sin medir, T-3). |
| Pierce | Perforación | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». |
| Hit | Golpe | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». |
| Beam | Láser | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». Solo el tipo de daño: en nombres y descripciones, «de rayos» [DECISIONS 2026-12-05]. |
| Spirit | Espíritu | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». |
| Lightning | Rayo | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». |
| Fire | Fuego | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». |
| Ice | Hielo | DECISIONS 2026-11-30 | Grupo «Tipos de ataque». |
| Near | Cerca | DECISIONS 2026-11-30 | Grupo «Alcance». rótulos del combate y todas las descripciones de armas y técnicas. «Far» (cámara) → «Lejos». |
| Line | Línea | DECISIONS 2026-11-30 | Grupo «Alcance». |
| Air | Aire | DECISIONS 2026-11-30 | Grupo «Alcance». |
| Self | Uno mismo | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». son cientos de descripciones de objetos, éteres y técnicas de `exe/OV01`; repetidas igual se leen como una tabla. |
| Single | Uno | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |
| All | Todos | DECISIONS 2026-11-30 | Grupo «Fórmulas de las descripciones». |

#### Estados

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Poison | Veneno | DECISIONS 2026-11-30 | Grupo «Estados alterados». cada uno aparece como estado, en «Prevents "X"» de su accesorio y en los análisis del combate (`think`). |
| Slow | Lentitud | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Stop | Paro | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Sleep | Sueño | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Confusion | Confusión | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Curse | Maldición | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Bind | Atadura | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Lost | Pérdida | DECISIONS 2026-11-30 | Grupo «Estados alterados». En Xeno Card, la pila «Lost» es «Pérdidas». |
| Reverse | Inversión | DECISIONS 2026-11-30 | Grupo «Estados alterados». |
| Safety | Seguridad | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Veil | Velo | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Chivalry | Caballerosidad | DECISIONS 2026-11-30 | Grupo «Estados de apoyo». |
| Wear | Desgaste | DECISIONS 2026-11-30 | Grupo «Estados del A.G.W.S.». estados, munición que los causa y accesorios que los previenen. `exe/OV01#a43ce8` («Unable to move due to "Power Loss"») tiene `max` 34: «Inmóvil por «Sin energía»» ocupa 29; «Pérdida de energía» no cabe en esa frase. |

#### Menús y categorías

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Items | Objetos | DECISIONS 2026-11-30 | Grupo «Categorías del menú». menú principal, tienda, equipo y correo. Las combinaciones siguen la regla («Character Weapons» → «Armas de personaje», «A.G.W.S. Ammo» → «Munición de A.G.W.S.»). `max`: «Items List» 11 («Objetos»), «Combatant» 19, «Bullet» 7 («Balas»). |
| Characters | Personajes | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Combatant | Combatiente | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Reserve | Reserva | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Weapons | Armas | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Accessories | Accesorios | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Ammo | Munición | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Accessory | Accesorio | DECISIONS 2026-11-30 | Grupo «Categorías del menú». |
| Frame | Chasis | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». tienda, menú de equipo y correo; «FHP» es el HP del chasis. |
| Generator | Generador | DECISIONS 2026-11-30 | Grupo «Partes del A.G.W.S.». |
| Mail | Correo | DECISIONS 2026-11-30 | Grupo «U.M.N.: servicios». menú de la U.M.N., correo y diálogos («Exit the EVS (Environmental Simulator)?»). `max`: «Environmental Simulator» 23 (20); `exe/OV02#a12268` «Mail» tiene `max` 4 y «Correo» no cabe: ver en el juego si es un rótulo de la fuente de títulos (se dejaría «Mail» solo ahí, o una abreviatura). |
| Database | Base de datos | DECISIONS 2026-11-30 | Grupo «U.M.N.: servicios». |
| Keywords | Palabras clave | DECISIONS 2026-11-30 | Grupo «U.M.N.: servicios». |

#### Objetos

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Revive | Reanimador | DECISIONS 2026-11-30 | Grupo «Curativos». Revive y Cure-All se repiten en menú, casino, correo y cartas; el resto completa la serie. |
| Stim | Estimulante | DECISIONS 2026-11-30 | Grupo «Stim». menú, diálogos, salas de los segmentos, casino y cartas. |
| G | G | DECISIONS 2026-11-30 | Grupo «Coins». |
| Drill | taladro | DECISIONS 2026-11-30 | La máquina del Driller Game. |

#### Xeno Card

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Deck | Mazo | DECISIONS 2026-11-30 | Grupo «Zonas de Xeno Card». ayuda, mensajes y textos de las 148 cartas. `max` 11 en «Deck» y «Junk» (4 y 8). |
| Hand | Mano | DECISIONS 2026-11-30 | Grupo «Zonas de Xeno Card». |
| Junk | Chatarra | DECISIONS 2026-11-30 | Grupo «Zonas de Xeno Card». |
| Battlefield | Campo de batalla | DECISIONS 2026-11-30 | Grupo «Zonas de Xeno Card». |
| Field | Campo | DECISIONS 2026-11-30 | Grupo «Zonas de Xeno Card». |
| Exhibition | Exhibición | DECISIONS 2026-11-30 | Grupo «Modos de Xeno Card». menú, ayuda y correo. |
| Tournament | Torneo | DECISIONS 2026-11-30 | Grupo «Modos de Xeno Card». |
| Tutorial | Tutorial | DECISIONS 2026-11-30 | Grupo «Modos de Xeno Card». |
| Saber | Sable | DECISIONS 2026-12-01 | arma (carta). |
| Cannon | Cañón | DECISIONS 2026-12-01 | arma (carta). |
| Shield | Escudo | DECISIONS 2026-12-01 | arma (carta). |
| Battle Suit | Traje de combate | DECISIONS 2026-12-01 | arma (carta). |
| Missile Pod | Lanzamisiles | DECISIONS 2026-12-01 | arma (carta). |
| Handgun | Pistola | DECISIONS 2026-12-01 | arma (carta). |
| Rocket | Cohete | DECISIONS 2026-12-01 | arma (carta). |
| Eyeglasses | Anteojos | DECISIONS 2026-12-01 | arma (carta); E-12. |
| Aird | Aird | DECISIONS 2026-12-01 | arma (carta); queda igual, como «Rifle». |
| cost | costo | DECISIONS 2026-12-01 | regla de Xeno Card («without cost» → «sin costo»). |
| battlefield | campo de batalla | DECISIONS 2026-12-01 | regla de Xeno Card; «field» → «campo». |
| downed | derribada | DECISIONS 2026-12-01 | regla de Xeno Card (concuerda con «carta»). |
| penetrate | atraviesan | DECISIONS 2026-12-01 | regla de Xeno Card («The attacks of this card penetrate»). |
| homing | autoguiados | DECISIONS 2026-12-01 | regla de Xeno Card («homing attacks» → «ataques autoguiados»). |
| spread | dispersión | DECISIONS 2026-12-01 | regla de Xeno Card («Converts attack to spread»). |
| every other battle phase | una fase de batalla sí y otra no | DECISIONS 2026-12-01 | regla de Xeno Card. |

#### Técnicas y éteres nombrados en diálogos

| Rótulo | Español | Fuente | Nota |
|---|---|---|---|
| Goodbye | Adiós | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |
| Analyze | Analizar | DECISIONS 2026-11-30 | Grupo «Técnicas y éteres». |

### Palabras sueltas de las escenas

Palabras comunes que se traducen siempre igual en las escenas, aprobadas en bloque [DECISIONS 2026-12-01]. Como los rótulos, no se comprueban solas: en inglés también salen con otros sentidos.

| Palabra | Español | Fuente | Nota |
|---|---|---|---|
| gate | portal | DECISIONS 2026-12-01 | De la U.M.N. y las naves: «portal de transferencia», «salto por el portal». |
| Net | red | DECISIONS 2026-12-01 | En minúscula: no es nombre propio. |
| primer | cebador | DECISIONS 2026-12-01 | Término de biología molecular; también en `sed/umn/9170` («paseo de cebadores» por *primer walking*). |
| geocrystal | geocristal | DECISIONS 2026-12-01 |  |
| cyborg | cíborg | DECISIONS 2026-12-01 |  |
| hyperspace | hiperespacio | DECISIONS 2026-12-01 |  |
| the Feds | los federales | DECISIONS 2026-12-01 |  |
| Memorial | memorial | DECISIONS 2026-12-01 | Se sigue el inglés. |
| archetype | arquetipo | DECISIONS 2026-12-01 |  |
| mainframe | mainframe | DECISIONS 2026-12-01 | Sin traducir. |
| bodyguard | guardaespaldas | DECISIONS 2026-12-01 |  |
| Block | Bloque | DECISIONS 2026-12-01 | Como nombre de zona («Bloque B»); en minúscula a media frase sin letra («este bloque»). |
| Ex-human | exhumano | DECISIONS 2026-12-01 |  |
| Michtam | Michtam | DECISIONS 2026-12-01 | Sin traducir. |
| the Emulator | el Emulador | DECISIONS 2026-12-01 |  |
| the Original | el Original | DECISIONS 2026-12-01 |  |
| the Kaiser | el Káiser | DECISIONS 2026-12-01 | Como en «Erde Káiser». |
| freelance | freelance | DECISIONS 2026-12-01 | Sin traducir. |
| matches | fósforos | DECISIONS 2026-12-01 | No «cerillos» ni «cerillas»: se entiende en más países. |
| CEO | director ejecutivo | DECISIONS 2026-12-01 |  |
| Momma | Mamá | DECISIONS 2026-12-01 | Con mayúscula cuando es el nombre que le dan (como el inglés). |
| Mom | mamá | DECISIONS 2026-12-01 |  |

### Palabras y términos de Campo

Salieron en los lotes de campo y se aprobaron en bloque [DECISIONS 2026-12-04]. Como los rótulos, no se comprueban solos: varios salen en inglés con otros sentidos.

| Palabra | Español | Fuente | Nota |
|---|---|---|---|
| Researcher | Personal de investigación | DECISIONS 2026-12-04 | |
| bulkhead, partition switch | mamparo | DECISIONS 2026-12-04 | |
| Petty Officer | suboficial | DECISIONS 2026-12-04 | |
| First Officer | primer oficial | DECISIONS 2026-12-04 | |
| red Vector box | caja roja de Vector | DECISIONS 2026-12-04 | |
| Vector R&D | Desarrollo de Vector | DECISIONS 2026-12-04 | |
| Realian service data | datos de ajuste para Realians | DECISIONS 2026-12-04 | |
| dummy data | datos simulados | DECISIONS 2026-12-04 | |
| self-preservation | autopreservación | DECISIONS 2026-12-04 | |
| Warning | Advertencia | DECISIONS 2026-12-04 | |
| Athena | Atenea | DECISIONS 2026-12-04 | |
| Emergency Override Code | Código de control de emergencia | DECISIONS 2026-12-04 | |
| Lt. Grable | Teniente Grable | DECISIONS 2026-12-04 | |
| Red Star, Black Star | Estrella Roja, Estrella Negra | DECISIONS 2026-12-04 | |
| flotsam | objetos a la deriva | DECISIONS 2026-12-04 | |
| OS | sistema operativo | DECISIONS 2026-12-04 | |
| \*Sigh\* | \*Suspiro\* | DECISIONS 2026-12-04 | |
| honeycake | pastelito de miel | DECISIONS 2026-12-04 | |
| Ship Broadcast | Anuncio de la nave | DECISIONS 2026-12-04 | |
| play tag | un juego de persecución | DECISIONS 2026-12-04 | |
| skim stuff | desviar mercancía | DECISIONS 2026-12-04 | |
| Only Designed to Go Straight | Diseñado solo para ir recto | DECISIONS 2026-12-04 | |
| picket | nave piquete | DECISIONS 2026-12-04 | |
| port, starboard | babor, estribor | DECISIONS 2026-12-04 | |
| hypergol | hipergol | DECISIONS 2026-12-04 | |
| Zuisei Model 2 | Zuisei Modelo 2 | DECISIONS 2026-12-04 | |
| logical drive | propulsor lógico | DECISIONS 2026-12-04 | |
| Gnosis holo | holograma de un Gnosis | DECISIONS 2026-12-04 | |
| puppets (Realians) | muñecos | DECISIONS 2026-12-04 | |
| DME toxicosis | toxicosis por DME | DECISIONS 2026-12-04 | |
| notebook | libreta | DECISIONS 2026-12-04 | |
| decoder | decodificador | DECISIONS 2026-12-04 | |
| key | llave | DECISIONS 2026-12-04 | |
| Left Analog Stick | palanca analógica izquierda | DECISIONS 2026-12-04 | |
| □/R2/× Button | botón □/R2/× | DECISIONS 2026-12-04 | |
| drill crane | grúa taladro | DECISIONS 2026-12-04 | |
| drill strut | soporte del taladro | DECISIONS 2026-12-04 | |
| drill bit | punta del taladro | DECISIONS 2026-12-04 | |
| driller | perforador, perforadora | DECISIONS 2026-12-04 | |
| Drill Council | Consejo del Taladro | DECISIONS 2026-12-04 | |
| Drilling Championship | Campeonato de Perforación | DECISIONS 2026-12-04 | |
| Drill Angel | Ángel del Taladro | DECISIONS 2026-12-04 | |
| Free Mode, Mission Mode | Modo Libre, Modo Misión | DECISIONS 2026-12-04 | |
| white demons | demonios blancos | DECISIONS 2026-12-04 | |
| mechanical dolls | muñecos mecánicos | DECISIONS 2026-12-04 | |
| Card Game set | set de juego de cartas | DECISIONS 2026-12-04 | |
| Mr. Holgar | Señor Holgar | DECISIONS 2026-12-04 | |
| Retired Old Man | Anciano jubilado | DECISIONS 2026-12-04 | |
| Driller Fan | Aficionada al taladro | DECISIONS 2026-12-04 | |
| Unlucky Man | Hombre sin suerte | DECISIONS 2026-12-04 | |
| hollow points | balas de punta hueca | DECISIONS 2026-12-04 | |
| soft targets | blancos blandos | DECISIONS 2026-12-04 | |
| APs | munición perforante | DECISIONS 2026-12-04 | |
| tracer | munición trazadora | DECISIONS 2026-12-04 | |
| Bunnie (plural) | Bunnie (invariable) | DECISIONS 2026-12-04 | |
| Hardcore Driller | Perforador empedernido | DECISIONS 2026-12-04 | |
| Virtual Tutorial | Tutorial virtual | DECISIONS 2026-12-04 | |
| target drones | drones objetivo | DECISIONS 2026-12-04 | |
| subroute | subruta | DECISIONS 2026-12-04 | |
| airlock | esclusa | DECISIONS 2026-12-04 | |
| No.7 Key | Llave n.º 7 | DECISIONS 2026-12-04 | |
| flag | indicador | DECISIONS 2026-12-04 | |
| crew man's quarters | camarote del tripulante | DECISIONS 2026-12-04 | |
| Cards, Card Game | Cartas, Juego de Cartas | DECISIONS 2026-12-04 | |
| jerry-rigged | armada de forma improvisada | DECISIONS 2026-12-04 | |
| fire control seat | asiento de control de tiro | DECISIONS 2026-12-04 | |
| Cabin 1, Cabin 2 | camarote 1, camarote 2 | DECISIONS 2026-12-04 | |
| PA announcement | anuncio por altavoz | DECISIONS 2026-12-04 | |
| column area | zona de la columna | DECISIONS 2026-12-04 | |
| hazard pay | paga por riesgo | DECISIONS 2026-12-04 | |
| standby orders | órdenes de espera | DECISIONS 2026-12-04 | |
| a piece of cake | pan comido | DECISIONS 2026-12-04 | |
| Environmental Simulator Service | Servicio de Simulador de entornos | DECISIONS 2026-12-04 | |
| game centers | salas de juegos | DECISIONS 2026-12-04 | |
| online shop terminal | terminal de tienda en línea | DECISIONS 2026-12-04 | |
| Danger | Peligro | DECISIONS 2026-12-04 | |
| Auto-Techs | Auto-Techs | DECISIONS 2026-12-04 | |
| mother ship | nave nodriza | DECISIONS 2026-12-04 | |
| slide deck | cubierta deslizante | DECISIONS 2026-12-04 | |
| electromagnetic floor | suelo electromagnético | DECISIONS 2026-12-04 | |
| cargo elevator | ascensor de carga | DECISIONS 2026-12-04 | |
| maintenance lab, bed, chair | laboratorio, cama, silla de mantenimiento | DECISIONS 2026-12-04 | |
| escape pod | cápsula de escape | DECISIONS 2026-12-04 | |
| fork arm | brazo de horquilla | DECISIONS 2026-12-04 | |
| passenger freighter | carguero (civil) de pasajeros | DECISIONS 2026-12-04 | |
| landing ship | nave de desembarco | DECISIONS 2026-12-04 | |
| online purchase service | servicio de compra en línea | DECISIONS 2026-12-04 | |
| bartending robot | robot camarero | DECISIONS 2026-12-04 | |
| Hangar 1, Hangar 2 | hangar 1, hangar 2 | DECISIONS 2026-12-04 | |
| women's quarters, men's cabin | cuarto de las mujeres, camarote de los hombres | DECISIONS 2026-12-04 | |
| Ship Intercom | Intercomunicador de la nave | DECISIONS 2026-12-04 | |
| Autonomous Combat Terminals | terminales de combate autónomos | DECISIONS 2026-12-04 | |
| anti-intruder program | programa antiintrusos | DECISIONS 2026-12-04 | |
| induction panels | paneles de inducción | DECISIONS 2026-12-04 | |
| accelerator room | sala de aceleración | DECISIONS 2026-12-04 | |
| battle party, battle members | grupo de combate | DECISIONS 2026-12-04 | |
| lift | ascensor | DECISIONS 2026-12-04 | |
| Type Mercurio | Tipo Mercurio | DECISIONS 2026-12-04 | |
| Remote Activation Unit | Unidad de activación remota | DECISIONS 2026-12-04 | |
| Soldier A–D | Soldado A–D | DECISIONS 2026-12-04 | |
| Captain (rótulo) | Capitán | DECISIONS 2026-12-04 | |
| Durandal Crew Member 1, 2 | Tripulante del Durandal 1, 2 | DECISIONS 2026-12-04 | |
| Command Room | Sala de Mando | DECISIONS 2026-12-04 | |
| Shrine Ruins | Ruinas del Santuario | DECISIONS 2026-12-04 | |
| Solitary Confinement | Aislamiento | DECISIONS 2026-12-04 | |
| Back Toss | Lanzamiento atrás | DECISIONS 2026-12-04 | |
| key card, card reader | tarjeta llave, lector de tarjetas | DECISIONS 2026-12-04 | |
| critical hit | golpe crítico | DECISIONS 2026-12-04 | |
| Iron Fist | Puño de Hierro | DECISIONS 2026-12-04 | |
| Realian nursery | centro de crianza de Realians | DECISIONS 2026-12-04 | |
| Tuxedo | Esmoquin | DECISIONS 2026-12-04 | |
| Key to Hidden Corridor | Llave del pasillo oculto | DECISIONS 2026-12-04 | |
| tuning room | sala de calibración | DECISIONS 2026-12-04 | |
| the Song | el Song | DECISIONS 2026-12-04 | |
| Ariadne Flower | Flor de Ariadne | DECISIONS 2026-12-04 | |
| sector 27 (urbano) | sector urbano 27 | DECISIONS 2026-12-04 | |
| bartender | cantinero | DECISIONS 2026-12-04 | |
| waitress | mesera | DECISIONS 2026-12-04 | |
| fan club newsletter | boletín del club de fans | DECISIONS 2026-12-04 | |
| security team, staff | equipo, personal de seguridad | DECISIONS 2026-12-04 | |
| shuttle area | zona de lanzaderas | DECISIONS 2026-12-04 | |
| observation room | sala de observación | DECISIONS 2026-12-04 | |
| armory | armería | DECISIONS 2026-12-04 | |
| V.I.P. | V.I.P. | DECISIONS 2026-12-04 | |
| Mr. King | señor King | DECISIONS 2026-12-04 | |
| dry cleaner's | tintorería | DECISIONS 2026-12-04 | |
| Mysterious old man | Anciano misterioso | DECISIONS 2026-12-04 | |
| chest | cofre del tesoro | DECISIONS 2026-12-04 | |
| Segment Key | Segment Key | DECISIONS 2026-12-04 | |
| special reward | recompensa especial | DECISIONS 2026-12-04 | |
| junk shop | chatarrería | DECISIONS 2026-12-04 | |
| status symbol | símbolo de estatus | DECISIONS 2026-12-04 | |
| beta wave | onda beta | DECISIONS 2026-12-04 | |
| mecha | meca | DECISIONS 2026-12-04 | |
| super weapon | superarma | DECISIONS 2026-12-04 | |
| ether technique | técnica etérica | DECISIONS 2026-12-04 | |
| B Unit 8 | Unidad B-8 | DECISIONS 2026-12-04 | |
| Kaiser GO!! | ¡¡Káiser GO!! | DECISIONS 2026-12-04 | |
| Iron 3, Iron 4, Iron Man, Rising Sun, Element DX, Destroy Runner | quedan en inglés | DECISIONS 2026-12-04 | |
| Mayor | Alcalde | DECISIONS 2026-12-04 | |
| launch pad | plataforma de lanzamiento | DECISIONS 2026-12-04 | |
| PIN | PIN | DECISIONS 2026-12-04 | |
| punching bags | sacos de boxeo | DECISIONS 2026-12-04 | |
| park mascot | mascota del parque | DECISIONS 2026-12-04 | |
| manhole | alcantarilla | DECISIONS 2026-12-04 | |
| battle armor | armadura de combate | DECISIONS 2026-12-04 | |
| chief engineer (mujer) | jefa de ingeniería | DECISIONS 2026-12-04 | |
| maintenance facilities | instalaciones de mantenimiento | DECISIONS 2026-12-04 | |
| Lamech Model 3 | Lamech Modelo 3 | DECISIONS 2026-12-04 | |
| Tyrrell | Tyrrell | DECISIONS 2026-12-04 | |
| reactor core | núcleo del reactor | DECISIONS 2026-12-04 | |
| elevator shafts | huecos de ascensor | DECISIONS 2026-12-04 | |
| Kirschwasser (plural) | las Kirschwasser | DECISIONS 2026-12-04 | |

### Palabras y términos de la U.M.N.

Salieron en los lotes de U.M.N. y se aprobaron en bloque [DECISIONS 2026-12-05]. Como los rótulos, no se comprueban solos.

| Palabra | Español | Fuente | Nota |
|---|---|---|---|
| beam weapon | arma de rayos | DECISIONS 2026-12-05 | |
| sub-weapon | subarma | DECISIONS 2026-12-05 | |
| mass driver | impulsor de masa | DECISIONS 2026-12-05 | |
| space battleship | acorazado espacial | DECISIONS 2026-12-05 | |
| PT cartridge | cartucho PT | DECISIONS 2026-12-05 | |
| photon torpedo | torpedo de fotones | DECISIONS 2026-12-05 | |
| phase transfer cannon | cañón de transferencia de fase | DECISIONS 2026-12-05 | |
| particle accelerator | acelerador de partículas | DECISIONS 2026-12-05 | |
| nanomachine | nanomáquina | DECISIONS 2026-12-05 | |
| nanoreactor | nanorreactor | DECISIONS 2026-12-05 | |
| nanoassembler | nanoensamblador | DECISIONS 2026-12-05 | |
| bioreactor | biorreactor | DECISIONS 2026-12-05 | |
| nanotherapy | nanoterapia | DECISIONS 2026-12-05 | |
| mainframe | mainframe | DECISIONS 2026-12-05 | |
| transport gate | portal de transporte | DECISIONS 2026-12-05 | |
| agent-like A.I. | IA tipo agente | DECISIONS 2026-12-05 | |
| Inference Machine | Máquina de inferencia | DECISIONS 2026-12-05 | |
| stealth mode | modo furtivo | DECISIONS 2026-12-05 | |
| loop network | red en bucle | DECISIONS 2026-12-05 | |
| Federation Emergency Powers Act | Ley de Poderes de Emergencia de la Federación | DECISIONS 2026-12-05 | |
| Rear Admiral | contraalmirante | DECISIONS 2026-12-05 | |
| Federation Police Bureau | Oficina de Policía de la Federación | DECISIONS 2026-12-05 | |
| Federation Marine Corps | Cuerpo de Infantería de Marina de la Federación | DECISIONS 2026-12-05 | |
| Special Operations Command | Comando de Operaciones Especiales | DECISIONS 2026-12-05 | |
| Subcommittee on Close Encounters | Subcomité de Encuentros Cercanos | DECISIONS 2026-12-05 | |
| Executive Committee | Comité Ejecutivo | DECISIONS 2026-12-05 | |
| Investment Notice | Aviso de inversión | DECISIONS 2026-12-05 | |
| status abnormality | anomalía de estado | DECISIONS 2026-12-05 | |
| medical supplies | insumos médicos | DECISIONS 2026-12-05 | |
| joint venture | empresa conjunta | DECISIONS 2026-12-05 | |
| To whom it may concern | A quien corresponda | DECISIONS 2026-12-05 | |
