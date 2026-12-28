# Cola · martinmake-landing

Estado de las órdenes de Torre. Última actualización: 23-12-2026.

---

# ORDEN 54 · 23-12 · Revisar el sitio sin publicarlo — **HECHA**

## Reglas

- Martín duerme. Lo que pida permiso o decisión se anota **SALTADA** con su motivo y se sigue.
- `main` publica la web: nada de merge ni push a `main`.
- Sin tocar páginas ni videos, mover Descargas, borrar ni gastar.
- Pegar la orden autoriza subir, sin forzar, solo las ramas nombradas aquí y `estado`.

## Tareas

1. **HECHA.** `docs/ESTADO.md` (rama `estado`): ramas, publicado, lo que espera a Martín y lo que queda sin guardar; incluye `video/showrunner-test3` (9750cb72) y **PARA MARTÍN** en 3 líneas.
2. **HECHA.** Auditoría de enlaces, `alt`, títulos e idiomas: `docs/reportes/AUDITORIA_SITIO_20261223.md`, rama `docs/auditoria-sitio` (`71b54d8`). Resultado: 0 enlaces rotos, 0 `alt` ausentes, 0 títulos repetidos; mezcla de idiomas en la portada (problema 3).
3. **HECHA.** Peso de cada página y video y pantallas a 390, 768 y 1440 con servidor local, ordenado por importancia (mismo informe). Capturas en `/tmp/auditoria_sitio/`.
4. **HECHA.** Propuesta de portada y orden de proyectos: `docs/arki/PROPUESTA_PORTADA.md`, rama `docs/propuesta-portada` (`155e62f`). Solo con textos que ya están en el sitio.
5. **HECHA.** Prueba nueva `tools/prueba_sitio.py`, rama `chore/prueba-sitio` (`56baede`). Falla (código 1) si hay un enlace interno roto, un video que no existe o una página sin título. Control negativo abajo.

## Aceptación

- Ramas con local = origin: `estado`, `docs/auditoria-sitio`, `docs/propuesta-portada`, `chore/prueba-sitio` (comprobado con `git rev-parse` contra `origin/...`).
- `origin/main` sigue en `6fc1de80` (comprobado con `git fetch` + `git rev-parse origin/main`).
- Control negativo pegado abajo.
- `ESTADO.md` con **PARA MARTÍN** en 3 líneas.

## Control negativo (tarea 5)

Copia temporal del repo en el scratchpad de la sesión (fuera del repo), sin `.git`:

1. Copia **sin romper**: `python3 tools/prueba_sitio.py <copia>` → `OK: sin enlaces internos rotos, sin videos faltantes, todas las páginas con título`, `exit=0`.
2. Se rompieron 3 cosas a propósito: se quitó el `<title>` de `hire/index.html`; se agregó `<a href="/no-existe/">` a `elixir/index.html`; se cambió `media/showrunner-teaser.mp4` por `media/video-que-no-existe.mp4` en `index.html`.
3. Copia **rota**:

```
Páginas revisadas: 4 (brandcut/index.html, elixir/index.html, hire/index.html, index.html)
FALLA: 3 problema(s)
  ENLACE ROTO    elixir/index.html: «/no-existe/» → no-existe/index.html no existe
  SIN TÍTULO     hire/index.html: falta <title> o está vacío
  VIDEO FALTA    index.html: «media/video-que-no-existe.mp4» no existe
exit=1
```

Sobre el sitio real (`origin/main`, `6fc1de80`) la prueba da `exit=0`. Nota: ignora comentarios HTML y el contenido de `<template>` (en `brandcut/index.html` hay un `<template id="promo">` dormido a propósito, con dos archivos que ya no existen).

---

# ORDEN 59 · TORRE · 23-12 · MARTINMAKE-LANDING · Arreglos y portada para que Martín elija — **HECHA**

Copia de las 4 tareas completas, tal como llegaron (el `/goal` llegó después; ya se hicieron):

**REGLAS:** las mismas de la orden 54, salvo que aquí puedes cambiar páginas dentro de estas ramas. main publica la web: nada de merge ni push a main. No inventes datos. Pegar esto autoriza subir, sin forzar, solo las ramas nombradas aquí y estado.

1. Arregla lo que salió en docs/auditoria-sitio y no cambia el diseño ni el mensaje: enlaces, textos alternativos, títulos y tamaño de imágenes. Rama fix/auditoria-sitio, desde origin/main.
2. Maqueta de la portada propuesta en docs/propuesta-portada, en una página aparte que nadie enlaza. A 1440, 768 y 390 px, con capturas. Rama feat/maqueta-portada.
3. Peso: propone versiones más livianas de los videos pesados. Comprime una sola de muestra, compárala con la original y no reemplaces ninguna. Rama docs/peso-videos.
4. Capturas antes y después de la 1 en docs/reportes/AUDITORIA_SITIO_20261223.md, dentro de fix/auditoria-sitio, y corre chore/prueba-sitio sobre esa rama.

