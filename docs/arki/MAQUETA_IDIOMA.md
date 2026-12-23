# Maqueta de la portada en un solo idioma · 23-12-2026 (orden 62-2)

Rama `feat/maqueta-portada`. Dos páginas nuevas, **noindex, nofollow, sin ningún enlace desde el sitio** (ninguna otra página las nombra y no están en `sitemap.xml`):

- **`maqueta-portada/en/index.html`**: todo en inglés (aviso, menú, titular, tarjetas, esquema, `alt`, pie).
- **`maqueta-portada/es/index.html`**: todo en español (lo mismo, con `<html lang="es">`).

La maqueta original (`maqueta-portada/index.html`, con las notas en español y el sitio en inglés) se deja como estaba. Todas las rutas son internas y las verifica `tools/prueba_sitio.py` (salida 0 con las 7 páginas).

## De dónde sale cada texto

- **Inglés:** los mismos textos del sitio que ya usaba la maqueta. Dos filas del esquema (Services y About) **están en español en el sitio**; en la versión inglesa están traducidas y la propia fila lo dice.
- **Español:** salen del sitio sin cambios la frase de Brandcut («En minutos, tienes un reel con tu marca.», de `brandcut/texts.js`) y las de Servicios y Sobre mí. **El resto es traducción mía** (titular, subtítulo, frases de las tarjetas y del esquema, textos alternativos): hay que revisarla antes de usarla, igual que ya se hizo con el español de `/brandcut/`. No se agregó ningún dato nuevo.

## Capturas

En `docs/arki/maqueta-capturas/` (`maqueta_en_…` y `maqueta_es_…`, a 1440, 768 y 390 px, primera pantalla y página completa).

| | Inglés | Español |
|---|---|---|
| 1440 × 900 | 4 tarjetas de 469 a 775 px | 4 tarjetas de 574 a 880 px (titular de 3 líneas; entran justo) |
| 768 × 1024 | 394 a 633 px | 458 a 697 px |
| 390 × 844 | lista de 4 filas, de 383 a 751 px | igual, de 383 a 751 px |

Sin desborde horizontal, sin imágenes rotas y sin peticiones fallidas en ninguna de las seis combinaciones. El español es unos 15 % más largo: a 1440 px el titular pasa de 2 a 3 líneas y la tira de tarjetas queda a 20 px del borde inferior de la pantalla.

## Recomendación

**Una sola portada en inglés como base, con el interruptor ES / EN que ya existe en `/brandcut/` (y en la rama local `portada-orden`), y el español elegido por el idioma del navegador en la primera visita.**

Por qué, solo con lo que ya está en el sitio:

1. Todo lo que no es la página visible ya está en inglés: `<title>`, descripción, `og:`, `llms.txt` y 9 de las 11 secciones de la portada. El inglés es el idioma por defecto de lo que ven los buscadores.
2. El sitio ya mezcla hoy; lo que hay que cerrar es Services y About. Con interruptor, esas dos secciones pasan a tener versión en inglés **y** en español, y la mezcla desaparece sin quitarle el español a quien lo quiere (hoy Services y About están en español).
3. `/brandcut/` ya resolvió el mismo problema con ese mecanismo (un solo archivo de textos, ES / EN, idioma del navegador y elección recordada); reutilizarlo cuesta menos que mantener dos portadas.
4. Una portada **solo en español** obligaría a traducir 9 secciones, el `<title>` y `llms.txt`, y dejaría fuera lo que hoy está en inglés.

Lo que esta recomendación **no** sabe: a qué público quiere llegar Martín primero (no hay un dato del sitio que lo diga) ni si prefiere una URL por idioma (`/es/`). Esas dos son su decisión.

---

## Actualización · orden 70-4 · una sola portada con botón ES / EN (23-12-2026)

Nueva página **`maqueta-portada/bilingue/index.html`**: junta en un solo archivo las versiones en inglés y en español (`en/` y `es/` se dejan como estaban; se pueden borrar cuando Martín diga que sí). Sigue **sin enlaces** desde el sitio (verificado: ningún archivo nombra `bilingue`), **`noindex, nofollow`**, fuera de `sitemap.xml`.

- **Base en inglés:** el HTML estático está en inglés (`lang="en"`, `<title>`, textos y `alt`), así que sin JavaScript y para los buscadores se ve inglés.
- **Botón ES / EN** junto al menú, con `aria-pressed` y foco visible. Cambia textos, `alt`, `<title>` y `<html lang>`. Mecanismo igual al de `/brandcut/`: elección recordada en `localStorage` (`mm-lang`); en la primera visita, el idioma del navegador (`es…` → español; cualquier otro → inglés). **Ojo:** un Chrome de Martín en español abre la maqueta en español.
- **Un solo título principal:** el titular «AI tools, apps and films by Martín Campos.» es el único `<h1>` (medido: 1 en inglés y 1 en español); «Martin Make» pasó a ser un párrafo.
- **Menos movimiento:** `scroll-behavior: smooth` solo dentro de `@media (prefers-reduced-motion: no-preference)`. Medido con la preferencia emulada: `reduce` → `auto`; sin preferencia → `smooth`. Esta página no tiene otras animaciones.
- Gris de las etiquetas pequeñas: `#8e7b65` (4,5 : 1) en vez de `#6b5d4c`, para no estrenar una página con el contraste bajo (ver `feat/gris-legible`).
- Los 51 textos y `alt` salen de las dos páginas anteriores sin cambiarlos; el español sigue siendo traducción de Claude, por revisar.

Capturas en `docs/arki/maqueta-capturas/maqueta_bilingue_{en,es}_{390,768,1440}_{primera-pantalla,completa}.jpg`. A 390 px las 4 tarjetas siguen completas en ambos idiomas (lista de 4 filas); a 1440 el titular en español pasa a 3 líneas y las tarjetas siguen a la vista.

`tools/prueba_sitio.py` (de `chore/prueba-sitio`, corrido contra esta rama) → `OK`, salida 0, con 8 páginas.
