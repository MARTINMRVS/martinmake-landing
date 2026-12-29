# REVISIÓN 170 · la web nueva antes de publicarla · 29-12-2026

**PARA MARTÍN**
1. **Qué se encontró:** nada ALTO ni MEDIO. Los 15 videos ya se veían en `main`, las 32 páginas nuevas tienen sus datos propios y correctos, y el botón «Compartir» funciona en los casos probados. Hay 9 hallazgos BAJOS, todos de detalle.
2. **Qué quedó corregido:** nada. Esta orden solo informa; lo que corregiría la nube está en la lista del final.
3. **Qué decides tú:** si se publica (mi respuesta es **sí**); y, si usas un navegador en español en la portada en inglés, el botón manda el enlace en español (`/ver/…`): dime si lo quieres así o siempre en inglés desde las páginas en inglés.

**¿Se puede publicar? SÍ.** No probé el menú de compartir en un teléfono real ni un lector de pantalla real (ver «Lo que no se probó»).

Revisado: PR 12, `claude/project-thread-tgpi0r`, commit `df17f574` (la rama no avanzó; no se tocó). Contra `origin/main` `11e5baa`. 57 archivos, +2 650 / −24.

| Punto | Resultado |
|---|---|
| 170-1 Los enlaces de cada video | OK · 2 BAJOS |
| 170-2 Nada privado | OK · 2 BAJOS |
| 170-3 El botón | OK · 4 BAJOS |
| 170-4 Lo de antes sigue bien | OK · 1 BAJO |
| 170-5 Capturas | HECHAS · 42 archivos, 3 MB, en `~/Documents/revision-170/` (fuera del repo) |

## 170-1 · Los enlaces de cada video: OK

32 páginas: 15 videos × 2 idiomas, más las listas `/ver/` y `/watch/`. En todas:

- `og:url` y canónica iguales a la dirección propia de la página.
- Título propio, sin repetidos dentro de cada idioma.
- Imagen propia en `compartir/img/`; los 15 archivos existen y miden 1200 × 630, lo que declara la página. `twitter:image` igual a `og:image`.
- El video y su portada apuntan a archivos que existen.
- `hreflang` es ↔ en recíproco, cada página se nombra a sí misma, y el par existe. `lang` de la página correcto (`es` en `/ver/`, `en` en `/watch/`).
- Sin enlaces internos rotos (`/#padworks` y `/#showrunner` existen en la portada).

Hallazgos:

- **BAJO 1 · descripciones repetidas.** Parte 1 y Parte 2 de Elixir comparten descripción; los tres reels de Elixir (compilado, «A la cara», «La pelea») también. Las listas `/ver/` y `/watch/` usan la imagen de `elixir-1`. `tools/enlaces_videos.py:24-27` (`ELIXIR_ES`, `ELIXIR_EN`, `MUSICA`) y `:205`. Arreglo: una frase distinta por video; una imagen propia para la lista.
- **BAJO 2 · datos que faltan, sin efecto visible.** Sin `hreflang="x-default"` y sin `og:video`. `tools/enlaces_videos.py:99` (función `pagina`). Arreglo: agregar `x-default` apuntando a `/watch/…`. `og:video` es opcional: WhatsApp no lo usa.

## 170-2 · Nada privado: OK

Ningún video, imagen o nombre nuevo. Todos los archivos de video y sus portadas ya están en `main`, y todos se ven hoy en una página publicada. Las 15 imágenes de `compartir/img/` se hacen desde esas mismas portadas. Marcas nombradas: Pad Works y EventClick, que ya están en `main`. No quedó nada de `docs/reportes/` en la rama.

| Video | Archivo | Dónde se ve hoy en `main` |
|---|---|---|
| elixir-1 | `media/elixir-parte-1.mp4` | portada y `/elixir/` |
| elixir-2 | `media/elixir-parte-2.mp4` | portada y `/elixir/` |
| showrunner | `media/showrunner-test3.mp4` | portada |
| showrunner-elixir | `media/showrunner-elixir-recorrido.mp4` | portada |
| mastering-kit | `media/padworks-kit-h.mp4` y `-v.mp4` | portada |
| balanze | `media/padworks-balanze-el-auto.mp4` | portada |
| brandcut | `brandcut/media/promo/hero_brandcut_web.mp4` | portada y `/brandcut/` |
| el-tropiezo | `brandcut/media/padworks_el_tropiezo.mp4` | `/brandcut/` (galería, `padworks`) |
| elixir-compilado | `brandcut/media/elixir_compilado_web.mp4` | `/brandcut/` (galería, `elixir`, con sonido por `SOUND_ON`) |
| elixir-a-la-cara | `brandcut/media/elixir_reel_a_la_cara_web.mp4` | `/brandcut/` (galería, `elixira`) |
| elixir-la-pelea | `brandcut/media/elixir_reel_b_la_pelea_web.mp4` | `/brandcut/` (galería, `elixirb`) |
| tres-actitudes | `brandcut/media/tres_actitudes_martinmake_web.mp4` | `/brandcut/` (galería, `tres`) |
| el-rey | `brandcut/media/el_rey_ES_web.mp4` | `/brandcut/` (galería, `rey`) |
| lista-con-fotos | `brandcut/media/eventclick_lista_con_fotos.mp4` | `/brandcut/` (galería, `ec4`) |
| brandcut-teaser | `brandcut/media/teaser_brandcut_web.mp4` | `/brandcut/` (galería, `teaser`) |

