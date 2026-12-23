# Auditoría del sitio · martinmake.com · 23-12-2026

**Solo lectura.** No se cambió ninguna página ni video. Base auditada: `origin/main` = `6fc1de80` (lo que está publicado). Rama: `docs/auditoria-sitio`.

Páginas: `/` (index.html), `/brandcut/`, `/elixir/`, `/hire/` (aviso de 471 bytes que redirige a `/#contact`, con `noindex`).

## Cómo se midió

- **Enlaces, alt, títulos, idiomas:** lectura de los 4 HTML y de `brandcut/texts.js` (script propio de lectura; la parte de enlaces es la misma que la prueba nueva `chore/prueba-sitio`). Enlaces externos con `curl -I` (solo lectura).
- **Peso y pantallas:** servidor local (`python3 -m http.server`) y Chrome headless, uno a la vez, a 390, 768 y 1440 px, con caché apagada. Se midió la transferencia al abrir la página y después de recorrerla entera con scroll. No se pulsó ningún «play»: las películas largas no cuentan en esos números.
- **Capturas** (fuera del repo, en `/tmp/auditoria_sitio/`): `arriba_<pagina>_<ancho>.png` es lo primero que se ve al abrir (home, brandcut, elixir × 390/768/1440); `<pagina>_<ancho>.png` es la página entera (en la portada, el recorte empieza a media página por los efectos de scroll).
- **Límites:** el Chrome de prueba tiene idioma español, así que `/brandcut/` se midió y se vio **en español** (la versión inglesa se auditó por `texts.js`). El servidor local no comprime; con gzip los HTML pesan una cuarta parte (tabla abajo). No se probó en Safari/iPhone real.

## Arreglos aplicados · rama `fix/auditoria-sitio` (orden 59)

Alcance de la orden: arreglar lo que salió aquí **sin cambiar el diseño ni el mensaje**: enlaces, textos alternativos, títulos y tamaño de imágenes. Base: `origin/main` = `6fc1de80`. No se publicó nada.

| Tema | Qué salió en la auditoría | Qué se hizo |
|---|---|---|
| Enlaces | 0 rotos | **Nada que arreglar.** `tools/prueba_sitio.py` sobre esta rama: `OK`, salida 0 |
| Títulos | 0 repetidos, 0 ausentes | **Nada que arreglar** |
| Textos alternativos | 5 fotos de «Live photo station» con `alt=""` | **Arreglado**: texto alternativo descriptivo en las 5 (ver abajo). El logo `favicon.svg` queda con `alt=""` (decorativo, con el nombre al lado) |
| Tamaño de imágenes | miniaturas de 253 px (o menos) que descargaban archivos de 1.200–2.400 px | **Arreglado**: copias a 640 px (800 px la de Growl) y a 600 px el elenco de `/brandcut/`; los originales se quedan donde estaban |

Textos alternativos añadidos (`index.html`, sección «Live photo station»; describen la foto, no afirman que sea un evento real):

1. `foto-shoot`: «A photographer with a camera connected by a cable shooting a woman at a fashion show backstage»
2. `fotografa`: «A photographer showing a guest the shot on a phone connected to her camera»
3. `retrato-desfile`: «A woman in a grey draped dress walking a runway, with the audience seated on the left»
4. `pantalla`: «Guests standing in front of a large screen in an event venue»
5. `impresion-1`: «Two operators at a table with a laptop and a printer handing a printed photo to a guest»

Imágenes (archivos nuevos al lado de los originales; solo cambian las rutas en `index.html` y en la lista `CAST` de `brandcut/index.html`). SSIM contra el original reducido al mismo tamaño: 0,978–0,990 en las 10 (se ven igual a su tamaño real):

