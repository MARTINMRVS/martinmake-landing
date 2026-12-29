# ESTADO · martinmake-landing · 23-12-2026

## 164 LANDING: CERRADA · 29-12 09:35 (164-1 a 164-4 cerradas; 164-5 SALTADA en el Mac tras reintentar hasta las 09:30)

**PARA MARTÍN**
1. **Qué cambia en la web:** enlace «See BALANZE Master» bajo el video de BALANZE; cuatro textos chicos más legibles (contraste 4,5 : 1); los mensajes de WhatsApp de Brandcut en inglés salen en inglés; la portada gana un título principal (el «Elixir Creator.» que ya se ve, mismo texto y aspecto). Nada más.
2. **Dónde verla:** rama `ensayo/web-164` (5 commits sobre `main` 11e5baa, uno por arreglo; se mezcla sin choques). Copia local en `../martinmake-landing.wt/web-164`. Capturas antes/después: no hechas en el Mac (Pad Works en PESADO hasta las 09:30); según el coordinador hay unas en la Biblioteca del proyecto, `landing-164-capturas`, sin verificar aquí (ver 164-5).
3. **Qué se podría cerrar:** ramas `feat/balanze-enlace`, `feat/contraste-2`, `fix/whatsapp-ingles` (quedan dentro de web-164), `fix/auditoria-sitio`, `fix/accesibilidad`, `seo/contacto-directo` (ya publicadas). PR 1 y PR 2 esperan tu decisión. Mezclar publica: lo decides tú.

### 164-1 · Qué sigue suelto (comparado por contenido con `main` 11e5baa)

| Rama | Veredicto | Prueba |
|---|---|---|
| `feat/balanze-enlace` (3f0bab7) | sirve todavía → entra | `index.html`: `pw-kit-more` aparece 0 veces en main |
| `fix/whatsapp-ingles` (c56c0b7) | sirve todavía → entra solo su arreglo; el resto de la rama (portada bilingüe, SEO nyajpg, huecos de moda) quedó viejo o espera decisión | `brandcut/texts.js` bloque EN: main tiene «Hola, quiero…» en `cal_wa_message` y en los 4 `price_*_wa` (líneas 112, 232–241) |
| `feat/contraste-2` (ef54c5c) | sirve todavía → entra | `index.html` main: `#8a7a66` en `.mm-work .eyebrow` y `.pj--paper .eyebrow`; `#e3262b` en `.pj--show .eyebrow i`; `#7a6b5a`, `#a65838`, `#e42b2f` aparecen 0 veces |
| `fix/auditoria-sitio` (b1be9e2) | ya publicado | es ancestro de main; `brandcut/index.html` usa las 4 imágenes `-w600.jpg` y existen |
| `fix/accesibilidad` (cec8bd5) | ya publicado | ancestro de main; `<html lang="en">`, `lang="es"` en Services/About y `scroll-behavior: auto` están; los 3 videos nuevos del kit sin `aria-label` fijo lo reciben por `data-kt-aria` |
| `seo/contacto-directo` (292378b) | ya publicado | ancestro de main; «Hire me» aparece 0 veces; título, `og:image` y canónica al día |
| PR 1 · `claude/project-thread-nyajpg` (8a1476e, abierto) | depende de Martín | reescribe 291 líneas de `index.html` sobre la web del 19-12 (perfil para empleadores); choca con el posicionamiento y con la portada de hoy |
| PR 2 · `claude/project-thread-vul87o` (63d48f5, abierto) | depende de Martín | huecos ocultos para reels de moda (`data-pendiente` 0 veces en main); espera los videos |

### 164-2 · La versión junta (`ensayo/web-164`)