Los 9 de la galería están en `GALLERY_ORDER` de `main` (`brandcut/index.html:736` en el PR), o sea visibles.

Hallazgos:

- **BAJO 3 · la música de Elixir ahora se retira en dos lugares.** En `main`, si Suno niega la licencia basta sacar `'elixir'` de `SOUND_ON` (`brandcut/index.html:742`). Con este PR, las páginas `/ver/elixir-compilado/`, `/ver/elixir-a-la-cara/`, `/ver/elixir-la-pelea/` y sus pares en inglés traen el archivo con música fijo. `tools/enlaces_videos.py:63` ya lo avisa, pero el comentario de `brandcut/index.html:737-741` no nombra el lugar nuevo. Arreglo: sumar una línea a ese comentario; y decidir qué pasa con los enlaces ya compartidos si se retiran (hoy darían 404).
- **BAJO 4 · «El rey» en inglés muestra el video en español.** `/watch/el-rey/` reproduce `el_rey_ES_web.mp4`. Es lo mismo que hace `main`: la versión en inglés espera tu veredicto (`brandcut/index.html:828-831`). Nada que corregir ahora.

## 170-3 · El botón: OK

Probado con Chrome sin ventana sobre un servidor local, a 1440 y a 390, en portada, `/brandcut/`, `/elixir/`, `/watch/el-rey/`, `/ver/el-rey/`, `/watch/mastering-kit/`, `/ver/elixir-1/` y `/watch/`. Sin errores de consola y sin desborde horizontal en ninguna.

| Caso | Qué hace | Resultado |
|---|---|---|
| El navegador no tiene portapapeles | muestra un campo con el enlace, ya seleccionado y con el foco | OK |
| No deja copiar (permiso denegado) | igual: campo con el enlace seleccionado | OK |
| Copiar permitido (computador) | copia y el botón dice «Link copied» / «Enlace copiado» 2,2 s | OK |
| Teléfono, compartir disponible | abre el menú con solo el enlace | OK (simulado) |
| Teléfono, compartir falla y copiar falla | cae al campo con el enlace | OK |
| Teléfono, la persona cancela el menú | no hace nada, no muestra error | OK |
| Sin JavaScript | el botón no aparece; el video conserva sus controles | OK |

- **Teclado:** se llega con Tab en orden lógico (marca, idioma, reproducir, compartir). Enter y Espacio lo activan. El foco se ve: borde de 2 px `#e08a64`. Tras copiar, el foco queda en el botón.
- **Lector de pantalla** (lo que el navegador entrega): rol botón, nombre «Share» / «Compartir», descripción «Share this video». Al copiar, el nombre pasa a «Link copied». El campo de respaldo tiene nombre «Copy this link:» / «Copia este enlace:».
- **A 390:** ningún botón queda fuera de la pantalla, tapado, ni pisa textos o botones vecinos. Contraste del texto: 16 : 1 o más en los botones chicos; 5,3 : 1 en el botón grande de las páginas de video.
- **Idioma:** en `/brandcut/`, `/ver/` y `/watch/` el botón y el enlace siguen el idioma de la página.

Hallazgos:

- **BAJO 5 · el campo de respaldo queda apretado en Elixir a 390.** Solo cuando fallan compartir y copiar a la vez. El campo entra en la misma fila que «Part 1 · 2:50 · Share»: «Part 1» se parte en dos líneas y el enlace se ve cortado (156 px). Se puede copiar igual. `index.html:994-995` y `elixir/index.html:46-47` (`.film-part .part-meta`). Arreglo: `flex-wrap: wrap` en `.part-meta` y `.part-meta .mm-share-link { flex: 1 0 100%; max-width: none; }`. Captura: `respaldo-elixir-390.jpg`.
- **BAJO 6 · el aviso «Enlace copiado» vive dentro del botón.** `compartir/compartir.js:36` pone `aria-live` en el `<span>` interior. Algunos lectores no anuncian regiones vivas dentro de un botón, y a los 2,2 s el nombre vuelve a «Share», que se puede anunciar de nuevo. Arreglo: un `<span role="status">` oculto a la vista, fuera del botón, que reciba «Enlace copiado»; el botón conserva su nombre.
- **BAJO 7 · desde las páginas en inglés, el enlace sigue el idioma del navegador.** En la portada y en `/elixir/` (solo en inglés), una persona con navegador en español copia `/ver/…`. Está hecho a propósito (`compartir/compartir.js:25-30`), pero quien comparte ve la página en inglés y manda una en español. Decisión tuya; el arreglo sería devolver siempre `/watch/` en esas páginas.
- **BAJO 8 · detalles.** Con `?lang=es` la portada dice «Compartir» en los dos videos de Pad Works y «Share» en el resto (igual que el resto de esa página, que solo traduce el kit). El botón chico mide 40 px de alto; para dedos se recomiendan 44 (`compartir/compartir.js:14`, `min-height`).

