# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí.

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] `sed/umn/0009`, `sed/umn/0006` (traductor, T-3): recuadros de menú rehechos (el de «Palabras clave», más ancho) y renglones largos, dentro del ancho de cada correo. → ver que se dibujen bien. Por qué: el ancho se comprobó fuera del juego.

- [ ] `vda/scene/SCE01001`, `vda/scene/SCE01002` (traductor, T-3): algunas frases se reparten en dos o más subtítulos, con el corte del original (por ejemplo SCE01001:1752/2477 y SCE01002:0618/0662). → ver cómo se leen en pantalla. Por qué: el orden del español puede no calzar con el corte.

- [ ] `exe/OV01`, `exe/SLUS_204` (técnico, fuente): ver en prueba-6, cuando toque pasar por un combate o un menú, que los comandos del combate y los títulos de los menús muestran bien las letras con tilde y la ñ (las de los títulos son nuevas, dibujadas para el juego; los títulos no tienen ¿ ¡ ? !, así que en la pseudo esos signos repiten la letra anterior). Por qué: el arreglo se comprobó fuera del juego.

- [ ] `enemy/carddata/card` (técnico, fuente): las cartas escriben «@» por la coma y «#» por el apóstrofo (el adaptador ya los cambia), y «$» parece forzar un renglón. No se vio en el juego si su fuente tiene las letras españolas ni si «$» es un salto. → mirarlo en Xeno Card cuando se llegue, con una ISO de prueba. Por qué: si la fuente no tiene tildes, pasa lo mismo que con el combate.

## De los lotes

- [ ] `sed/umn/` (traductor, E-30): trato en los correos de personajes sin ficha (Miyuki, Ange Roppa, Boris): provisional, tú a Shion; la tienda de 0009 le habla de usted («señorita Uzuki»). → confirmar (Ange Roppa podría ir de usted, por el tono formal). Por qué: ninguna ficha lo cubre.
- [ ] `sed/umn/` (traductor, G-): términos fuera del glosario. «Small Munitions Group» → «Grupo de Municiones Pequeñas», «VS Transmit Generator» → «Generador de Transmisión VS», «imaginary machine» → «máquina imaginaria», «Main Menu» → «Menú»; «Aoi Kunoichi» y «Guncon» quedan igual. → fijarlos en el glosario o cambiarlos. Por qué: el glosario no los tiene.

- [ ] `vda/scene/SCE01002` (traductor, E-30): los operadores sin nombre no tienen ficha. Provisional: le hablan de usted a Allen (el japonés usa です/ます y el inglés dice «sir»). → confirmar. Por qué: ninguna ficha lo cubre.
- [ ] `vda/scene/SCE01002#SCE01002:0581`, `vda/scene/SCE01003B1#SCE01003B1:0491` (traductor, G-): términos fuera del glosario. «Objective Mode» → «Modo Objetivo», «A-LINE» queda igual, «Type-G» → «Tipo G», «Mainframe» → «computadora central»; «Roger» → «Recibido» y «Affirmative» → «Afirmativo». → fijarlos en el glosario o cambiarlos. Por qué: el glosario no los tiene.

- [ ] `small/scene/ST0010` (traductor, E-30): Togashi, Basil, Karol Hadji, John Bell y Evelyn no tienen ficha. Provisional: le hablan de usted a Shion y la llaman «jefa»; Shion les habla de tú; entre ellos se tutean. → confirmar o pedir sus fichas al perfilador. Por qué: el trato con Shion no lo cubre ninguna ficha.

- [ ] `golden.jsonl` O-1 (set de oro, E-40): el caso exige «preocupada», pero el traductor evitó marcar el género («me preocupan todos») y es válido. → la próxima vez que se toque el set, dejar solo `no_debe: ["preocupado"]`. Por qué: cambiar el set obliga a aprobarlo y probarlo otra vez; la prueba oro-001 se aceptó así.

Lote campo-001, líneas delicadas (solución provisional, ya guardada en `translation/`):