Commits: d8b6617 enlace BALANZE · ca582a6 contraste · ef7822e WhatsApp en inglés · cfeee5d h1 de la portada · 140139b sitemap y og:url. `git diff --stat origin/main`: `brandcut/texts.js` 10, `index.html` 19, `elixir/index.html` 1, `sitemap.xml` 6. `<h1>`: 1 en portada, 1 en brandcut, 1 en elixir. No entran: portada bilingüe, textos nuevos, About, titular B, videos.
Nota: el titular que ya se ve en la portada es «Elixir Creator.» (primer bloque); ese pasó de h2 a h1. Si prefieres otro título principal, se saca el commit cfeee5d.

### 164-3 · Lo que se comparte y se busca

| Página | Título | Descripción | Imagen | Canónica | Sitemap |
|---|---|---|---|---|---|
| `/` | Martin Make — AI tools, apps and films by Martín Campos \| Santiago, Chile | ok | `media/og-martinmake.jpg` 1200×630, 98 KB | `https://martinmake.com/` (og:url sin barra final: corregido) | sí; fecha 19-12 → 26-12 |
| `/brandcut/` | Brandcut by Martin Make — your brand, turned into a reel | ok | `brandcut/media/og-brandcut.png` 1200×630, 127 KB | ok | sí; 19-12 → 23-12 |
| `/elixir/` | Elixir Creator — a sci-fi saga made with AI · Martin Make | ok | `media/elixir-poster.jpg` 1280×546, 70 KB | ok (faltaba og:url: agregado) | sí; 19-12 → 24-12 |
| `/hire/` | Contact · Martin Make | — | — | redirige a `/#contact`, `noindex`, canónica a `/` | no (correcto) |

`robots.txt` permite todo y apunta al sitemap; `llms.txt` coincide con lo publicado. Propuestas (cambian texto, no aplicadas): sumar EventClick a `llms.txt`; la imagen de `/elixir/` no es 1200×630 (se recorta al compartir); `/elixir/` no tiene etiquetas `twitter:`.

### 164-4 · Prueba

`tools/prueba_sitio.py` en la rama: OK, 4 páginas, código 0 (igual que main). Servidor local: 200 en las 4 páginas, sitemap, robots, llms, las 3 imágenes y `texts.js`. Enlaces externos con curl (solo lectura): 22 de 23 responden 200, incluidos `padworks.io/products/master-v2` y el pago del kit en Lemon. `https://app.martinmake.com` no existe (NXDOMAIN): está solo dentro de un comentario de `brandcut/index.html`, no se ve; ya estaba en main (vieja, sin efecto).

### 164-5 · Verlo: SALTADA

05:32: carga 59 y PESADO EN CURSO de Pad Works (159-2). No se abrió Chrome.
Reintento cada 20 minutos de 05:35 a 09:30 (12 lecturas): la carga bajó de 4 desde las 06:35 (2,0 a las 09:15), pero Pad Works mantuvo PESADO EN CURSO desde las 05:02 sin publicar LIBRE. Sin hueco: queda SALTADA en el Mac, como pide la orden.
Dato del coordinador, vía TORRE, sin verificar desde esta sesión (no tengo acceso): habría capturas hechas en la nube, en la Biblioteca del proyecto, carpeta `landing-164-capturas`: antes y después a 390 y 1440 de portada y kit, `main` contra `ensayo/web-164`, solo los primeros 900 px de alto, no la página entera. No están en el repo (es público) y no se suben.

### Anotaciones

- La orden pedía comandos sin «cd … &&»: en esta sesión el directorio no persiste fuera del repo principal, así que usé «cd carpeta && comando» en las copias de trabajo.
- Un `cherry-pick` corrió por error en la copia principal (rama `main` local, 6fc1de8); se abortó al instante y quedó limpia, sin cambios.

Base: `origin/main` = `9a2d2e9` (Martín mezcló el PR 3, `claude/project-thread-oc468m`, el 23-12). Lo que hay en `main` es lo publicado en martinmake.com (`CNAME`); comprobado en vivo: las 4 páginas son idénticas a `main` byte a byte (`docs/publicado-1223`). Hoy no publiqué nada.

## PARA MARTÍN