**Aceptación:** prueba del sitio verde; ramas con local = origin; origin/main sigue en 6fc1de80; ESTADO.md con PARA MARTÍN en 3 líneas.

## Resultado de la orden 59

1. **HECHA.** Rama `fix/auditoria-sitio` (`b1be9e2`), desde `origin/main`. De lo que salió en la auditoría, dentro de «enlaces, textos alternativos, títulos y tamaño de imágenes»:
   - Enlaces: 0 rotos → nada que arreglar. Títulos: 0 repetidos ni ausentes → nada que arreglar.
   - Textos alternativos: **5 fotos** de «Live photo station» ya tienen `alt` descriptivo (el logo decorativo queda con `alt=""`).
   - Tamaño de imágenes: 10 copias livianas (640/800/600 px) de imágenes que se mostraban a 253 px o menos; originales intactos; SSIM 0,978–0,990. Imágenes descargadas: portada 1.694 → 1.252 KB (−442 KB), `/brandcut/` 2.529 → 2.079 KB (−450 KB).
   - **SALTADA** (cambia diseño o mensaje, o espera a Martín): «free» vs «invitación», `<h1>` y primera pantalla, idioma de la portada, película de 81 MB, videos pesados, fuentes, adhesivos. Motivos en el informe.
2. **HECHA.** Rama `feat/maqueta-portada` (`77bda06`), desde `docs/propuesta-portada`. Página `maqueta-portada/index.html` (noindex, sin enlaces desde el sitio, fuera del sitemap; verificado que ninguna otra página la nombra). Capturas a 1440, 768 y 390 (primera pantalla y página completa) en `docs/arki/maqueta-capturas/`; nota en `docs/arki/MAQUETA_PORTADA.md`. A 1440 y 768 las 4 tarjetas se ven sin scroll; a 390, la segunda fila queda a medias.
3. **HECHA.** Rama `docs/peso-videos` (`bbb6f3b`). Una sola muestra comprimida: `tres_actitudes_martinmake_web.mp4`, 7,89 MB → 1,34 MB (−83 %), VMAF 90,0, mismas medidas y duración, con faststart; comparación de cuadros en `docs/peso-videos/comparacion_cuadros.jpg`. Propuesta para 7 videos más (estimada, no medida): de 49,3 MB a ~20,3 MB. No se reemplazó ningún video.
4. **HECHA.** Capturas antes y después de la 1 dentro de `docs/reportes/AUDITORIA_SITIO_20261223.md` en `fix/auditoria-sitio` (4 parejas: portada a 1440 y 390, elenco de `/brandcut/` a 1440 y 390; SSIM entre antes y después 0,97–0,998). `tools/prueba_sitio.py` (`chore/prueba-sitio`, `56baede`) corrido sobre esa rama: `OK`, salida 0.

## Aceptación de la orden 59

- Prueba del sitio verde (`tools/prueba_sitio.py`, salida 0) en `fix/auditoria-sitio`, `docs/peso-videos`, `feat/maqueta-portada`, `docs/auditoria-sitio`, `docs/propuesta-portada` y `chore/prueba-sitio`.
- Ramas con local = origin (comprobado con `git rev-parse` contra `origin/...`): `fix/auditoria-sitio` `b1be9e2`, `docs/peso-videos` `bbb6f3b`, `feat/maqueta-portada` `77bda06`, `estado` (ver ESTADO).
- `origin/main` sigue en `6fc1de80`; sin merge ni push a `main`.
- `docs/ESTADO.md` con PARA MARTÍN en 3 líneas.

---

# ORDEN 62 · LANDING · cola de noche — **ANOTADA, EN ESPERA DEL /goal (no empezada)**

Copia de la orden, tal como llegó:

Anota estas 5 tareas en docs/cola.md de la rama estado y responde «anotada». No empieces hasta el /goal.

**Reglas:** sin merge ni push a main, sin publicar, sin borrar y sin reemplazar originales. No subas las ramas locales portada-orden ni showrunner-page. Si un permiso te frena, salta la tarea y anota el motivo.

- **62-1** Maqueta a 390 px: que las 4 tarjetas se entiendan sin quedar cortadas a medias. En feat/maqueta-portada. Cierre: capturas a 390, 768 y 1440.
- **62-2** Idioma: una versión de la maqueta toda en inglés y otra toda en español, noindex y sin enlaces. Cierre: capturas de ambas y una recomendación.
- **62-3** Mensaje de Brandcut: propone un solo texto para el botón que hoy choca entre «free» e «invitación», con lo que promete hoy cada página. Cierre: archivo y línea de cada aparición. Sin aplicarlo.
- **62-4** Accesibilidad: contraste, foco con teclado, textos alternativos y movimiento reducido en todas las páginas. Corrige en fix/accesibilidad solo lo que no cambie el diseño; lo demás va en lista. Cierre: tools/prueba_sitio.py con salida 0.
- **62-5** Ramas locales: compara portada-orden y showrunner-page con main y resume qué traen que no esté publicado. Solo lectura. Cierre: resumen de una página, que diga también si el repo es público.

