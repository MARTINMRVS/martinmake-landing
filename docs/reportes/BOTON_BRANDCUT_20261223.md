# Botón de Brandcut · un solo texto · 23-12-2026 (orden 70-2)

Rama `feat/boton-brandcut`, desde `feat/publicable-1`. Aplica la propuesta de `docs/mensaje-brandcut` (`docs/arki/MENSAJE_BRANDCUT.md`): **«Request your free reel» / «Pide tu reel gratis»**. Sin publicar; `main` no se tocó.

## Qué cambió (5 líneas)

| Archivo:línea | Antes | Ahora |
|---|---|---|
| `index.html:1308` (botón de Brandcut en la portada) | Get your free reel | **Request your free reel** |
| `brandcut/texts.js:39` (`hero_button`, EN) | Request your invitation | **Request your free reel** |
| `brandcut/texts.js:279` (`hero_button`, ES) | Pide tu invitación | **Pide tu reel gratis** |
| `brandcut/texts.js:242` (`try_button`, EN, sección 4 sin WhatsApp) | Request your invitation | **Request your free reel** |
| `brandcut/texts.js:482` (`try_button`, ES) | Pide tu invitación | **Pide tu reel gratis** |

Las líneas son las de esta rama (en `origin/main` coinciden salvo `index.html`, 1307 → 1308 por el `lang` agregado en el paquete).

## Lo que NO se tocó (decisiones que la propuesta dejó para Martín)

- `texts.js:244, 484`: «Talk to us on WhatsApp» / «Escríbenos por WhatsApp». **Es el botón de la sección 4 que se ve hoy** (hay número de WhatsApp), así que el botón de arriba y el de abajo no dicen lo mismo, pero ninguno se contradice: uno es la promesa, el otro el canal.
- La frase «Paste your website or your logo. In minutes, you get a reel with your brand.» (portada y `/brandcut/`): no es el botón, se dejó igual.

## Cierre 1 · ningún texto viejo de invitación contradice el botón

Búsqueda sobre `index.html`, `brandcut/*`, `llms.txt`: ya no queda **«Request your invitation»**, **«Pide tu invitación»** ni **«Get your free reel»**. Lo que sigue diciendo «invitación» describe *cómo se obtiene* el reel gratis, no lo niega ni promete otra cosa:

- `texts.js:218-221` (ES `458-461`): «Brandcut works by invitation… we will write back with your invitation», «It is not an open app» → consistente con «Request».
- `texts.js:230-231`: «Gift reel · Free · One per brand» → consistente con «free».
- `texts.js:247, 251` (ES `487, 491`): asunto y cuerpo del correo («Brandcut invitation», «I would like an invitation…»): es el respaldo cuando no hay WhatsApp. Hoy el botón abre WhatsApp con «Hola, quiero mi reel de regalo de Brandcut» (`texts.js:232`), que sí coincide. Si Martín quiere que el correo también diga «reel gratis», es un cambio aparte de dos líneas.

`python3 tools/prueba_sitio.py` → `OK`, **salida 0**.

## Cierre 2 · capturas antes y después

`docs/reportes/capturas-boton-brandcut/`, «antes» a la izquierda y «después» a la derecha (Chrome, caché apagada): portada a 1440 y 390; héroe de `/brandcut/` en EN y ES a 1440 y 390; sección 4 en EN y ES a 390. Lo único que cambia son las palabras del botón; el ancho del botón crece o encoge unos píxeles con el texto.