| Original | Peso | Copia | Peso | Ahorro |
|---|---|---|---|---|
| `media/foto-shoot.webp` | 109 KB | `foto-shoot-w640.webp` | 30 KB | −73 % |
| `media/fotografa.webp` | 224 KB | `fotografa-w640.webp` | 34 KB | −85 % |
| `media/retrato-desfile.webp` | 107 KB | `retrato-desfile-w640.webp` | 43 KB | −60 % |
| `media/pantalla.webp` | 163 KB | `pantalla-w640.webp` | 26 KB | −84 % |
| `media/impresion-1.webp` | 122 KB | `impresion-1-w640.webp` | 22 KB | −82 % |
| `media/growl-3d.webp` (adorno flotante de «How I work») | 187 KB | `growl-3d-w800.webp` | 32 KB | −83 % |
| `brandcut/media/cast/01_antonia_4x5_web.jpg` | 182 KB | `…-w600.jpg` | 48 KB | −74 % |
| `brandcut/media/cast/02_carolina_4x5_web.jpg` | 110 KB | `…-w600.jpg` | 25 KB | −77 % |
| `brandcut/media/cast/03_matias_4x5_web.jpg` | 123 KB | `…-w600.jpg` | 30 KB | −76 % |
| `brandcut/media/cast/04_hernan_4x5_web.jpg` | 168 KB | `…-w600.jpg` | 40 KB | −76 % |

Peso de imágenes descargadas (Chrome, caché limpia, recorriendo la página entera):

| Página | Antes | Después | Ahorro |
|---|---|---|---|
| `/` (390 y 1440 px) | 1.694 KB | 1.252 KB | **−442 KB** (−26 %) |
| `/brandcut/` a 1440 px | 2.529 KB | 2.079 KB | **−450 KB** (−18 %) |
| `/brandcut/` a 390 px | 2.381 KB | 1.930 KB | **−451 KB** (−19 %) |

El ahorro de la portada es menor que la suma de la tabla porque `retrato-desfile.webp` y `growl-3d.webp` siguen cargándose, a tamaño grande, en la demostración de la foto y en la sección Pad Works.

### Capturas antes y después

Mismo navegador, mismo ancho, mismo recorrido; «antes» = `origin/main`, «después» = esta rama. Cada pareja tiene SSIM 0,97–0,998 entre sí (idénticas a simple vista).

**Portada · Live photo station · 1440 px** (SSIM 0,970)

| Antes | Después |
|---|---|
| ![antes](capturas/portada_estacion_1440_antes.jpg) | ![después](capturas/portada_estacion_1440_despues.jpg) |

**Portada · Live photo station · 390 px** (SSIM 0,991)

| Antes | Después |
|---|---|
| ![antes](capturas/portada_estacion_390_antes.jpg) | ![después](capturas/portada_estacion_390_despues.jpg) |

**/brandcut/ · elenco · 1440 px** (SSIM 0,998)

| Antes | Después |
|---|---|
| ![antes](capturas/brandcut_elenco_1440_antes.jpg) | ![después](capturas/brandcut_elenco_1440_despues.jpg) |

**/brandcut/ · elenco · 390 px** (SSIM 0,998; el Chrome de prueba está en español, así que la página se ve en español)

| Antes | Después |
|---|---|
| ![antes](capturas/brandcut_elenco_390_antes.jpg) | ![después](capturas/brandcut_elenco_390_despues.jpg) |

### Prueba del sitio sobre esta rama

`python3 tools/prueba_sitio.py` (script de la rama `chore/prueba-sitio`, `56baede`) ejecutado con esta rama como raíz:

```
Páginas revisadas: 4 (brandcut/index.html, elixir/index.html, hire/index.html, index.html)
OK: sin enlaces internos rotos, sin videos faltantes, todas las páginas con título
exit=0
```

Además se comprobó que todas las rutas de imagen de `index.html` y `brandcut/index.html` apuntan a archivos que existen.

### Lo que NO se arregló en esta rama (y por qué)

Cada uno cambia el diseño o el mensaje, o necesita una decisión de Martín; la orden lo excluye.