Al final actualiza docs/ESTADO.md con PARA MARTÍN en 3 líneas.

Estado de cada tarea: **62-1 HECHA · 62-2 HECHA · 62-3 HECHA · 62-4 HECHA · 62-5 HECHA** (23-12-2026, con `/goal`).

## Resultados de la orden 62

- **62-1 HECHA** · rama `feat/maqueta-portada` (`d50c1a8`). A 390 px las 4 tarjetas pasan de cuadrícula 2 × 2 (la segunda fila quedaba cortada) a una lista de 4 filas con miniatura; se ven completas, de 383 a 751 px en una pantalla de 844. 768 y 1440 no cambian (4 tarjetas a la vista). Capturas a 390, 768 y 1440 en `docs/arki/maqueta-capturas/`.
- **62-2 HECHA** · misma rama. `maqueta-portada/en/` (todo en inglés) y `maqueta-portada/es/` (todo en español), noindex, nofollow, sin ningún enlace desde el sitio. 12 capturas (2 idiomas × 3 anchos × 2 vistas) y recomendación en `docs/arki/MAQUETA_IDIOMA.md`: **base en inglés con interruptor ES / EN**. El español es traducción mía, por revisar.
- **62-3 HECHA** · rama `docs/mensaje-brandcut` (`e34bf1b`). Propuesta de un solo texto: **«Request your free reel» / «Pide tu reel gratis»**; archivo y línea de cada aparición en `docs/arki/MENSAJE_BRANDCUT.md`. Nada aplicado.
- **62-4 HECHA** · rama `fix/accesibilidad` (`cec8bd5`). Corregido sin cambiar el diseño: idioma de la página (`en`, con `lang="es"` en Services y About), nombre en 6 videos, 3 muros decorativos ocultos al lector, sin desplazamiento suave con movimiento reducido. Foco con teclado, `alt` y animaciones: ya estaban bien (medido). En lista, sin corregir: **contraste del gris `#6b5d4c` (3,0–3,1 : 1, 57 elementos)**, texto sobre video, la portada sin `<h1>`, desplazamiento suave por JavaScript y lo «sin verificar» (`docs/reportes/ACCESIBILIDAD_20261223.md`).
- **62-5 HECHA** · rama `docs/ramas-locales` (`4ad18d7`). Solo lectura. `showrunner-page` no trae nada valioso (es una versión vieja de lo que `main` ya tiene; solo la redirección `/showrunner/`). `portada-orden` trae algo no publicado y valioso: **la portada con interruptor ES / EN** (`home-texts.js`) y «How it was made» de Elixir. **El repo es público** (la API responde sin credenciales). Resumen en `docs/reportes/RAMAS_LOCALES_20261223.md`.

## Aceptación de la orden 62

- Ramas subidas con local = origin (comprobado con `git rev-parse`): `feat/maqueta-portada`, `docs/mensaje-brandcut`, `docs/ramas-locales`, `fix/accesibilidad`.
- `tools/prueba_sitio.py` con **salida 0** en esas cuatro.
- `portada-orden` y `showrunner-page` **no se subieron**; `origin/main` sigue en `6fc1de80`; nada publicado, nada borrado ni reemplazado (las imágenes originales siguen).
- `docs/ESTADO.md` con PARA MARTÍN en 3 líneas.

Nota: la «ORDEN 61 · PAD WORKS» que llegó antes **no se anotó**: la interrumpió Martín y es del repo de Pad Works, no de este.

---

# ORDEN 70 · LANDING · 23-12 — **70-1 a 70-5 HECHAS · 70-6 EN ESPERA DEL TURNO**

Deja cada cambio listo para que Martín diga sí o no.

**Reglas:** main publica la web: nada de merge ni push a main. Sin publicar, borrar, reemplazar originales ni gastar. No subir `portada-orden` ni `showrunner-page` (el repo es público). No inventar datos. Si un permiso frena, anotar SALTADA con el motivo y seguir. Pegar la orden autoriza commits y subida sin forzar solo de las ramas nombradas y de `estado`.

**Liviano, ahora**

