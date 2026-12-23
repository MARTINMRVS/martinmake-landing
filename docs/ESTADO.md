# ESTADO · martinmake-landing · 23-12-2026

Base: `origin/main` = `6fc1de80`. Lo que hay en `main` es lo que está publicado en martinmake.com (`CNAME`). Nada se publicó hoy.

## PARA MARTÍN

1. **Cuatro ramas listas para tu sí o no, ninguna publicada:** `feat/publicable-1` (auditoría + accesibilidad + prueba, sin cambio visible), y sobre ella `feat/boton-brandcut` («Request your free reel» / «Pide tu reel gratis») y `feat/gris-legible` (gris `#8e7b65`, 4,5 : 1 medido); aparte `feat/maqueta-portada` → `maqueta-portada/bilingue/` (inglés base, botón ES / EN; el español es traducción mía por revisar). Cada una trae capturas y un informe en `docs/reportes/`; las tres primeras se unen sin conflicto.
2. **Respaldo hecho:** `portada-orden` y `showrunner-page` están en bundles verificados en `/Volumes/Nuevo vol/RESPALDO-MAC-20261223/` (el repo es público: siguen sin subirse). **Falta el turno pesado (70-6):** los 7 videos livianos esperan «TURNO SHOWRUNNER: LIBRE» o las 05:00; si a las 08:00 no se pudo, queda SALTADA.
3. **`main` sigue en `6fc1de80`.** Siguen esperando tu sí `video/showrunner-test3`, las dos ramas `claude/project-thread-*` y la muestra de `docs/peso-videos`; lo que aún no resuelve nadie: el gris no es lo único que falla contraste (lista en `GRIS_LEGIBLE_20261223.md`).

## Qué hay publicado (`main`, `6fc1de80`, 19-12)

- Portada (`/`) en inglés: Elixir Creator, Brandcut, How I work, Pad Works, Showrunner Editor (con el teaser de 10 s), Wattai, Lithic, EventClick, Live photo station, Services y About.
- `/brandcut/` con ES/EN, `/elixir/` y `/hire/` (aviso que redirige a `/#contact`).
- El video «Hero - brandcut · 35 s» (rama `video/hero-brandcut`, ya dentro de `main`) en la portada y en `/brandcut/`.
- Contacto directo, títulos y descripciones, `sitemap.xml` y `llms.txt` (rama `seo/contacto-directo`, ya dentro de `main`).

## Ramas

| Rama | Local | origin | Estado |
|---|---|---|---|
| `main` | `6fc1de8` | `6fc1de8` | publicada |
| `video/hero-brandcut` | `6fc1de8` | `6fc1de8` | ya mezclada en `main` |
| `seo/contacto-directo` | — | `292378b` | ya mezclada en `main` |
| `video/showrunner-test3` | `9750cb7` | `9750cb7` | **espera a Martín**: 1 commit sobre `main` (test 3, 24 s, 7,7 MB, con música, reemplaza al teaser de 10 s) |
| `claude/project-thread-nyajpg` | — | `8a1476e` | **espera a Martín**: 1 commit, «martinmake.com como perfil de Martín Campos para empleadores» (5 archivos: `index.html`, `llms.txt`, `sitemap.xml`…) |
| `claude/project-thread-vul87o` | — | `63d48f5` | **espera a Martín**: 1 commit, dos huecos ocultos en Brandcut para reels de moda hombre y mujer, con `[DATO]` en textos |
| `estado` | ver `git log` | igual | esta ficha y la cola |
| `docs/auditoria-sitio` | `71b54d8` | `71b54d8` | informe de auditoría (solo lectura) |
| `docs/propuesta-portada` | `155e62f` | `155e62f` | propuesta de portada |
| `chore/prueba-sitio` | `56baede` | `56baede` | `tools/prueba_sitio.py` con control negativo |
| `fix/auditoria-sitio` | `b1be9e2` | `b1be9e2` | **espera a Martín**: `alt` en 5 fotos + 10 imágenes livianas + capturas antes y después |
| `docs/mensaje-brandcut` | `e34bf1b` | `e34bf1b` | propuesta de texto para el botón de Brandcut (no aplicada) |
| `fix/accesibilidad` | `cec8bd5` | `cec8bd5` | **espera a Martín**: idioma, nombres de videos y movimiento reducido; informe con la lista pendiente |
| `docs/ramas-locales` | `4ad18d7` | `4ad18d7` | resumen de `portada-orden` y `showrunner-page` (solo lectura) |
| `docs/peso-videos` | `bbb6f3b` | `bbb6f3b` | **espera a Martín**: una muestra de video y la propuesta de peso |
| `feat/publicable-1` | `f3c784f` | `f3c784f` | **espera a Martín**: `main` + auditoría + accesibilidad + prueba; `prueba_sitio.py` salida 0, capturas contra `main` |
| `feat/boton-brandcut` | `268d07b` | `268d07b` | **espera a Martín**: botón «Request your free reel» / «Pide tu reel gratis» (desde `feat/publicable-1`) |
| `feat/gris-legible` | `5138bf3` | `5138bf3` | **espera a Martín**: gris `#8e7b65`, contraste ≥ 4,5 : 1 medido (desde `feat/publicable-1`) |
| `feat/maqueta-portada` | `0b69102` | `0b69102` | **espera a Martín**: ahora con `maqueta-portada/bilingue/` (ES / EN) |

## Qué espera a Martín

- Publicar `video/showrunner-test3`, `claude/project-thread-nyajpg`, `claude/project-thread-vul87o` y `fix/auditoria-sitio` (cada una es un sí aparte; `fix/auditoria-sitio` agrega 10 archivos de imagen nuevos, no borra ninguno).
- Aprobar o rechazar la maqueta (`feat/maqueta-portada`) y la muestra de video (`docs/peso-videos`).
- Decisiones de la auditoría y de la propuesta: free vs invitación, idioma de la portada, qué hacer con la película de 81 MB alojada fuera del repo, los videos de 4–6 Mbps.
- Nada de `main` se toca sin su sí.

## Qué queda sin guardar

- **Solo en este Mac en git (sin copia en origin), pero con respaldo en bundle verificado desde el 23-12 (`/Volumes/Nuevo vol/RESPALDO-MAC-20261223/`):** `portada-orden` (18 commits sin equivalente en `main`; interruptor ES/EN, «Cómo se hizo» de Elixir, orden Elixir → Brandcut → Showrunner), `showrunner-page` (28 commits sin equivalente, 3 con equivalente) y `brandcut-publicar` (ya está dentro de `main`, sin valor propio). No se subieron: la orden solo autoriza las ramas nombradas.
- **Copias de trabajo** de estas órdenes en `~/Documents/martinmake-landing.wt/` (`estado`, `auditoria`, `portada`, `prueba`, `fix`, `peso`, `maqueta`, `acc`, `mensaje`, `ramas`, `pub1`, `boton`, `gris`): todo lo que importa ya está en origin; se pueden borrar con `git worktree remove` cuando Martín quiera.
- **Capturas y mediciones de la auditoría:** `/tmp/auditoria_sitio/` (carpeta temporal; se pierde al reiniciar). No están en ninguna rama.
- **Fuera del repo (orden de Descargas del 20-12):** 59 duplicados ya en `~/.padworks/papelera/2026-12-20/descargas/`; siguen en `~/Downloads` 34 parches sin verificar y ~2,7 GB que esperan un disco de respaldo. Informe en `~/Documents/limpieza-descargas-20261220.md`.