1. **La web lista para ver:** `ensayo/web-lista-1224` (WhatsApp en inglés + titular B «Creative direction with AI: film, design and tools», EN y ES, un commit aparte para volver al A) y sus 8 capturas en `~/Documents/web-lista-1224/index.html`; nada publicado, `main` en `9a2d2e9`.
2. **Videos:** los 7 livianos (−55 %) arrancan bien servidos desde un servidor local a 390 y 1440 (la duda era la prueba con `file://`); la maqueta de Elixir en dos partes usa ya la parte 2 nueva (119,2 s). Los videos solo están en el Mac.
3. **Falta tu sí** para: cambiar los 7 videos, elegir A o B, y `ensayo/web-junta`; de lo publicado sigue sin `<h1>` en la portada.

## Publicado (`main`, `9a2d2e9`)

- Portada en inglés (Elixir Creator, Brandcut con «Request your free reel», How I work, Pad Works, Showrunner Editor, Wattai, Lithic, EventClick, Live photo station, Services, About), `/brandcut/` con ES / EN, `/elixir/`, `/hire/` (redirige a `/#contact`).
- Ya dentro de `main` (no listadas abajo): auditoría (`alt`, imágenes livianas), accesibilidad (idioma, nombres de videos, movimiento reducido), prueba `tools/prueba_sitio.py`, gris `#8e7b65`, botón «reel gratis», video «Hero - brandcut · 35 s», contacto directo y SEO base.
- El rojo de la estación de fotos queda `#c4302b` (decisión de Martín del 23-12).

## Ramas que esperan

| Rama | origin | Qué es |
|---|---|---|
| `ensayo/web-junta` | `34e4faa` | ensayo (no publicar sin ver): `zvngre` + `contraste-2` + `nyajpg` + `vul87o`; informe `docs/reportes/WEB_JUNTA_20261223.md` |
| `docs/vista-previa` | ver `git log` | título, descripción e imagen al compartir, ES y EN, con simulación WhatsApp / LinkedIn y propuestas sin aplicar |
| `ensayo/web-lista-1224` | `5266e2c` | **para ver**: `fix/whatsapp-ingles` + titular B en un commit aparte (se revierte para volver al A); capturas en `~/Documents/web-lista-1224/index.html` (solo en el Mac) |
| `docs/titular-opciones` | ver `git log` | dos titulares (A hoy, B «Creative direction with AI») en EN y ES, con largos y líneas; nada aplicado |
| `fix/whatsapp-ingles` | ver `git log` | WhatsApp de las tarjetas de precio y del calendario en inglés (desde `ensayo/web-junta`) |
| `docs/publicado-1223` | ver `git log` | revisión en vivo de lo publicado |
| `feat/contraste-2` | `ef54c5c` | 4 colores a 4,5 : 1 sobre `main` (un commit cada uno) |
| `feat/maqueta-portada` | `0b69102` | maqueta `maqueta-portada/bilingue/` (ES / EN), no enlazada |
| `claude/project-thread-zvngre` | — | portada bilingüe (no la toqué) |
| `claude/project-thread-nyajpg` | `8a1476e` | SEO como perfil de empleador (choca en posicionamiento, ver web-junta) |
| `claude/project-thread-vul87o` | `63d48f5` | dos huecos de moda ocultos en Brandcut, con `[DATO]` |
| `video/showrunner-test3` | `9750cb7` | teaser 24 s con música (reemplaza al de 10 s) |
| `docs/peso-videos` | `25a807a` | muestra, propuesta y tabla de los 7 videos livianos (−55 %); los videos no están en el repo |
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

NOCHE 23-12 · PASO 3: CERRADO · 23:12

## LIMPIEZA PENDIENTE (no se borró nada; solo anotado)