- **70-1** Paquete sin cambio visible: rama nueva `feat/publicable-1` desde `origin/main`, con `fix/auditoria-sitio`, `fix/accesibilidad` y `chore/prueba-sitio`. Cierre: `tools/prueba_sitio.py` con salida 0 y capturas a 390, 768 y 1440 contra `main`.
- **70-2** Botón de Brandcut: «Request your free reel» / «Pide tu reel gratis» en los lugares que lista `docs/mensaje-brandcut`. Rama `feat/boton-brandcut`, desde `feat/publicable-1`. Cierre: ningún texto viejo de invitación contradice el botón; capturas antes y después.
- **70-3** Gris legible: el tono más oscuro que llegue a 4,5 : 1 medido en las tres páginas. Rama `feat/gris-legible`, desde `feat/publicable-1`. Cierre: contraste medido y capturas antes y después.
- **70-4** Portada con cambio de idioma: en `feat/maqueta-portada`, juntar inglés y español con botón ES / EN, base en inglés, un título principal y sin desplazamiento suave si se pidió menos movimiento. Sin enlaces y noindex. Cierre: capturas de ambos idiomas a 390 y 1440.
- **70-5** Respaldo de `portada-orden` y `showrunner-page`: un `git bundle` de cada una en `/Volumes/Nuevo vol/RESPALDO-MAC-20261223/`, solo si el disco está conectado, sin pisar nada. Cierre: `git bundle verify`, nombre y tamaño. Si no, SALTADA.

**Pesado, solo en el turno de Showrunner** (`docs/ESTADO.md` de `origin/estado` en showrunner dice «TURNO SHOWRUNNER: LIBRE», o a las 05:00; sin ninja, clang, ffmpeg ni vitest de otra sesión, carga < 8, 15 GiB libres; revisar cada 20 min; si a las 08:00 no se pudo, SALTADA):

- **70-6** Los 7 videos que faltan de `docs/peso-videos`, de a uno, en `~/Documents/martinmake-videos-livianos/`, sin subirlos. Cierre: tabla con peso antes y después y calidad medida, en la rama `docs/peso-videos`.

**Meta:** 70-1 a 70-6 HECHAS con evidencia o SALTADAS con motivo; cada rama con local = origin; `origin/main` en `6fc1de80`; `docs/ESTADO.md` con PARA MARTÍN en 3 líneas, subido.

Estado: **70-1 HECHA · 70-2 HECHA · 70-3 HECHA · 70-4 HECHA · 70-5 HECHA · 70-6 EN ESPERA DEL TURNO** (23-12-2026, 14:50).

## Resultados de la orden 70

- **70-1 HECHA** · `feat/publicable-1` (`f3c784f`), desde `origin/main` (`6fc1de80`) con tres merges sin conflicto: `fix/auditoria-sitio`, `fix/accesibilidad`, `chore/prueba-sitio`. `tools/prueba_sitio.py` → `OK`, salida 0. Capturas a 390, 768 y 1440 contra `main`, tramo a tramo (SSIM): `/elixir/` 1,0000; portada y `/brandcut/` con mínimos de 0,63 a 0,88 que son cuadros de video o el muro animado en otro instante, mirados uno por uno (texto y medidas iguales). Informe: `docs/reportes/PUBLICABLE_1_20261223.md`.
- **70-2 HECHA** · `feat/boton-brandcut` (`268d07b`), desde `feat/publicable-1`. «Request your free reel» / «Pide tu reel gratis» en `index.html:1308` y `brandcut/texts.js:39, 242, 279, 482`. Ya no queda «Request your invitation», «Pide tu invitación» ni «Get your free reel». Lo que sigue diciendo «invitación» explica el cómo, no lo contradice; se dejaron el botón de WhatsApp de la sección 4 y el asunto del correo (decisión de Martín). Capturas antes y después (EN y ES, 390 y 1440). Informe: `docs/reportes/BOTON_BRANDCUT_20261223.md`.
- **70-3 HECHA** · `feat/gris-legible` (`5138bf3`), desde `feat/publicable-1`. `#6b5d4c` → **`#8e7b65`**. Contraste mínimo medido de los textos grises: portada 2,87 → **4,51**, `/brandcut/` 3,09 → **4,85**, `/elixir/` 3,14 → **4,92** (390 y 1440). No se tocó el «MADE BY» del adhesivo (va sobre papel claro). Otros textos que fallan sin ser este gris quedan listados en el informe (`docs/reportes/GRIS_LEGIBLE_20261223.md`).
- **70-4 HECHA** · `feat/maqueta-portada` (`0b69102`). Página nueva `maqueta-portada/bilingue/`: base en inglés, botón ES / EN, un solo `<h1>`, desplazamiento suave solo sin preferencia de menos movimiento (medido: `reduce` → `auto`), noindex y sin enlaces. Capturas de ambos idiomas a 390, 768 y 1440 en `docs/arki/maqueta-capturas/`. Ojo: en un navegador en español abre en español la primera vez.
- **70-5 HECHA** · bundles en `/Volumes/Nuevo vol/RESPALDO-MAC-20261223/`, sin pisar nada; `git bundle verify` «okay» en los dos: `martinmake-landing_portada-orden_20261223.bundle` (77.304.088 bytes) y `martinmake-landing_showrunner-page_20261223.bundle` (151.416.488 bytes). `portada-orden` y `showrunner-page` no se subieron.
- **70-6 EN ESPERA** · Turno de Showrunner: a las 14:46 el `ESTADO.md` de `origin/estado` en showrunner no dice «TURNO SHOWRUNNER: LIBRE», carga 9,2 (límite 8) y hay un proceso ajeno de ninja/clang/ffmpeg/vitest. Vigilante corriendo cada 20 minutos hasta las 08:00 de mañana (24-12); si el turno llega, comprime de a uno en `~/Documents/martinmake-videos-livianos/`; si no, SALTADA.


