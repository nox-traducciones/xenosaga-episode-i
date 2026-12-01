# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí.

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] `exe/OV01`, `exe/SLUS_204` (técnico, fuente): ver en prueba-6, cuando toque pasar por un combate o un menú, que los comandos del combate y los títulos de los menús muestran bien las letras con tilde y la ñ (las de los títulos son nuevas, dibujadas para el juego; los títulos no tienen ¿ ¡ ? !, así que en la pseudo esos signos repiten la letra anterior). Por qué: el arreglo se comprobó fuera del juego.

- [ ] `enemy/carddata/card` (técnico, fuente): las cartas escriben «@» por la coma y «#» por el apóstrofo (el adaptador ya los cambia), y «$» parece forzar un renglón. No se vio en el juego si su fuente tiene las letras españolas ni si «$» es un salto. → mirarlo en Xeno Card cuando se llegue, con una ISO de prueba. Por qué: si la fuente no tiene tildes, pasa lo mismo que con el combate.

## De los lotes

- [ ] `golden.jsonl` O-1 (set de oro, E-40): el caso exige «preocupada», pero el traductor evitó marcar el género («me preocupan todos») y es válido. → la próxima vez que se toque el set, dejar solo `no_debe: ["preocupado"]`. Por qué: cambiar el set obliga a aprobarlo y probarlo otra vez; la prueba oro-001 se aceptó así.

## De las fichas

- [ ] `mpeg2/scene/SCE03009B#SCE03009B:1346` (perfilador, E-23): la cita de película del inglés no es la del japonés. Se sigue el inglés; queda para las líneas delicadas de esa escena.
