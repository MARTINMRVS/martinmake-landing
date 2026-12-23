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

# ORDEN 59 · TORRE · 23-12 · MARTINMAKE-LANDING · Arreglos y portada para que Martín elija — **EN ESPERA DEL /goal (no empezada)**

Copia de las 4 tareas completas, tal como llegaron:

**REGLAS:** las mismas de la orden 54, salvo que aquí puedes cambiar páginas dentro de estas ramas. main publica la web: nada de merge ni push a main. No inventes datos. Pegar esto autoriza subir, sin forzar, solo las ramas nombradas aquí y estado.

1. Arregla lo que salió en docs/auditoria-sitio y no cambia el diseño ni el mensaje: enlaces, textos alternativos, títulos y tamaño de imágenes. Rama fix/auditoria-sitio, desde origin/main.
2. Maqueta de la portada propuesta en docs/propuesta-portada, en una página aparte que nadie enlaza. A 1440, 768 y 390 px, con capturas. Rama feat/maqueta-portada.
3. Peso: propone versiones más livianas de los videos pesados. Comprime una sola de muestra, compárala con la original y no reemplaces ninguna. Rama docs/peso-videos.
4. Capturas antes y después de la 1 en docs/reportes/AUDITORIA_SITIO_20261223.md, dentro de fix/auditoria-sitio, y corre chore/prueba-sitio sobre esa rama.

**Aceptación:** prueba del sitio verde; ramas con local = origin; origin/main sigue en 6fc1de80; ESTADO.md con PARA MARTÍN en 3 líneas.
