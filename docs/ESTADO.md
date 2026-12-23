# ESTADO · martinmake-landing · 23-12-2026

Base: `origin/main` = `6fc1de80`. Lo que hay en `main` es lo que está publicado en martinmake.com (`CNAME`). Nada se publicó hoy.

## PARA MARTÍN

1. **Decide dos cosas de la portada:** el botón de Brandcut (portada dice «Get your free reel», `/brandcut/` dice «Request your invitation») y el idioma de Services y About (hoy en español dentro de una página en inglés).
2. **Nada está publicado de hoy:** `main` sigue en `6fc1de80`. Para publicar el «test 3» de Showrunner (24 s) di el sí sobre la rama `video/showrunner-test3` (`9750cb72`); es un archivo nuevo de video, un póster y una línea de `index.html`.
3. **Dos ramas con trabajo solo en este Mac** (`portada-orden`: 18 commits, el interruptor ES/EN y el orden de la portada; `showrunner-page`: 28): si quieres conservarlas, hay que subirlas a origin; no lo hice porque no estaban en la orden.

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
| `estado` | `58d08fe` + este archivo | ver abajo | esta ficha y la cola |
| `docs/auditoria-sitio` | `71b54d8` | `71b54d8` | informe de auditoría (solo lectura) |
| `docs/propuesta-portada` | `155e62f` | `155e62f` | propuesta de portada |
| `chore/prueba-sitio` | `56baede` | `56baede` | `tools/prueba_sitio.py`, con control negativo (en `docs/cola.md`) |

## Qué espera a Martín

- Publicar `video/showrunner-test3`, `claude/project-thread-nyajpg` y `claude/project-thread-vul87o` (cada una es un sí aparte).
- Decisiones de la auditoría y de la propuesta: free vs invitación, idioma de la portada, qué hacer con la película de 81 MB alojada fuera del repo, los videos de 4–6 Mbps.
- Nada de `main` se toca sin su sí.

## Qué queda sin guardar

- **Solo en este Mac (sin copia en origin):** `portada-orden` (18 commits sin equivalente en `main`; interruptor ES/EN, «Cómo se hizo» de Elixir, orden Elixir → Brandcut → Showrunner), `showrunner-page` (28 commits sin equivalente, 3 con equivalente) y `brandcut-publicar` (ya está dentro de `main`, sin valor propio). No se subieron: la orden solo autoriza las ramas nombradas.
- **Copias de trabajo** de esta orden en `~/Documents/martinmake-landing.wt/` (`estado`, `auditoria`, `portada`, `prueba`): todo lo que importa ya está en origin; se pueden borrar con `git worktree remove` cuando Martín quiera.
- **Capturas y mediciones de la auditoría:** `/tmp/auditoria_sitio/` (carpeta temporal; se pierde al reiniciar). No están en ninguna rama.
- **Fuera del repo (orden de Descargas del 20-12):** 59 duplicados ya en `~/.padworks/papelera/2026-12-20/descargas/`; siguen en `~/Downloads` 34 parches sin verificar y ~2,7 GB que esperan un disco de respaldo. Informe en `~/Documents/limpieza-descargas-20261220.md`.
