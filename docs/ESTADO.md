# ESTADO · martinmake-landing · 23-12-2026

Base: `origin/main` = `9a2d2e9` (Martín mezcló el PR 3, `claude/project-thread-oc468m`, el 23-12). Lo que hay en `main` es lo publicado en martinmake.com (`CNAME`); comprobado en vivo: las 4 páginas son idénticas a `main` byte a byte (`docs/publicado-1223`). Hoy no publiqué nada.

## PARA MARTÍN

1. **Lo publicado funciona:** consola limpia, 0 solicitudes fallidas, enlaces en 200, botón «Request your free reel» y mensajes de WhatsApp y correo bien (sin enviar), promo parte al tocar; fallas: la portada no tiene `<h1>` y los mensajes de WhatsApp de las tarjetas de precio van en español en la página en inglés; sin verificar: el muro de fondo de `/brandcut/` (la máquina de prueba iba muy lenta). Detalle en `docs/publicado-1223`.
2. **Tres ensayos para tu sí o no, nada aplicado:** `ensayo/web-junta` (portada bilingüe + contraste + SEO + huecos de moda en un solo árbol, con 9 choques resueltos y uno tuyo: «AI tools, apps and films» frente a «Product, design and creative direction»), `docs/vista-previa` (cómo se ve al compartir: hoy nunca sale en español y la imagen de la portada no lleva tu nombre) y `feat/contraste-2` (4 textos a 4,5 : 1). Respaldo de `portada-orden` y `showrunner-page` probado: iguales al Mac (44 y 57 commits).
3. **Orden 95 hecha:** `docs/titular-opciones` (elegir A o B; lo de hoy no cumple los largos), `fix/whatsapp-ingles` (listo para tu sí) e informe de `portada-orden` solo en el Mac (rescatar: aviso `/showrunner/` y «Cómo se hizo»).
4. **Pendiente la fila pesada** (paso 3: los 7 videos livianos y la prueba con ellos, tarea 79-3) y el paso 6 (dos videos del teaser, esperan que Showrunner cierre la 73-3); vigilante activo hasta las 10:00 del 24-12; si no se cumple, quedan SALTADAS. `main` sigue en `9a2d2e9`.

## Publicado (`main`, `9a2d2e9`)

- Portada en inglés (Elixir Creator, Brandcut con «Request your free reel», How I work, Pad Works, Showrunner Editor, Wattai, Lithic, EventClick, Live photo station, Services, About), `/brandcut/` con ES / EN, `/elixir/`, `/hire/` (redirige a `/#contact`).
- Ya dentro de `main` (no listadas abajo): auditoría (`alt`, imágenes livianas), accesibilidad (idioma, nombres de videos, movimiento reducido), prueba `tools/prueba_sitio.py`, gris `#8e7b65`, botón «reel gratis», video «Hero - brandcut · 35 s», contacto directo y SEO base.
- El rojo de la estación de fotos queda `#c4302b` (decisión de Martín del 23-12).

## Ramas que esperan

| Rama | origin | Qué es |
|---|---|---|
| `ensayo/web-junta` | `34e4faa` | ensayo (no publicar sin ver): `zvngre` + `contraste-2` + `nyajpg` + `vul87o`; informe `docs/reportes/WEB_JUNTA_20261223.md` |
| `docs/vista-previa` | ver `git log` | título, descripción e imagen al compartir, ES y EN, con simulación WhatsApp / LinkedIn y propuestas sin aplicar |
| `docs/titular-opciones` | ver `git log` | dos titulares (A hoy, B «Creative direction with AI») en EN y ES, con largos y líneas; nada aplicado |
| `fix/whatsapp-ingles` | ver `git log` | WhatsApp de las tarjetas de precio y del calendario en inglés (desde `ensayo/web-junta`) |
| `docs/publicado-1223` | ver `git log` | revisión en vivo de lo publicado |
| `feat/contraste-2` | `ef54c5c` | 4 colores a 4,5 : 1 sobre `main` (un commit cada uno) |
| `feat/maqueta-portada` | `0b69102` | maqueta `maqueta-portada/bilingue/` (ES / EN), no enlazada |
| `claude/project-thread-zvngre` | — | portada bilingüe (no la toqué) |
| `claude/project-thread-nyajpg` | `8a1476e` | SEO como perfil de empleador (choca en posicionamiento, ver web-junta) |
| `claude/project-thread-vul87o` | `63d48f5` | dos huecos de moda ocultos en Brandcut, con `[DATO]` |
| `video/showrunner-test3` | `9750cb7` | teaser 24 s con música (reemplaza al de 10 s) |
| `docs/peso-videos` | `bbb6f3b` | una muestra comprimida (−83 %) y la propuesta; los 7 videos van en el paso 3 |
| `docs/auditoria-sitio`, `docs/propuesta-portada`, `docs/mensaje-brandcut`, `docs/ramas-locales` | — | informes ya leídos, solo lectura |
| `estado` | — | esta ficha y la cola |

## Qué espera a Martín

- Cada ensayo y cada rama de arriba es un sí o no aparte; nada de `main` se toca sin su sí.
- Decidir el posicionamiento (web-junta), traducir o no `/elixir/` y `/hire/`, y la imagen de vista previa de la portada (nueva).
- Los dos videos del teaser en dos partes, cuando Showrunner los exporte (`~/Documents/maqueta-elixir-dos-partes/`, solo en el Mac).

## Qué queda sin guardar

- **Solo en este Mac en git (sin copia en origin), pero con respaldo en bundle verificado desde el 23-12 (`/Volumes/Nuevo vol/RESPALDO-MAC-20261223/`):** `portada-orden` (18 commits sin equivalente en `main`; interruptor ES/EN, «Cómo se hizo» de Elixir, orden Elixir → Brandcut → Showrunner), `showrunner-page` (28 commits sin equivalente, 3 con equivalente) y `brandcut-publicar` (ya está dentro de `main`, sin valor propio). No se subieron: la orden solo autoriza las ramas nombradas.
- **Copias de trabajo** de estas órdenes en `~/Documents/martinmake-landing.wt/` (`estado`, `auditoria`, `portada`, `prueba`, `fix`, `peso`, `maqueta`, `acc`, `mensaje`, `ramas`, `pub1`, `boton`, `gris`, `c2`, `junta`, `pubv`, `vp`): todo lo que importa ya está en origin; se pueden borrar con `git worktree remove` cuando Martín quiera.
- **Capturas y mediciones de la auditoría:** `/tmp/auditoria_sitio/` (carpeta temporal; se pierde al reiniciar). No están en ninguna rama.
- **Fuera del repo (orden de Descargas del 20-12):** 59 duplicados ya en `~/.padworks/papelera/2026-12-20/descargas/`; siguen en `~/Downloads` 34 parches sin verificar y ~2,7 GB que esperan un disco de respaldo. Informe en `~/Documents/limpieza-descargas-20261220.md`.