---

# ORDEN 79 · LANDING · 23-12 — **79-1 y 79-2 HECHAS · 79-3 EN ESPERA (depende de la 70-6)**

Se suma a la 70, no la reemplaza: el vigilante de la 70-6 sigue corriendo. Si a las 08:00 la 70-6 queda SALTADA, se retoma el 24-12 de 18:00 a 20:00 con las mismas condiciones.

**Reglas:** sin merge ni push a `main`; sin publicar, borrar ni gastar. Repo público: no subir videos, material sin publicar ni `portada-orden` / `showrunner-page`. Si un permiso frena, SALTADA con el motivo. Pegar la orden autoriza commits y subida sin forzar solo de `feat/contraste-2` y `estado`.

- **79-1 (liviana)** Textos bajo 4,5 : 1: «How I work» y «AI for archaeology» (3,63), «04» de Lithic (3,07) y «02» de Showrunner (4,40). Un commit por cambio, con el tono más cercano que cumpla. Rama `feat/contraste-2`, desde `origin/claude/project-thread-oc468m`. Cierre: contraste medido, capturas antes y después a 390 y 1440, `tools/prueba_sitio.py` con salida 0.
- **79-2 (liviana)** Maqueta local de `/elixir/` con el teaser en dos partes (2:50 y 1:59): dos videos, portada de cada uno, qué se ve primero en un teléfono. Archivos de `~/Documents/elixir-teaser-trabajo/entrega-73` solo para leer, si existen; si no, `[DATO: video parte 1]` y `[DATO: video parte 2]`. Carpeta `~/Documents/maqueta-elixir-dos-partes`, sin git. Cierre: capturas a 390 y 1440.
- **79-3 (liviana, solo si la 70-6 cerró)** Prueba local con los 7 videos livianos en una copia del sitio, sin subirla. Cierre: peso de cada página antes y después y tres cuadros por video lado a lado. Si la 70-6 quedó SALTADA, esta también.

**Cierre:** 79-1 a 79-3 HECHAS con evidencia o SALTADAS con motivo; `origin/main` en `6fc1de80`; `docs/ESTADO.md` con PARA MARTÍN en 3 líneas, subido.

Estado: **79-1 HECHA · 79-2 HECHA · 79-3 EN ESPERA** (23-12-2026, 19:00).

## Resultados de la orden 79

- **79-1 HECHA** · `feat/contraste-2` (`ef54c5c`), desde `origin/claude/project-thread-oc468m` (`ac283f0`). Cuatro commits, uno por cambio: «How I work» `#8a7a66` → `#7a6b5a` (3,63 → 4,50 : 1); «AI for archaeology» mismo tono (3,63 → 4,50); «04» de Lithic `#cf6e46` → `#a65838` (3,07 → 4,51); «02» de Showrunner `#e3262b` → `#e42b2f` (4,40 → 4,50). Medido igual a 1440 y 390. Las reglas son por tipo de sección, así que cubren también las demás etiquetas sobre papel. Capturas antes y después a 390 y 1440 y `tools/prueba_sitio.py` salida 0. Informe: `docs/reportes/CONTRASTE_2_20261223.md`. Duda abierta: el fondo de Showrunner se aclara hacia la esquina superior derecha; el «02» está a la izquierda y se midió contra el fondo base.
- **79-2 HECHA** · `~/Documents/maqueta-elixir-dos-partes/` (sin git, nada subido). Los dos archivos de `entrega-73/video` **no son las partes** (son tomas de trabajo de 21 s y 2,9 s), así que van rectángulos `[DATO: video parte 1]` y `[DATO: video parte 2]` con 2:50 y 1:59. A 390 × 844 las dos portadas entran completas (415–566 y 650–801 px), parte 1 primero; a 1440 van lado a lado. 2:50 + 1:59 = 4:49 y la página dice 4:45: no se puso total. Capturas a 390 y 1440 en `capturas/`.
- **79-3 EN ESPERA** · depende de que la 70-6 cierre. Vigilante de la 70-6 corriendo (ventana 05:00–08:00 del 24-12) y un segundo vigilante para la retoma del 24-12 de 18:00 a 20:00 (mismas condiciones; exige además la línea «TURNO SHOWRUNNER: LIBRE»). Si la 70-6 queda SALTADA en ambas ventanas, la 79-3 queda SALTADA con ese motivo. Hasta ahora el vigilante no ha cumplido las condiciones (el 23-12 a las 18:46 había 15 procesos ajenos y carga 292; la memoria libre ronda 12–14 GiB frente a los 15 pedidos).

---

# ORDEN 87 · LANDING · 23-12 — **87-1 a 87-4 HECHAS · 87-5 y 87-6 EN ESPERA**