- **«Free» vs «invitación»** (problema 1): decide Martín cuál es la verdad.
- **Portada sin `<h1>` y primera pantalla** (problema 2): es la propuesta de portada (`docs/propuesta-portada`, `feat/maqueta-portada`).
- **Idioma de la portada y `lang="es"`** (problema 3): hay que elegir idioma para Services y About.
- **Película de 81 MB fuera del repo** (problema 4), **videos pesados** (problema 6): ver la rama `docs/peso-videos`; no se reemplazó ningún video.
- **Fuentes de Google, adhesivos, textos de `/brandcut/` en JavaScript** (7, 9, 10): rediseño, no arreglo.

---

## Resumen

| | Resultado |
|---|---|
| Enlaces internos rotos | **0** (4 páginas; la prueba `tools/prueba_sitio.py` pasa) |
| Videos o pósters que no existen | **0** en lo que está activo. Hay 3 referencias muertas, todas dentro de comentarios o de un `<template>` dormido a propósito (ver «Nada que arreglar») |
| Enlaces externos | 8 de 8 responden 200. `app.martinmake.com` no resuelve, pero solo aparece dentro de un comentario |
| Imágenes sin atributo `alt` | **0** |
| Títulos repetidos | **0** (los 4 `<title>` y las 3 descripciones son distintos; `/hire/` repite el canonical de la portada a propósito) |
| Desborde horizontal, imágenes rotas, errores de consola, peticiones fallidas | **0** en las 4 páginas × 3 anchos |
| Problemas reales | 11, ordenados abajo (peso y pantallas medidos en este Mac) |

## Problemas, por importancia

### ALTA

**1. La portada promete «gratis» y `/brandcut/` dice «por invitación».**
- Portada, sección Brandcut: botón «Get your free reel».
- `/brandcut/`: botón «Request your invitation» (en español «Pide tu invitación») y el texto «It is not an open app. Each brand gets its own invitation, by email» (`texts.js`, `inv1_text`).
- Quien llega desde la portada espera un reel gratis y inmediato y se encuentra con una lista de espera. Es la primera fricción del embudo.
- Decide Martín: qué es lo cierto hoy. Arreglo: una de las dos frases, en un solo lugar (el botón de la portada es `index.html`, línea ~1307).

**2. La portada no dice qué hace Martín, y no tiene `<h1>`.**
- Lo primero que se ve a 390, 768 y 1440 px es «Elixir Creator.» y su película. Nada dice quién es Martín ni qué ofrece; eso solo está en el `<title>` y en la meta descripción.
- No hay ningún `<h1>` en `index.html` (`/brandcut/` y `/elixir/` sí lo tienen; el de `/brandcut/` se escribe con JavaScript).
- Está desarrollado en `docs/arki/PROPUESTA_PORTADA.md` (rama `docs/propuesta-portada`).

**3. La portada mezcla idiomas: `lang="es"`, nueve secciones en inglés y dos en español.**
- `index.html` línea 2 declara `lang="es"`. Elixir, Brandcut, How I work, Pad Works, Showrunner, Wattai, Lithic, EventClick y Live photo station están en inglés; **Services** («¿Tienes una idea? La hacemos realidad.», las tarjetas de servicios y «Conversemos») y **About** («Solo indie developer desde Santiago… Diseño, construyo y publico apps…») están en español, bajo una barra de menú en inglés («Services», «About», «Contact →»).
- Medido: 31 bloques de texto en inglés y 7 en español reconocibles en el texto visible (el resto son nombres, cifras y etiquetas sin idioma claro).
- Efecto: el visitante que lee inglés se topa con el bloque de servicios, justo donde se decide contratar, en otro idioma; y `lang="es"` hace que los lectores de pantalla lean el inglés con voz española y que el navegador no ofrezca traducir.
- El interruptor ES/EN completo existe solo en la rama local `portada-orden` (sin publicar ni respaldada en origin). Hasta que se publique, hay que elegir: traducir Services/About al inglés o dejarlos en español declarándolo con `lang="es"` en esas secciones, y poner `lang="en"` en la página. Decide Martín.

