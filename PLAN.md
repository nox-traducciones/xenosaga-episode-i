# Plan

## Decisiones

Se cierran en la fase 0, porque son caras de cambiar después.

- **Variante:** español neutro (*tú*/*ustedes*, sin regionalismos de ningún país).
- **Original:** versión USA en inglés (SLUS-20469), imagen `Xenosaga Episode I - Der Wille zur Macht.iso` (DVD de doble capa).
- **Otra versión de apoyo:** la japonesa (SLPS-29002), solo para género, sujeto omitido y trato (E-1). Va en `support` de `loc.json` con el código `ja`, cuando la exportación la tenga.
- **Terminología oficial:** no hay traducción oficial al español de Xenosaga. Los nombres propios y términos de la serie quedan como en el inglés oficial (KOS-MOS, Gnosis, E.S., U-TIC...); se traduce el lenguaje común. Fuente oficial parcial: los Xenoblade en español, en los términos que comparten (G-1).
- **Pruebas:** en PCSX2. Entrega: parche xdelta sobre la ISO USA.
- **Sin spoilers:** los documentos, los commits y el chat nombran zonas o archivos, nunca hechos de la historia.
- **Contenido del repo:** solo la traducción y las herramientas propias; nunca archivos del juego.

## Fases

Cada fase cierra con su pull request (sin firma; lo fusiona el usuario). `loc.py progress --readme` lee estas casillas: la primera sin marcar es la etapa actual del README, y el estado de cada fase va a `status.json`, para la web.

### Fase 0. Decisiones

- [x] Cerrar las decisiones de arriba con el usuario.
- [x] Revisar con el usuario la base de STYLE.md: lo que no aplique se borra.
- [x] Repo en GitHub con las reglas comunes (`loc.py repo --apply --github`, REPO.md del kit).

### Fase 1. Prueba técnica

Antes de esto no se decide nada más.

- [x] Extraer los archivos del juego, a una carpeta fuera del repo.
- [x] Adaptador: exportar el texto al formato común (`source` de `loc.json`) e importarlo de vuelta.
- [x] Ida y vuelta idéntica: exportar e importar sin cambios da los mismos archivos.
- [x] Caracteres: si la fuente tiene las letras españolas, o cómo se agregan (T-5).
- [x] Límites: bytes, ancho y renglones de cada tipo de texto (T-3, T-4), y sus chequeos en `hooks`.
- [x] Pseudolocalización: todo el texto más largo y con letras españolas, en el juego, para ver cortes y glifos que faltan.
- [x] Completar TECH.md y `loc.json` (`codes`, `fixed_break`, `excluded`, `sections`).

### Fase 2. Inventario y costo

- [x] Volumen por sección (`loc.py progress`).
- [x] Costo estimado por sección, antes de empezarla.

Estimación (METHOD.md, «Uso»: unos 43.000 tokens por agente cada 250 líneas; traductor, revisor y corrector, unos 130.000 por lote de 250). El correo de la U.M.N. tiene párrafos largos (16 palabras por línea, contra 9 de media): cuenta como 1,7 veces.

| Sección | Líneas | Palabras | Lotes | Tokens (aprox.) |
|---|---:|---:|---:|---:|
| Campo | 7.846 | 77.396 | 32 | 4,2 M |
| Escenas | 2.354 | 14.781 | 10 | 1,3 M |
| U.M.N. | 1.873 | 29.171 | 8 | 1,8 M |
| Interfaz | 2.156 | 10.921 | 9 | 1,2 M |
| Combate | 941 | 4.658 | 4 | 0,5 M |
| Cartas | 296 | 3.116 | 2 | 0,2 M |
| **Total** | **15.466** | **140.043** | **65** | **9,2 M** |

Sin contar el glosario, las fichas ni las líneas delicadas.

### Fase 3. Glosario y fichas

- [x] Glosario: el terminólogo propone las filas.
- [x] Fichas de personajes: el perfilador, antes de cada sección.
- [x] DECISIONS.md y PENDING.md al día.

### Fase 4. Set de oro

Obligatorio: sin él, `loc.py prepare` no arma lotes.

- [x] Elegir con el usuario los casos reales (al menos uno de cada tipo; mejor dos o tres).
- [x] Aprobarlo (`loc.py golden approve`).
- [x] Probar a los agentes (`loc.py golden prepare`, traductor, revisor y corrector, `loc.py golden score`) hasta que pase.

### Fase 5. Piloto

- [x] Un primer lote de cada tipo de texto con el equipo completo.
- [x] Ajustar documentos y roles con lo que salga (y volver a pasar el set de oro si cambia un prompt).

### Fase 6. Traducción
- [x] Interfaz
- [x] Campo
- [x] Escenas
- [x] U.M.N.
- [x] Combate
- [x] Cartas

### Fase 7. Prueba en el juego

- [x] Prueba de la 0.9.1: [#57](https://github.com/nox-traducciones/xenosaga-episode-i/issues/57).
- [ ] Jugar con la traducción completa y anotar cortes, cajas que se pasan, glifos que faltan y texto que quedó sin traducir.

### Fase 8. Entrega

- [x] Instalador o parche, probado con una copia limpia del juego.
- [x] `project.json` completo: plataforma, requisitos, pasos de instalación y descargas (REPO.md).
- [x] CHANGELOG.md y versión: `0.x` mientras sea de prueba (beta), `1.0` cuando esté lista (REPO.md, «Versiones»).
- [x] Publicación en GitHub (release con la etiqueta `vX.Y.Z`).