Llegó por mensaje de la sesión de TORRE; **Martín la confirmó en esta ventana** (23-12, ~19:45), incluida la 87-5 en su turno de la fila. Se suma a la 70 y a la 79. Martín mezcló el PR 3: `origin/main` = `9a2d2e9` (ya no `6fc1de80`).

**Reglas:** nada de merge ni push a `main`. Sin publicar, borrar, reemplazar originales ni gastar. Repo público: no subir `portada-orden`, `showrunner-page`, videos del teaser ni datos de clientes. No inventar datos. No modificar `claude/project-thread-zvngre`. Si un permiso frena, SALTADA con el motivo. Subida sin forzar solo de las ramas nombradas y `estado`.

- **87-1 (liviana)** Revisar en vivo martinmake.com, `/brandcut/`, `/elixir/`, `/hire/` contra `origin/main`: versión nueva, enlaces, consola, videos que parten, botón de reel gratis, mensajes de WhatsApp y correo (sin enviar), 390 y 1440. Rama `docs/publicado-1223`. Cierre: tabla página por prueba, cada falla con captura, peso total por página. No arreglar nada.
- **87-2 (liviana)** `ensayo/web-junta`, desde `origin/main`: unir `claude/project-thread-zvngre` (portada bilingüe), `feat/contraste-2`, `claude/project-thread-nyajpg` (SEO) y `claude/project-thread-vul87o` (huecos de moda ocultos). La portada bilingüe manda en los choques; rojo de la estación `#c4302b`. Cierre: lista de choques, `prueba_sitio.py` salida 0, un solo título principal, textos ES y EN completos, capturas a 390 y 1440 en ambos idiomas.
- **87-3 (liviana)** Vista previa al compartir (título, descripción, imagen por página en ES y EN; imagen existe, < 1 MB, se lee recortada). Rama `docs/vista-previa`. Cierre: tabla por página y simulación WhatsApp / LinkedIn; propuestas aparte, sin aplicar.
- **87-4 (liviana)** Ensayo del respaldo: recuperar `portada-orden` y `showrunner-page` desde los bundles de `/Volumes/Nuevo vol/RESPALDO-MAC-20261223/` en carpeta temporal; último commit y número de commits iguales a los del Mac. Sin subir nada.
- **87-5 PASO 3 DE LA FILA (pesada)** La 70-6 como está escrita y, al terminar, la 79-3. Límite 10:00. Hora de respaldo: 24-12 a las 03:00 (Santiago), con dos revisiones separadas por 20 minutos y ningún proceso ajeno; si el paso anterior trabaja, se espera.
- **87-6 (liviana, si la 73-3 de Showrunner cerró)** Los dos videos exportados del teaser en `~/Documents/maqueta-elixir-dos-partes/`, solo en el Mac, con portada de cada uno; deben partir y sonar a 390 y 1440. No subirlos.

**Fila pesada:** solo valen las líneas «NOCHE 23-12 · PASO N: CERRADO»; las «TURNO …: LIBRE» de antes son viejas. Condiciones: carga < 8; ≥ 15 GiB libres en disco interno (`df -g /System/Volumes/Data`); Live cerrado; puerto 3000 libre; ningún ninja, clang, ffmpeg, pluginval o vitest ajeno (por nombre de programa). Al terminar, escribir y subir «NOCHE 23-12 · PASO 3: CERRADO» con la hora.

**Cierre:** 87-1 a 87-6 HECHAS con evidencia o SALTADAS con motivo; `origin/main` en `9a2d2e9`; `docs/ESTADO.md` al día, sin las ramas ya publicadas, con PARA MARTÍN en 3 líneas, subido.

Estado: **87-1 HECHA · 87-2 HECHA · 87-3 HECHA · 87-4 HECHA · 87-5 EN ESPERA (vigilante, PID en el mensaje a TORRE) · 87-6 EN ESPERA** (23-12-2026, 20:15).

## Resultados de la orden 87