**4. La película principal depende de un archivo de 81 MB en un bucket de terceros.**
- `https://d2ol7oe51mr4n9.cloudfront.net/user_…/3f68f36e-….mp4` (S3 por CloudFront, 80.839.000 bytes), usado en `/` y en `/elixir/`. No está en el repo.
- Hoy responde 200. Si esa cuenta de generación cambia o expira el enlace, la película de la portada deja de existir sin que el repo lo note. Además, 81 MB sin versión liviana pesa mucho en datos móviles (`preload="none"`, así que solo se descarga al pulsar play).
- Decide Martín: guardar una copia propia y una versión web más liviana. No se descargó ni se movió nada.

### MEDIA

**5. `/brandcut/` en tablet y escritorio descarga 3,5 MB de video de fondo apenas abre.**
- A 390 px el muro de fondo es solo un póster: 0,31 MB al abrir y ~3,3 MB tras recorrer la página (con caché normal).
- A 768 px (y, por tener los mismos archivos, a 1440): ~3,7 MB al abrir, de los cuales 3,5 MB son `muro_1280x720.mp4`, y ~3,9 MB tras el scroll (caché normal, primera visita).
- Con la caché apagada (peor caso) la misma página llegó a 16,3 MB: el muro se pidió 3 veces (3 bloques de fondo con el mismo archivo) y se bajaron más videos de la galería. Con caché normal esa repetición no debería ocurrir, pero no se midió una visita real en Safari/iPhone; el número de 16,3 MB no es lo que pagaría un visitante normal.
- Tocar ese video (más liviano o solo póster en tablet) cambia lo que se ve: queda como propuesta de Martín, no se hizo.

**6. Varios videos pesan mucho para su duración.**

| Video | MB | s | Mbps | Medidas |
|---|---|---|---|---|
| `brandcut/media/promo/hero_brandcut_web.mp4` | 8,16 | 35,5 | 1,8 | 720×1280 |
| `brandcut/media/tres_actitudes_martinmake_web.mp4` | 7,89 | 10,3 | **6,1** | 720×1280 |
| `brandcut/media/elixir_compilado_web_respaldo_mudo.mp4` | 7,83 | 60,0 | 1,0 | 720×1280 |
| `brandcut/media/promo/promo_EN_musicaA_web.mp4` | 7,59 | 35,5 | 1,7 | 720×1280 (**sin usar**, ver 8) |
| `brandcut/media/elixir_compilado_web.mp4` | 7,43 | 60,1 | 1,0 | 720×1280 |
| `brandcut/media/el_rey_ES_web.mp4` | 7,35 | 14,0 | **4,2** | 1080×1920 |
| `brandcut/media/padworks_el_tropiezo.mp4` | 7,31 | 14,7 | **4,0** | 1080×1920 |
| `media/showrunner-teaser.mp4` | 5,61 | 10,0 | **4,5** | 1280×720 |
| `brandcut/media/reels/eventclick_2_lo_que_ves_web.mp4` | 4,79 | 14,0 | 2,7 | 1080×1920 |
| `brandcut/media/elixir_reel_b_la_pelea_web.mp4` | 4,58 | 14,0 | 2,6 | 720×1280 |
| `brandcut/media/reels/eventclick_1_pregunta_de_temporada_web.mp4` | 4,64 | 11,1 | 3,3 | 1080×1920 |
| `brandcut/media/muro_1280x720.mp4` | 3,59 | 10,0 | 2,9 | 1280×720 |
| `brandcut/media/elixir_reel_a_la_cara_web.mp4` | 3,39 | 14,0 | 1,9 | 720×1280 |
| `brandcut/media/eventclick_lista_con_fotos.mp4` | 2,67 | 14,9 | 1,4 | 1080×1920 |
| `media/padworks-landing.mp4` | 1,73 | 10,1 | 1,4 | 720×1280 |
| `brandcut/media/teaser_brandcut_web.mp4` | 1,20 | 27,0 | 0,36 | 720×1280 |
| `brandcut/media/muro_540x960.mp4` | 0,63 | 10,0 | 0,50 | 540×960 |
| `media/wattai-w.mp4` | 0,47 | 5,0 | 0,74 | 720×1280 |

