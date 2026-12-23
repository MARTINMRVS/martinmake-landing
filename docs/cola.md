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

Estado de cada tarea: 62-1 pendiente · 62-2 pendiente · 62-3 pendiente · 62-4 pendiente · 62-5 pendiente.

Nota: la «ORDEN 61 · PAD WORKS» que llegó antes **no se anotó**: la interrumpió Martín y es del repo de Pad Works, no de este.