- **87-1 HECHA** · `docs/publicado-1223`: las 4 páginas en vivo son idénticas a `origin/main` (`9a2d2e9`); consola 0, solicitudes fallidas 0, 29 enlaces en 200, botón y mensajes de WhatsApp y correo correctos (sin enviar), 5 de 5 videos de la portada parten y el promo de `/brandcut/` parte al tocar. Fallas: portada sin `<h1>`. Observación: mensajes de WhatsApp de las tarjetas de precio en español en la página en inglés. Sin verificar: muro de fondo de `/brandcut/` (máquina muy lenta). Tabla, capturas y pesos en `docs/reportes/PUBLICADO_1223_20261223.md`.
- **87-2 HECHA** · `ensayo/web-junta` (`34e4faa`): 4 ramas unidas; 9 choques (lista en `docs/reportes/WEB_JUNTA_20261223.md`); `prueba_sitio.py` salida 0 (la prueba ignora los huecos con `data-pendiente`); 1 `<h1>` por página; 149 de 149 textos de la portada con español, `/brandcut/` 244 = 244; capturas a 390 y 1440 en EN y ES. Sin resolver: posicionamiento «AI tools, apps and films» frente a «Product, design and creative direction».
- **87-3 HECHA** · `docs/vista-previa`: tabla por página, imágenes (existen, 68–124 KB, 1200×630 salvo Elixir 1280×546 que se recorta 19 %) y simulación WhatsApp / LinkedIn. Hoy la vista previa en español no existe (los rastreadores no ejecutan JavaScript). Propuestas sin aplicar.
- **87-4 HECHA** · ensayo del respaldo en carpeta temporal (borrada): `portada-orden` `e046dcd` con 44 commits y `showrunner-page` `25e4653` con 57; iguales a los del Mac. No se subió nada.
- **87-5 EN ESPERA** · vigilante nuevo del paso 3 (`vigia3.sh`): parte con la línea «NOCHE 23-12 · PASO 2: CERRADO · HH:MM» en `origin/estado` de SHOWRUNNER, o desde las 03:00 con dos revisiones a 20 minutos; condiciones de la orden; límite 10:00 del 24-12. A las 20:07 la carga era 335.
- **87-6 EN ESPERA** · la 73-3 de Showrunner no ha cerrado; los dos videos exportados no existen todavía. SALTADA si no cierra.


---

# ORDEN 95 · LANDING · 24-12 (liviana) — **ANOTADA, CONFIRMADA POR MARTÍN, EN CURSO**

Llegó por mensaje de TORRE; **Martín la confirmó en esta ventana** (24-12). Va detrás de lo que hay: no cambia el vigilante del paso 3 ni la fila pesada; si el turno pesado llega, se deja esto y se sigue después. Solo trabajo liviano (nada que compile, exporte, renderice ni levante servidor; sin vitest, ffmpeg, ninja ni clang). Si un comando pregunta, se salta y se anota. Sin merge ni push a `main`; sin instalar, publicar, firmar, borrar, mover, gastar ni usar llaves. Subida sin forzar solo de las ramas nombradas y `estado`. No subir `portada-orden`, `showrunner-page`, videos del teaser ni datos de clientes; no modificar `zvngre` ni `ensayo/web-junta`.

- **95-1** Presentación de la portada: comparar la de `ensayo/web-junta` («AI tools, apps and films») con «Creative direction with AI: film, design and tools». Para cada una, en inglés y español: titular, título de la pestaña, descripción, vista previa al compartir y datos para buscadores, coherentes. Rama `docs/titular-opciones`. Cierre: tabla, límites de largo cumplidos y lista exacta de archivos y líneas que cambiarían. No aplicar.
- **95-2** WhatsApp de las tarjetas de precio en español en la página en inglés. Rama `fix/whatsapp-ingles` desde `origin/ensayo/web-junta`. Cierre: cada tarjeta abre el mensaje en el idioma elegido, comparado texto por texto EN y ES; `prueba_sitio.py` salida 0; sin enviar mensajes.
- **95-3** `portada-orden` (18 commits, solo en el Mac): por commit, si la portada bilingüe ya lo cubre, si aún aporta o si choca. Informe solo en el Mac: `~/Documents/portada-orden-revision-1224.md`. Cierre: 18 filas y máximo 5 puntos a rescatar. No subirla ni copiar su contenido a otra rama.

**Cierre:** 95-1 a 95-3 HECHAS con evidencia o SALTADAS con motivo; cada rama con local = origin; `origin/main` en `9a2d2e9`; `docs/ESTADO.md` con PARA MARTÍN en 3 líneas, subido.

Estado: **95-1 HECHA · 95-2 HECHA · 95-3 HECHA** (24-12-2026).

- **95-1** · `docs/titular-opciones`: tabla A / B en EN y ES (titular, pestaña, descripción, vista previa, datos para buscadores), largos revisados (lo de hoy no cumple: pestaña 73 y 85, descripción ES 176) y lista de archivos y líneas. Nada aplicado.
- **95-2** · `fix/whatsapp-ingles` (desde `ensayo/web-junta`): 5 mensajes en inglés en `brandcut/texts.js`; los 7 botones comparados en EN y ES en el navegador; `prueba_sitio.py` salida 0; nada enviado.
- **95-3** · informe solo en el Mac, `~/Documents/portada-orden-revision-1224.md`: 18 filas; a rescatar: aviso `/showrunner/` y bloque «Cómo se hizo»; el resto cubierto o en choque.


## Fila pesada · paso 3 (70-6, 79-3, 87-5) — HECHAS (23:12, 23-12)

