# Vista previa al compartir el enlace · 23-12-2026 (orden 87-3)

Rama `docs/vista-previa`, desde `origin/main` (`9a2d2e9`). **Solo medición y propuestas: no se cambió ninguna página.** Datos leídos de los archivos de `origin/main`; que las imágenes respondan en vivo se comprobó con `curl` sobre martinmake.com.

## Tabla por página (lo que hoy ven WhatsApp y LinkedIn)

Los rastreadores de WhatsApp y LinkedIn **no ejecutan JavaScript**: leen el HTML tal como está. Hoy el HTML de todas las páginas está en inglés, así que **la vista previa en español no existe en ninguna página** (el español de la portada, cuando se publique, y el de `/brandcut/` se pone con JavaScript después de cargar).

| Página | Título (`<title>`) | Descripción (`description`) | Título / descripción al compartir (`og:`) | Imagen |
|---|---|---|---|---|
| `/` | Martin Make — AI tools, apps and films by Martín Campos \| Santiago, Chile | Martín Campos's studio in Santiago, Chile: AI tools, apps and films. Elixir Creator, Brandcut reels, Pad Works audio plugins, Showrunner, Wattai and Lithic. | «Martin Make — AI tools, apps and films» / «…: Elixir Creator, Brandcut, Pad Works, Showrunner, Wattai and Lithic.» (distinto del `<title>`) | `media/og-martinmake.jpg` |
| `/brandcut/` | Brandcut by Martin Make — your brand, turned into a reel | Paste your website or your logo. In minutes, Brandcut gives you a reel with your brand. By Martin Make, Santiago, Chile. | «Brandcut by Martin Make» / «Paste your website or your logo. In minutes, you get a reel with your brand.» | `brandcut/media/og-brandcut.png` |
| `/elixir/` | Elixir Creator — a sci-fi saga made with AI · Martin Make | Elixir Creator: a sci-fi short made with AI. Original idea, script, music and production by Martín Campos. | «Elixir Creator · Martin Make» / «A sci-fi saga made with AI. Original idea, script, music and production by Martín Campos.» | `media/elixir-poster.jpg` |
| `/hire/` | Contact · Martin Make | — | — (sin etiquetas; es una redirección a `/#contact`, `noindex`) | — |

### Versión en español

| Página | Español hoy | Español propuesto |
|---|---|---|
| `/` | No existe en el HTML de `main`. | Título y descripción de `texts.js` de la portada bilingüe (`claude/project-thread-zvngre`, no publicada): «Martin Make — Herramientas de IA, apps y películas de Martín Campos \| Santiago, Chile»; descripción completa en ese archivo. Sirve para el buscador solo si el español tiene su propia dirección. |
| `/brandcut/` | `texts.js` trae «Brandcut de Martin Make — tu marca, convertida en reel» y descripción en español, pero solo se aplican con JavaScript. | Igual, con dirección propia. |
| `/elixir/`, `/hire/` | No hay. | — (decisión de Martín: traducir o no). |

### Imagen: existe, pesa menos de 1 MB, recorte

| Imagen | En vivo | Peso | Medidas (proporción) | Recortada a 1,91 : 1 (WhatsApp / LinkedIn) |
|---|---|---|---|---|
| `media/og-martinmake.jpg` | 200 `image/jpeg` | 97.894 bytes (96 KB) | 1200×630 (1,90) | Sin recorte. **Es un cuadro de la película (primer plano del rostro), sin nombre ni logo**: se lee bien, pero la tarjeta no dice quién es hasta que se lee el título. |
| `brandcut/media/og-brandcut.png` | 200 `image/png` | 126.855 bytes (124 KB) | 1200×630 (1,90) | Sin recorte; el texto queda dentro del encuadre. **Dice «From your brand to video»**, mientras la página dice «Your brand, in a reel.» (frase distinta). |
| `media/elixir-poster.jpg` | 200 `image/jpeg` | 69.714 bytes (68 KB) | 1280×546 (2,34) | Se recorta ~19 % del ancho (9 % por lado). Es una foto sin texto, así que el recorte no corta nada escrito. |

Todas las imágenes existen y pesan mucho menos de 1 MB.

## Simulación

`docs/reportes/vista-previa/simulacion_whatsapp_linkedin.jpg` (fuente: `simulacion.html`). **Es una aproximación hecha a mano**, no una captura de WhatsApp ni de LinkedIn: imagen recortada a 1,91 : 1 centrada, título y descripción cortados a 2 líneas. Incluye inglés (publicado) y español (propuesto) de la portada y de `/brandcut/`.

## Propuestas aparte (sin aplicar)

1. **Imagen de la portada con nombre:** hoy la tarjeta es una cara sin marca. Una imagen de 1200×630 con «Martin Make» y la frase del título (imagen nueva: la diseña Martín).
2. **Imagen de Brandcut con su frase actual** («Your brand, in a reel.» / «Tu marca, en un reel.»), o dejar la de hoy si Martín prefiere «From your brand to video».
3. **Un mismo título al compartir y en la pestaña** en la portada (hoy `og:title` es una versión corta del `<title>`): decisión de redacción; la mezcla `ensayo/web-junta` ya los iguala.
4. **`/elixir/`:** agregar `og:type`, `og:url`, `twitter:card = summary_large_image`, y `og:image:width/height/alt` (hoy solo tiene título, descripción e imagen). Lo mismo `og:image:alt` y tamaño en la portada.
5. **Español de verdad:** como los rastreadores no ejecutan JavaScript, para que el español se vea al compartir hace falta una dirección propia (`/es/`) con sus etiquetas en español; con el interruptor actual, quien comparte desde la versión en español envía igual la vista previa en inglés.
6. **`/hire/`:** si alguien comparte esa dirección, la tarjeta dice solo «Contact · Martin Make». Puede quedarse así; es una redirección.

Sin verificar: cómo recorta hoy cada aplicación (WhatsApp cambia el recorte entre iPhone y Android) y la caché de vista previa de cada una (suelen guardar el enlace días; al cambiar una imagen hay que pedir que se vuelva a leer). No se compartió ningún enlace de verdad.
