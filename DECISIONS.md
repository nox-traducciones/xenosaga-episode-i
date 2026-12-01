# Decisiones

Lo que el usuario decidió, con fecha, para no volver a discutirlo. Una regla de STYLE.md, TECH.md o GLOSSARY.md que sale de aquí lo cita: [DECISIONS fecha].

- **2026-11-27** Proyecto creado con el kit de traducción de juegos. Repo en GitHub: `nox-traducciones/xenosaga-episode-i` (público, con las reglas comunes).
- **2026-11-27** Original: versión USA en inglés (SLUS-20469), imagen `Xenosaga Episode I - Der Wille zur Macht.iso`.
- **2026-11-27** Versión de apoyo: la japonesa (SLPS-29002), solo para género, sujeto omitido y trato (E-1).
- **2026-11-27** Terminología: no hay traducción oficial al español; los nombres propios y términos de la serie quedan como en el inglés oficial (KOS-MOS, Gnosis, E.S., U-TIC...). Se traduce el lenguaje común.
- **2026-11-27** Variante: español neutro (*tú*/*ustedes*).
- **2026-11-27** Pruebas en PCSX2. Entrega: parche xdelta sobre la ISO USA.
- **2026-11-27** STYLE.md: se deja la base completa.
- **2026-11-30** Fuentes del combate y de los títulos de los menús: se les agregan las letras españolas (no se escriben esos rótulos sin tilde). Hecho con `tools/battlefont.py` y `tools/tagfont.py` (TECH.md).
- **2026-11-30** Glosario: los nombres propios y términos de la serie, como en el inglés oficial (GLOSSARY.md). Del lenguaje común: «Ether» → «Éter», «Chief» → «jefa», «Little Master» → «joven amo»; las demás propuestas del terminólogo se aprueban en bloque, incluido el artículo de las naves y las siglas. Las palabras sueltas de los menús van en una tabla de rótulos aparte, que `loc.py` no comprueba solo.
- **2026-11-30** Fichas de Shion, KOS-MOS, Allen, MOMO, Ziggy, chaos y Jr.: aprobadas. Trato: Allen le habla de usted a Shion; KOS-MOS, de usted a todos (también a Shion); MOMO, de usted a todos menos a Ziggy (tú); Shion, de usted a Tony. Los tratos dudosos quedan con la propuesta de la ficha y se confirman al llegar a sus escenas.
- **2026-11-30** «Driller Game» y «Mr. Driller» quedan en inglés (la máquina es «taladro»); «Environmental Simulator» → «Simulador de entornos»; MOMO dice «mami» y «papi». El «Mister» de Jr. en small/scene/ST2110:2707 no se unifica con «viejo»: se sigue el inglés («señor»).
- **2026-11-30** Fuente oficial parcial (G-1): la traducción al español de los Xenoblade (1 DE, 2, 3 y X DE), en los términos que comparten con Xenosaga. Se toma solo el término, no el registro (están en español de España). Coinciden con lo ya decidido «Éter» y «efecto Hilbert»; cambian «Encephalon» → «Encéfalo» y «Erde Kaiser» → «Erde Káiser», y los compuestos de «Ether» pasan al adjetivo «etérico» («Def. etérica», «Escudo etérico»). Lo propio de las mecánicas de Xenoblade («Brecha», «Complementos», «Poderes») no se toma: aquí significa otra cosa. El texto emparejado (inglés, español y japonés) está en `../local/xenoblade/pairs.jsonl`, fuera del repo.
- **2026-11-30** Set de oro: 15 casos (género, localización, trato, códigos, líneas correctas y errores), aprobados. La prueba oro-001 sacó 14 de 15 y se acepta así: el único fallo (O-1) es del caso, no del traductor (PENDING.md).
- **2026-12-01** Letras de los tipos de daño: se adaptan al español, para que coincidan con el nombre: B (Beam) → L (Láser), L (Lightning) → R (Rayo), I (Ice) → H (Hielo), F → F (Fuego), Sp → Esp (Espíritu). Valen en las descripciones («de tipo H») y en las etiquetas del combate («E/H») (GLOSSARY.md, «Slash»). Las letras de los tipos de enemigo (B, G) y las de Xeno Card no cambian con esto.