Los cuatro en negrita (4–6 Mbps) llevan entre 2 y 4 veces más bits por segundo que la mayoría (~1–2 Mbps); dos de ellos son 1080×1920, con 2,25 veces más píxeles. No se tocó ninguno.

**7. Tipografías: la portada y `/elixir/` las piden a Google; `/brandcut/` las trae propias.**
- Portada y `/elixir/`: 96 KB de fuentes desde `fonts.gstatic.com` en cada carga (una petición a un tercero antes de pintar el texto). `/brandcut/` usa `brandcut/fonts/*.woff2` propios (con `LICENSE.txt`).
- Es una inconsistencia, no una falla visible. Unificar a las propias quitaría la dependencia.

**8. Peso sin uso en el repo.**
- `brandcut/media/promo/promo_EN_musicaA_web.mp4` (7,6 MB) y su póster: ningún HTML ni JS los usa desde el 19-12 (la orden dijo que se quedan).
- `media/showrunner-teaser.mp4` (5,6 MB) quedará sin uso cuando se publique `video/showrunner-test3`.
- No afecta lo que descarga el visitante (no se piden), solo el tamaño del repo (`media/` 9,3 MB, `brandcut/media/` 89 MB).

**9. Los textos de `/brandcut/` se escriben con JavaScript.**
- En el HTML, el `<h1>` y casi todos los textos están vacíos (`data-t="…"`); `texts.js` los rellena. Un buscador o una vista previa sin JavaScript ve el `<title>` y la descripción, pero ninguna página legible.
- Es una decisión de diseño (un solo archivo de textos, ES/EN). Riesgo bajo para buscadores que ejecutan JS; real para vistas previas y lectores simples.

### BAJA

**10. Los adhesivos fijos tapan texto en pantallas angostas.**
- A 390 px, el adhesivo fijo «MADE BY Martín Campos» (abajo a la izquierda) queda encima de una línea de texto de la sección Brandcut («Paste your website or your logo…», `arriba_home_390.png`), y la columna de logos de la derecha queda justo debajo del botón del menú. A 768 px, los logos laterales quedan pegados al borde del contenido.
- Son elementos fijos: tapan esa franja mientras se hace scroll. No hay desborde horizontal ni nada cortado en el documento.

**11. Mezcla de idiomas en `/brandcut/`: no hay errores, hay decisiones.**
- En `/brandcut/` en inglés, `texts.js` contiene a propósito: los mensajes de WhatsApp (`Hola, quiero …`, 4 claves `price_*_wa` y `cal_wa_message`) y los textos de publicaciones de ejemplo de marcas chilenas (Kazumare Sushi, Café Lumbra, Taller Nudo) en español dentro del `alt`.
- En español, `post01_alt` cita en inglés el post de Pad Works (es una cita).
- Las claves están completas: 201 en inglés y 204 en español, **ninguna falta** (en el español sobran 3: `back_short`, `elixir_music`, `wa_message`, sin uso en inglés).
- La mezcla que sí importa es la de la portada (problema 3), no la de `/brandcut/`, que se resuelve con el interruptor de idioma.
- Decide Martín: si el mensaje de WhatsApp debe ir en el idioma de la página.

## Nada que arreglar (comprobado)

_(El idioma de la portada sí tiene arreglo: problema 3.)_

