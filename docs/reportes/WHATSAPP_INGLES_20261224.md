# WhatsApp en inglés · 95-2 · 24-12-2026

Rama `fix/whatsapp-ingles` desde `origin/ensayo/web-junta` (`34e4faa`). Cambio: 5 líneas de `brandcut/texts.js` (bloque `en`): 112, 242, 245, 248, 251. El bloque `es` no se tocó. No se envió ningún mensaje.

| Tarjeta | EN (antes) | EN (ahora) | ES (sin cambio) |
|---|---|---|---|
| Calendario | Hola, quiero planificar mi mes de contenido con Brandcut | Hi, I would like to plan my month of content with Brandcut | Hola, quiero planificar mi mes de contenido con Brandcut |
| Reel de regalo | Hola, quiero mi reel de regalo de Brandcut | Hi, I would like my free Brandcut reel | Hola, quiero mi reel de regalo de Brandcut |
| Plan semanal | Hola, quiero el Plan Semanal de Brandcut | Hi, I would like the Brandcut Weekly plan | Hola, quiero el Plan Semanal de Brandcut |
| Plan diario | Hola, quiero el Plan Diario de Brandcut | Hi, I would like the Brandcut Daily plan | Hola, quiero el Plan Diario de Brandcut |
| Brandcut Basic | Hola, quiero saber de Brandcut Básico | Hi, I would like to know about Brandcut Basic | Hola, quiero saber de Brandcut Básico |

Comprobado en Chrome con el interruptor ES / EN sobre la página local: los 7 botones de WhatsApp (héroe, calendario, 4 tarjetas, cierre) abren, en cada idioma, el mensaje de la tabla y ninguno queda en el otro idioma. `tools/prueba_sitio.py`: salida 0.

Nota: en español el mensaje de la tarjeta de regalo dice «reel de regalo» y el del botón del héroe «reel gratis»; no se unificó.
