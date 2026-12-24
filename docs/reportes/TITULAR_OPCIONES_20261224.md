# Titular de la portada · dos opciones · 24-12-2026 (orden 95-1)

Rama `docs/titular-opciones` (desde `origin/main`, `9a2d2e9`). **No se aplicó nada.** Las líneas citadas son las de la portada de `ensayo/web-junta` (`34e4faa`), que es donde se aplicaría.

- **A · la de hoy:** «AI tools, apps and films» / «Herramientas de IA, apps y películas».
- **B · propuesta:** «Creative direction with AI: film, design and tools» / «Dirección creativa con IA: cine, diseño y herramientas».

En cada opción el titular, la pestaña, la descripción, la vista previa al compartir y los datos para buscadores dicen lo mismo. La traducción al español es mía (para revisar por Martín).

**Límites que usé** (cuántos caracteres): titular ≤ 70 · título de pestaña y de vista previa ≤ 65 · descripción ≤ 160 · textos de datos estructurados ≤ 220. Son los largos a partir de los cuales Google y WhatsApp suelen cortar; no son reglas de las plataformas.

> **Hallazgo:** lo que hoy está en `ensayo/web-junta` **no cumple** el límite: el título de la pestaña mide 73 en inglés y 85 en español, y la descripción en español 176 (en inglés 156 sí cumple). Por eso la opción A de abajo trae una versión acortada, con el mismo mensaje. En las dos opciones el título de la pestaña va sin «| Santiago, Chile» y sin el nombre del autor; el nombre del sitio queda en `og:site_name` y en la descripción.

## 1. Opción A · «AI tools, apps and films»

| Pieza | EN | largo | ES | largo |
|---|---|---|---|---|
| Titular (`h1`) | AI tools, apps and films by Martín Campos | 41 ✔ | Herramientas de IA, apps y películas de Martín Campos | 53 ✔ |
| Título de pestaña (`<title>`) | AI tools, apps and films · Martin Make | 38 ✔ | Herramientas de IA, apps y películas · Martin Make | 50 ✔ |
| Descripción (`meta description`) | Martín Campos's studio in Santiago, Chile: AI tools, apps and films. Elixir Creator, Brandcut, Pad Works, Showrunner, Wattai and Lithic. | 136 ✔ | Estudio de Martín Campos en Santiago de Chile: herramientas de IA, apps y películas. Elixir Creator, Brandcut, Pad Works, Showrunner, Wattai y Lithic. | 150 ✔ |
| Vista previa al compartir (`og:` y `twitter:`) | título = pestaña; descripción = descripción; imagen sin cambio (`media/og-martinmake.jpg`) | — | igual (solo si el sitio sirve vista previa en español; hoy no, ver `docs/vista-previa`) | — |

Hoy, para comparar: pestaña EN 73 ✘ (límite 65) · ES 85 ✘ (límite 65); descripción EN 156 ✔ · ES 176 ✘ (límite 160).

## 2. Opción B · «Creative direction with AI: film, design and tools»

| Pieza | EN | largo | ES | largo |
|---|---|---|---|---|
| Titular (`h1`) | Creative direction with AI: film, design and tools | 50 ✔ | Dirección creativa con IA: cine, diseño y herramientas | 54 ✔ |
| Título de pestaña (`<title>`) | Creative direction with AI: film, design and tools | 50 ✔ | Dirección creativa con IA: cine, diseño y herramientas | 54 ✔ |
| Descripción (`meta description`) | Creative direction with AI from Santiago, Chile, by Martín Campos: film, design and tools. Elixir Creator, Brandcut, Pad Works, Showrunner and Wattai. | 146 ✔ | Dirección creativa con IA desde Santiago de Chile, por Martín Campos: cine, diseño y herramientas. Elixir Creator, Brandcut, Pad Works, Showrunner y Wattai. | 156 ✔ |
| Vista previa al compartir (`og:` y `twitter:`) | título = pestaña; descripción = descripción; imagen sin cambio | — | igual (misma salvedad) | — |

En B la descripción nombra cinco proyectos (sin Lithic) para caber en 160 en español; Lithic sigue en la página.

## 3. Datos para buscadores (JSON-LD de la portada y `llms.txt`; solo en inglés, los buscadores no leen el español de la portada)