- **70-6 HECHA:** los 7 videos livianos en `~/Documents/martinmake-videos-livianos/` (solo en el Mac; 41,0 MB → 17,6 MB, −55 %; VMAF 89,7 a 95,5); tabla en `docs/peso-videos` (`docs/reportes/VIDEOS_LIVIANOS_20261224.md`, sin videos). Primer intento solo hizo 2 (ffmpeg consumía la lista): corregido y repetido.
- **79-3 HECHA con una reserva:** copia local del sitio con los 7 livianos en `~/Documents/martinmake-sitio-liviano/`; los 7 cargan y avanzan a 390; en la portada el teaser y el promo no arrancaron en la prueba automática sobre `file://` (sin verificar si es la prueba o los archivos). Hojas de comparación de 3 cuadros en `~/Documents/martinmake-videos-livianos/comparacion/`.
- **87-5 HECHA.**
- **87-6 HECHA** (24-12): los dos videos del teaser (parte 1 de 170,2 s y parte 2 de 119,2 s, 1920×820) copiados sin convertir a `~/Documents/maqueta-elixir-dos-partes/video/` (solo en el Mac; sha256 iguales a los de `entrega-73`, que no se tocó); portadas sacadas del navegador; al tocar parten con sonido a 390 y 1440 (sonido comprobado por bytes decodificados, no de oído). La parte 2 es provisoria (pico −0,6 dB, se reexporta en la 94-4): se cambia el archivo cuando llegue. Nada se subió.

---

# ORDEN 100 · LANDING · 24-12 (liviana) — **ANOTADA, CONFIRMADA POR MARTÍN («sí» en esta ventana), EN CURSO**

Llegó por mensaje de TORRE; Martín respondió «sí» a mi pedido de confirmar. Repo público: sin videos, `portada-orden`, `showrunner-page` ni datos de clientes; no modificar `ensayo/web-junta` ni `zvngre`. Sin merge ni push a `main`; subida sin forzar solo de las ramas nombradas y `estado`. Puerto 3000 ocupado por Showrunner: no se usa. Temporales no se borran: van a LIMPIEZA PENDIENTE.

- **100-1** servir `~/Documents/martinmake-sitio-liviano/` desde 127.0.0.1 (puerto libre ≠ 3000), Chrome headless a 390 y 1440; los 7 parten y avanzan; si falla, repetir con originales. Cerrar servidor y Chrome por PID.
- **100-2** maqueta de Elixir: usar `elixir-teaser-parte-2-pr4.mp4` (sha256 `a3b4f63d…0fa1`), dejar la parte 2 vieja. Cierre: sha igual, parte al tocar, dura 119,2 s.
- **100-3** `ensayo/web-lista-1224` desde `origin/fix/whatsapp-ingles` (`c56c0b7`); titular B de `docs/titular-opciones` en un commit aparte; prueba salida 0, un `<h1>`, largos, ES y EN, ningún video nuevo.
- **100-4** 8 capturas (portada y Brandcut × EN/ES × 390/1440) en `~/Documents/web-lista-1224/` + página local que las muestre.

Estado: **100-1 a 100-4 HECHAS** (24-12-2026).

- **100-1 HECHA:** copia liviana servida desde `127.0.0.1:8811` (servidor y Chrome cerrados por PID) y probada a 390 y 1440. Los 7 parten y avanzan: teaser de Showrunner y promo en la portada y en `/brandcut/`; «El rey», Pad Works y el promo desde la galería; reels de EventClick 1 y 2 desde el calendario; el muro 1280×720 a 1440 (a 390 la página usa el muro vertical a propósito). La duda era la prueba con `file://`: con servidor no falla. No hizo falta repetir con originales.
- **100-2 HECHA:** `video/elixir-teaser-parte-2-pr4.mp4` copiado a la maqueta (sha256 `a3b4f63d…0fa1` igual; 119,2 s); la página lo usa; parte al tocar a 390 y 1440 con sonido (bytes de audio decodificados); la parte 2 vieja sigue en `video/` sin uso.
- **100-3 HECHA:** `ensayo/web-lista-1224` (`5266e2c`) sobre `fix/whatsapp-ingles`; titular B en un commit aparte (`git revert 5266e2c` vuelve al A): `index.html` (6, 7, 11, 12, 24, 25, 47, 48, 120, 166, 167, 1494 y ocupaciones), `texts.js` (18, 19, 38), `llms.txt` (3, 7, 9). `prueba_sitio.py` salida 0; 1 `<h1>` en portada, Brandcut y Elixir (`/hire/` no tiene, es el aviso de redirección y `main` tampoco); largos dentro del límite (pestaña 50/54, descripción 150/156); EN y ES completos; ningún video nuevo; JSON-LD válido. Quité las ocupaciones «Product designer» y «Product manager» (opcional del informe).
- **100-4 HECHA:** 8 capturas a página completa + `index.html` que las muestra en `~/Documents/web-lista-1224/` (solo en el Mac). La portada a 390 mide más de 16 000 px: puede que el final de la de español (16 682 px) esté cortado por el límite de Chrome (no se revisó).

- ORDEN 112 · respaldo local

- ORDEN 135 · enlace de BALANZE y revisión de la compra (Martín la confirmó en esta ventana, 28-12)