## 170-4 · Lo de antes sigue bien: OK

- `tools/prueba_sitio.py`: OK, código 0, 36 páginas (4 de antes + 32 nuevas), sin enlaces rotos ni videos faltantes.
- `tools/enlaces_videos.py`: código 0, «15 videos · 32 páginas», y no cambia ningún archivo: lo publicado es lo que el programa genera.
- Los cambios de la 164 están dentro y sin tocar.
- Sitemap: las 32 páginas nuevas están en `sitemap-videos.xml`, declarado en `robots.txt:17`. `sitemap.xml` sigue con las 3 de siempre.

| Página | `main` | PR | Diferencia | Comprimida |
|---|---|---|---|---|
| portada `index.html` | 119 330 B | 120 789 B | +1 459 B | +296 B |
| `brandcut/index.html` | 118 479 B | 119 668 B | +1 189 B | +151 B |
| `elixir/index.html` | 10 375 B | 10 668 B | +293 B | +59 B |

Más `compartir/compartir.js`: 5 054 B (2 306 B comprimido), una petición más por página, al final del `<body>`. La portada no carga imágenes nuevas: las de `compartir/img/` (812 KB en total, 20 a 123 KB cada una) solo las piden las páginas de video y las vistas previas.

- **BAJO 9 · el mapa nuevo hay que darlo de alta.** Si en Search Console está enviado solo `sitemap.xml`, Google igual lee `robots.txt`, pero conviene enviar también `sitemap-videos.xml`. Y `tools/enlaces_videos.py:22` (`FECHA`) se cambia a mano: es fácil olvidarla.

## 170-5 · Capturas: HECHAS

En `~/Documents/revision-170/`, 42 JPG, 3 MB. No están en el repo. Carga del Mac al tomarlas: 3 a 10.

- Portada a 1440 y 390, normal y con `?lang=es`: arriba y las secciones Elixir, Brandcut, Pad Works y Showrunner con su botón. La portada solo existe en inglés; `?lang=es` traduce el bloque del kit.
- «El rey» (vertical) y «Mastering Kit» (horizontal), en `/watch/` y `/ver/`, a 1440 y 390: primera pantalla y página entera.
- Galería de `/brandcut/` a 1440 y 390.
- El campo de respaldo: `respaldo-elixir-390.jpg`, `respaldo-watch-el-rey-390.jpg`, `respaldo-brandcut-el-rey-390.jpg`, `respaldo-portada-elixir-1440.jpg`.

## Lo que no se probó

- El menú de compartir de un teléfono real (iPhone, Android) ni WhatsApp armando la vista previa: eso solo se ve con la página ya publicada.
- Un lector de pantalla real (VoiceOver, TalkBack): revisé lo que el navegador le entrega, no lo que dice en voz alta.
- Safari y Firefox: solo Chrome.
- A 390, los casos «sin portapapeles» y «copiar denegado» sin menú de compartir: el Chrome de prueba sí trae ese menú, así que a 390 el respaldo se probó haciendo fallar las dos cosas.

## Lista para la nube (lo que corregiría)

1. `index.html:994` y `elixir/index.html:46`: `.part-meta` con `flex-wrap: wrap`, y el campo del enlace en su propia fila. (BAJO 5)
2. `compartir/compartir.js:36`: aviso «Enlace copiado» en un `role="status"` fuera del botón. (BAJO 6)
3. `brandcut/index.html:737-741`: nombrar `tools/enlaces_videos.py` en el comentario de Suno. (BAJO 3)
4. `tools/enlaces_videos.py:24-27`: una descripción por video; imagen propia para las listas. (BAJO 1)
5. `tools/enlaces_videos.py:99`: `hreflang="x-default"`. (BAJO 2)
6. `compartir/compartir.js:14`: `min-height` del botón chico a 44 px. (BAJO 8)
7. Solo si Martín lo pide: enlace siempre en inglés desde portada y `/elixir/`, `compartir/compartir.js:25-30`. (BAJO 7)

## Anotaciones

- La orden pedía comandos sin «cd … &&»: en esta sesión el directorio no persiste fuera del repo principal, así que usé «cd carpeta && comando» en las copias de trabajo.
- La revisión se hizo en una copia de solo lectura del commit `df17f574` (sin rama); la rama de la nube no se tocó.
- Las capturas esperaron 11 minutos: a las 13:44 la carga era 144; se tomaron desde las 13:55, con carga 10.
- Nada pidió permiso. Sin `main`, sin merge, sin PR, sin instalar, sin borrar, sin gasto.