- [ ] `small/scene/ST0010#ST0010:1035` (delicadas, E-23): «Umm...Oh! The Hilbert FAPP...give me the one that takes the Turek function into account!» → «Eh... ¡Ah! El FAPP de Hilbert... ¡dame el que toma en cuenta la función de Turek!» (la del traductor, sin cambios). Por qué: es jerga que Togashi improvisa para darle una tarea a John Bell. FAPP es una sigla real de la física cuántica («for all practical purposes», del físico John Bell, que se llama igual que el personaje): en español también se usa como sigla, así que la referencia se conserva dejando la sigla y los apellidos tal cual. «Turek» no se pudo identificar y puede ser inventado. Alternativa: «el FAPP Hilbert», sin «de», como «efecto Hilbert» en el glosario, si se prefiere tratar «Hilbert» como un nombre de sistema (el japonés dice «ヒルベルトのＦＡＰＰ», con «de»).
- [ ] `small/scene/ST0010#ST0010:0844` (delicadas, E-23, G-2): «powerful and flexible tetracytose muscles, and kevlar tendons» → «potentes y flexibles músculos de tetracitosa y tendones de kevlar». Línea completa: «¡Un ángel de alabastro con un fuerte armazón de nanotubos, potentes y flexibles músculos de tetracitosa y tendones de kevlar, todo envuelto en una figura esbelta!». Por qué: es un material inventado, que solo aparece en esta línea y no está en los Xenoblade. Adaptado como los azúcares (*lactose* → *lactosa*), suena a un término técnico real. Además, los adjetivos van antes del sustantivo para evitar «flexibles y tendones», que se leía como una sola enumeración (E-2), y así el tono entusiasta de Evelyn queda más literario. Alternativa: dejar «tetracytose» sin adaptar, como nombre propio del material.
- [ ] `small/scene/ST0010#ST0010:0947` (delicadas, E-20): «The entire bridge was blown away!» → «¡Todo el puente se quedó con la boca abierta!». Por qué: Shion exagera en broma (la línea siguiente lo deja claro), y «quedarse con la boca abierta» es igual de exagerado y natural. Antes decía «quedó asombrado», más plano. Se pierde el sentido literal de «blown away» («volado»), pero la ironía, que es lo que importa en la escena, se mantiene. Se sigue el inglés (E-1): el japonés dice que en el puente les encantó. Alternativa: «¡Fue un bombazo en todo el puente!», que conserva lo explosivo de «blown away», pero es más coloquial y menos neutro.
- [ ] `small/scene/ST0010#ST0010:0976` (delicadas, E-20): «Well, I suppose it's important to stop and smell the flowers once in a while.» → «Bueno, supongo que de vez en cuando hay que detenerse a disfrutar del camino.». Por qué: «detenerse a oler las flores» era un calco del inglés, y «disfrutar del camino» es la frase hecha en español con el mismo sentido (no apurarse). Además, encaja con el reproche en broma de Togashi por la demora. Alternativa: «Bueno, supongo que de vez en cuando hay que tomarse las cosas con calma.».
- [ ] `small/scene/ST0010#ST0010:0855` (delicadas, E-23, E-1): «You're busy, right?! RIGHT, Johnny?!» → «¡¿Estás ocupado, verdad?! ¡¿VERDAD, Johnny?!» (la del traductor, sin cambios). Por qué: el japonés juega con «Little John», pero se sigue el inglés (E-1), que ya lo resolvió con un diminutivo. En español, «Johnny» se entiende como diminutivo de John y conserva el tono de compinche con que Togashi lo presiona. Ojo: el «Johnny» del glosario es otro personaje (small/scene/ST2070); como el texto es el mismo, no hay choque. Alternativa: «¡¿VERDAD, John?!», si se prefiere no repetir el nombre de ese otro personaje (pierde el diminutivo).
- [ ] `small/scene/ST0010#ST0010:1041` (delicadas, T-6): «We don't have lines for the 5th time yet.» → «Todavía no tenemos líneas para la quinta vez.» (la del traductor, sin cambios). Por qué: es un texto de relleno del desarrollo que probablemente no se ve. Se traduce igual que su par ST0010:1040 («...para la segunda vez»), que no es delicada, para que los dos queden parejos (T-8). Alternativa: pasar ST0010:1040 y 1041 a `excluded` de loc.json (T-6), si se confirma que no aparecen en el juego.

## De las fichas

- [ ] `mpeg2/scene/SCE03009B#SCE03009B:1346` (perfilador, E-23): la cita de película del inglés no es la del japonés. Se sigue el inglés; queda para las líneas delicadas de esa escena.