- `/private/tmp/claude-501/s/019581768762/scratchpad/`: perfiles `prof_*` de Chrome, `cand/`, `j/`, `live/`, registros del vigilante y servidor, `cdp.mjs` y scripts (temporales de la sesión).
- `~/Documents/martinmake-sitio-liviano/` (copia del sitio con los 7 videos livianos) y `~/Documents/martinmake-videos-livianos/` (videos y hojas de comparación): se conservan hasta que Martín decida.
- Worktrees en `~/Documents/martinmake-landing.wt/` (`pubv`, `vp`, `wa`, `tit`, `lista`, `junta`, `c2`, `estado`, …) y la carpeta `~/Documents/martinmake-landing.wt/pv70` no existe (no se creó).

- ORDEN 112: CERRADA

## ORDEN 135: CERRADA · 28-12 ~01:30

- **135-1 HECHA:** rama `feat/balanze-enlace` (`3f0bab7`, desde `origin/main` `11e5baa`, subida sin forzar). Enlace secundario bajo el video de BALANZE 2.1 a `https://padworks.io/products/master-v2` (abre, 200). Texto «See BALANZE Master» / «Ver BALANZE Master» desde `PW_KIT.texts`; sin precio; el botón del kit sigue siendo el primario. 4 líneas en `index.html`. `tools/prueba_sitio.py` sale 0.
- **135-2 HECHA** (Chrome sin ventana, de a uno, con carga ~3 y sin procesos pesados; TORRE confirmó que la medición de Pad Works terminó a las 00:58). 8 capturas distintas del bloque del kit, antes y después, EN y ES, a 390 y 1440, en `~/Documents/balanze-enlace-1228/` (solo en el Mac). El enlace se lee, queda bajo el pie del video de BALANZE, no empuja nada (sin scroll horizontal) y a 390 queda bajo el texto sin tapar el botón del kit. Con teclado: el enlace es `<a>` con tabindex 0, recibe foco y muestra aro visible. Aclaración: Chrome sin ventana no baja de 500 px, así que el 390 se midió con la página dentro de un iframe de 390 px. `prueba_sitio.py` sigue verde (0).
- **135-3 HECHA** (solo leyendo con curl; sin comprar ni escribir en formularios):

| página | resultado |
|---|---|
| martinmake.com, padworks.io | 200; el kit de martinmake.com usa el mismo checkout Lemon (`df45a9fc…`) que la ficha del kit |
| /products/mastering-kit | 200; «All six for $29, or $7 each»; VST3 / AU · macOS 10.15 o posterior |
| seis fichas (gain, balm, glue, heat, width, loud) | 200 cada una; $7 y «All six — $29»; macOS 10.15; cada checkout Lemon abre el producto correcto (nombre y total $7.00) |
| Lemon del kit | «MASTERING KIT», total $29.00 = precio de las páginas |
| /products/master-v2 | 200; enlaza al checkout `f9030de5…` = «BALANZE 2.1 — Master V2 + Canal», Lemon $119.00 |

**Para anotar en padworks.io (no se arregla aquí):**
1. Master V2: la ficha dice «$59 hasta el 31-dic, luego $119» (`assets/data/launch.json`, código BALANZE59), pero el checkout directo de Lemon sin código muestra $119. Está bien solo si el botón aplica el código; no lo verifiqué con navegador.
2. Master V2 dice «tested on macOS 14.7 (Intel)» y no da mínimo; el kit y los seis dicen «macOS 10.15 or later». Conviene decir el mínimo en Master V2.
3. Las fichas no muestran número de versión de los seis plugins; Master V2 dice 2.1.0 (la 2.1 en el título). No pude contrastar versión entre páginas.
4. No verifiqué con navegador que el botón de la ficha de Master V2 lleve el código y el precio final (eso es de padworks.io y no se tocó aquí).

**PARA MARTÍN:**
1. El enlace «See BALANZE Master» está listo en `feat/balanze-enlace` (4 líneas, sin PR ni mezcla); mezclarlo publica martinmake.com y lo decides tú.
2. La compra se ve bien: los 8 enlaces abren el producto correcto y el kit cuesta $29 en la página y en Lemon.
3. La prueba visual a 390 y 1440 (inglés y español, teclado) salió bien; capturas en `~/Documents/balanze-enlace-1228/`. Nada se compró ni se borró.
