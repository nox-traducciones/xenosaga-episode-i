# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí.

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] `exe/OV01` (técnico, fuente): todo el texto del combate (comandos, «Menu», nombres de enemigos, «Near», «Line») usa una fuente de bloque sin ¿, Ñ ni letras con tilde: «Menú» sale «Men » y «¿Ñ» sale «hc» (prueba-2 y prueba-3). → agregar á é í ó ú ñ a esa fuente (editar su textura y su tabla de letras, OV01 0xA46AF8) o escribir esos rótulos sin tilde. Por qué: escribir sin tilde es una falta; agregar las letras es trabajo técnico extra.
- [ ] `exe/SLUS_204` (técnico, fuente): los títulos de los menús («Menu», «Combatant», «List», «Num», «Configuration») usan una fuente de mayúsculas pequeñas sin letras con tilde (sale «TTTTANDDDD»). → las mismas dos opciones. Por qué: igual que arriba.
- [ ] `enemy/carddata/card` (técnico, fuente): las cartas escriben «@» por la coma y «#» por el apóstrofo (el adaptador ya los cambia), y «$» parece forzar un renglón. No se vio en el juego si su fuente tiene las letras españolas ni si «$» es un salto. → mirarlo en Xeno Card cuando se llegue, con una ISO de prueba. Por qué: si la fuente no tiene tildes, pasa lo mismo que con el combate.

## De los lotes