- **Enlaces internos:** ninguno roto, ni anclas (`#brandcut`, `#showrunner`, etc.).
- **`/hire/`:** redirige bien a `/#contact`; está en `noindex`; no aparece en el sitemap.
- **Referencias muertas dentro de comentarios o `<template>`:** `brandcut/index.html` línea 119 (comentario), líneas 574–589 (`<template id="promo">` con `brandcut_se_cayo_el_sistema.mp4/.jpg`, que ya no existen) y línea 824 (`el_rey_EN_web.mp4`, comentario sobre algo pendiente de veredicto). Están desactivadas a propósito; si se reactiva el `<template>` hay que restaurar esos dos archivos. La prueba nueva los ignora.
- **`alt`:** en ejecución, todas las imágenes visibles tienen texto alternativo salvo el logo (`favicon.svg`, decorativo, con el nombre al lado) y 5 fotos del paso a paso de «Live photo station» en la portada (`alt=""`, con título y descripción al lado: aceptable, mejorable).
- **Títulos y descripciones:** únicos. `og:image` y `canonical` presentes en `/`, `/brandcut/` y `/elixir/`.

## Peso por página (Chrome, sin compresión)

Las cifras son con la caché apagada (peor caso); para `/brandcut/` se agrega entre paréntesis la medición con caché normal. En la portada no se repitió la medición con caché normal, así que sus 4,1 MB pueden estar algo inflados por peticiones repetidas.

| Página | HTML | HTML con gzip | 390: abrir / tras scroll | 768: abrir / tras scroll | 1440: abrir / tras scroll | Peticiones |
|---|---|---|---|---|---|---|
| `/` | 107,4 KB | 26,0 KB | 0,92 / 4,12 MB | 0,70 / 4,10 MB | 0,70 / 4,10 MB | 31–33 |
| `/brandcut/` (+ `texts.js` 34,6 KB) | 118,4 KB | 28,7 KB | 0,31 / 6,01 MB (caché normal: 0,31 / 3,3) | 4,18 / 16,29 MB (caché normal: 3,7 / 3,9) | 3,99 / 16,29 MB (igual que 768, no medido aparte) | 46–56 |
| `/elixir/` | 7,4 KB | 2,7 KB | 0,29 / 0,41 MB | 0,41 / 0,41 MB | 0,24 / 0,41 MB | 22 |
| `/hire/` | 0,5 KB | 0,3 KB | redirige a `/` | redirige a `/` | redirige a `/` | – |

En la portada, tras el scroll: ~1,7 MB de imágenes, ~2,2 MB de video (`padworks-landing.mp4` 1,7 MB y `wattai-w.mp4` 0,46 MB, que corren solos) y 96 KB de fuentes. Las películas largas (Elixir, 81 MB) solo bajan al pulsar play.

## Cómo se ve (390 · 768 · 1440)

- **Portada:** sin desborde horizontal a ningún ancho; el menú pasa a botón de hamburguesa a 390 y 768; los bloques Showrunner, Wattai y Lithic se apilan bien y los videos mantienen su proporción. Altura de la página: 15.676 px a 390, 18.324 a 768, 14.349 a 1440.
- **`/brandcut/`:** sin desborde; 390 px muestra la galería en dos columnas con los títulos completos; a 768 y 1440 el fondo es el muro de video.
- **`/elixir/`:** sin desborde; 3.112 px de alto a 390.
- **Texto pequeño:** `/brandcut/` tiene 61 elementos con texto de menos de 11 px (en su mayoría etiquetas en mayúsculas con fuente monoespaciada, p. ej. «MARCA PAD WORKS», «RECETA …»; no se verificó elemento por elemento) y la portada 8. Se leen en pantalla, pero a 390 px quedan al límite.
- **Zonas táctiles de menos de 24 px:** 3 a 390 px en la portada y 13 a 1440 (no se identificó cuáles); `/brandcut/` y `/elixir/`, 2–3.

## Qué queda sin guardar (ver `docs/ESTADO.md`)

Fuera de lo auditado: dos ramas locales (`portada-orden` y `showrunner-page`) existen solo en este Mac.