| Campo | Opción A | largo | Opción B | largo |
|---|---|---|---|---|
| `jobTitle` | Founder · AI tools, apps and films | 34 ✔ | Founder · Creative direction with AI | 36 ✔ |
| Persona · `description` | Founder of Martin Make, a studio in Santiago, Chile that designs and builds AI tools, apps and films, from the idea to the launch. | 130 ✔ | Creative director from Santiago, Chile. Directs films, design and tools made with AI, from the idea to the launch. | 114 ✔ |
| ProfilePage · `name` | Martín Campos — AI tools, apps and films | Martin Make | 54 ✔ | Martín Campos — Creative direction with AI: film, design and tools | Martin Make | 80 ✔ |
| ProfilePage · `description` | Martín Campos builds AI tools, apps and films from Santiago, Chile: Pad Works audio plugins, the AI film Elixir, Brandcut, Showrunner and Wattai. | 145 ✔ | Martín Campos directs film, design and tools made with AI from Santiago, Chile: the AI film Elixir, Brandcut, Pad Works audio plugins, Showrunner and Wattai. | 157 ✔ |
| Organización · `description` | Studio of Martín Campos in Santiago, Chile: AI tools, apps, audio plugins and films, designed and built end to end. (sin cambio) | 115 ✔ | Studio of Martín Campos in Santiago, Chile: creative direction with AI, in film, design and tools. | 98 ✔ |
| `llms.txt`, línea de resumen | Studio of Martín Campos in Santiago, Chile: AI tools, apps, audio plugins and films, designed and built end to end. (sin cambio) | 115 ✔ | Studio of Martín Campos in Santiago, Chile: creative direction with AI, in film, design and tools. | 98 ✔ |
| `llms.txt`, párrafo «About» | He designs and builds each product end to end, with AI-assisted workflows, and he is also a musician. | 101 ✔ | His role is creative direction: he leads films, design and tools made with AI, from the idea to the launch, and he is also a musician. | 134 ✔ |

Decisión que no tomé: en B, las ocupaciones «Product designer» y «Product manager» del JSON-LD (`index.html` ~68–93) y la línea «Roles: product designer, creative director, product manager» de `llms.txt` (línea 9) dejarían de decir lo mismo que el titular; en A quedan como están. Si se elige B conviene dejar solo «Creative director».

## 4. Archivos y líneas que cambiarían (en `ensayo/web-junta`)

| Archivo | Línea | Qué | A | B |
|---|---|---|---|---|
| `index.html` | 6 | `<title>` (texto inicial EN) | sí (acortar) | sí |
| `index.html` | 7 | `meta description` (EN) | sí (acortar) | sí |
| `index.html` | 11, 12 | `og:title`, `og:description` | sí | sí |
| `index.html` | 24, 25 | `twitter:title`, `twitter:description` | sí | sí |
| `index.html` | 47, 48 | Persona: `jobTitle`, `description` | sí | sí |
| `index.html` | 120 | Organización: `description` | no | sí |
| `index.html` | 166, 167 | ProfilePage: `name`, `description` | sí | sí |
| `index.html` | ~68–93 | ocupaciones (opcional) | no | opcional |
| `index.html` | 1494 | `h1` (texto inicial EN) | no | sí |
| `texts.js` | 18, 19 | `meta_title`, `meta_description` (ES) | sí | sí |
| `texts.js` | 38 | `intro_title` (ES) | no | sí |
| `llms.txt` | 3 | resumen | no | sí |
| `llms.txt` | 7, 9 | párrafo «About» y roles | sí | sí |

Sin cambios en ninguna opción: `sitemap.xml`, imagen para compartir (se decide en `docs/vista-previa`), `/brandcut/` y `/elixir/`, `intro_sub` («Studio in Santiago, Chile. Designed and built end to end.», sirve a las dos), las descripciones de cada proyecto.

Nota para quien aplique: el `<title>` y la descripción de `index.html` se reescriben en el navegador con `texts.js` (`data-t`, `data-t-content`); `og:` y `twitter:` no se reescriben, así que en español solo cambia la pestaña, no la vista previa.

## 5. Para elegir

- **A** describe lo que hay en la portada (herramientas, apps y películas) y es el texto que ya está traducido y probado. Cambia solo lo necesario para cumplir el largo.
- **B** posiciona a Martín como director creativo y deja «film» primero, pero toca más líneas (13 frente a 9), pide revisar las ocupaciones y no corresponde a lo que más hay en la portada (plugins, apps y software). Es la opción que choca con el SEO de `nyajpg` («Product, design and creative direction») en menos puntos si se descartan las ocupaciones de producto.
