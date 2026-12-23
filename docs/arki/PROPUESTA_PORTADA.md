# Propuesta · portada y orden de proyectos · 23-12-2026

**Propuesta de diseño, sin tocar el sitio.** Rama `docs/propuesta-portada`. Base: `origin/main` = `6fc1de80`.
Regla de esta propuesta: **solo se usan textos, cifras y enlaces que ya están en el sitio** (portada, `/brandcut/`, `/elixir/`, `llms.txt`). Cada frase propuesta indica de dónde sale. Nada inventado: ni clientes, ni números, ni premios.

## 1. El problema, en una frase

Hoy lo primero que ve un desconocido (a 390, 768 y 1440 px; capturas en la auditoría) es **«Elixir Creator.»** y una película de 4:45. Es una buena pieza, pero nada dice **quién es Martín, qué hace ni cómo contratarlo**; eso está recién al final (Services, About) y, además, esas dos secciones están en español en una página inglesa (ver `docs/reportes/AUDITORIA_SITIO_20261223.md`, problema 3). Tampoco hay `<h1>` en la portada.

## 2. La prueba de los 10 segundos

Un desconocido, sin hacer scroll en el teléfono (844 px de alto) ni en el escritorio (900 px), debe poder contestar:

1. **¿Quién?** Martín Campos, estudio Martin Make, Santiago de Chile.
2. **¿Qué hace?** Herramientas con IA, apps, plugins de audio y películas, de la idea al producto publicado.
3. **¿Hay prueba?** Cosas publicadas que puede abrir ya (películas, apps en tiendas, plugins con tienda propia).
4. **¿Cómo lo contacto?** Un botón de contacto visible sin buscar.

Hoy se contesta bien solo la 3 (la película). La propuesta contesta las 4.

## 3. Primera pantalla propuesta

Todo el texto sale de frases ya publicadas:

| Pieza | Texto propuesto | De dónde sale |
|---|---|---|
| `<h1>` | **Martin Make** (marca; el titular largo va debajo) | marca del encabezado |
| Titular | «AI tools, apps and films by Martín Campos.» | `<title>` de la portada |
| Subtítulo | «Studio in Santiago, Chile. Designed and built end to end.» | `llms.txt` («designed and built end to end») y `<title>` |
| Botón principal | **Contact →** (abre `#contact`, ya existe en el menú) | menú actual |
| Botón secundario | **See the work ↓** (baja a la tira de proyectos) | nuevo, sin texto de contenido |
| Tira de prueba (4 tarjetas) | ver abajo | cada tarjeta usa el texto que ya tiene su sección |

Tira de prueba, cada tarjeta con su imagen o póster ya existente y un enlace a su sección:

1. **Elixir Creator**: «A sci-fi saga made with AI.» · 4:45 (de la sección Elixir).
2. **Wattai**: «Point your phone at any appliance. Know what it really costs.» · «On the App Store and Google Play.»
3. **Pad Works**: «Audio software · end to end» · «VST3 · AU · macOS».
4. **Brandcut**: «Paste your website or your logo. In minutes, you get a reel with your brand.»

Boceto escritorio 1440 × 900 (≈):

```
[MM Martin Make]                    Elixir Brandcut Work Projects ... Contact →
────────────────────────────────────────────────────────────────────────────
 Martin Make                                     (columna de logos, como hoy)
 AI tools, apps and films by Martín Campos.
 Studio in Santiago, Chile. Designed and built end to end.
 [ Contact → ]  [ See the work ↓ ]

 ┌─ Elixir ─┐ ┌─ Wattai ─┐ ┌─ Pad Works ─┐ ┌─ Brandcut ─┐
 │  póster  │ │  imagen  │ │   imagen    │ │  póster    │   ← 4 tarjetas, una fila
 │  4:45    │ │ App Store│ │ VST3·AU·mac │ │ reel en min│
 └──────────┘ └──────────┘ └─────────────┘ └────────────┘
```

Boceto teléfono 390 × 844 (≈):

```
[MM Martin Make]            ☰
 Martin Make
 AI tools, apps and films
 by Martín Campos.
 Studio in Santiago, Chile.
 Designed and built end to end.
 [ Contact → ]
 ┌─ Elixir ─┐ ┌─ Wattai ─┐    ← 2 × 2, tarjetas
 ├─ Pad W. ─┤ ├─ Brandcut┤       (la tira pasa a 2 columnas)
```

La película de Elixir **no se quita**: pasa a ser la primera sección bajo la tira. Es la pieza que más impresiona; solo deja de estar sola.

## 4. Orden propuesto de las secciones

| # | Hoy | Propuesto | Por qué (solo con lo que ya dice el sitio) |
|---|---|---|---|
| 0 | — | **Presentación + tira de 4** | responde quién, qué, prueba y contacto |
| 1 | Elixir Creator | **Elixir Creator** | firma de Martín: «idea, script, music and production» (todo suyo) |
| 2 | Brandcut | **Brandcut** | es el único producto con botón de acción directo para un cliente |
| 3 | How I work | **Pad Works** | «A plugin company, built from the idea to the checkout»: prueba de que publica y cobra |
| 4 | Pad Works | **Wattai** | «Consumer app · live», «On the App Store and Google Play» |
| 5 | Showrunner Editor | **Showrunner Editor** | «The editor behind Elixir and Brandcut»: explica cómo se hace lo anterior |
| 6 | Wattai | **Lithic** | «AI for archaeology» |
| 7 | Lithic | **EventClick** | «Client work · marketplace» |
| 8 | EventClick | **Live photo station** | «Live service · built for Fashion's Park» |
| 9 | Live photo station | **How I work** | el método se entiende mejor después de ver el resultado |
| 10 | Services | **Services** | el cierre natural antes de contactar |
| 11 | About | **About** | |

Dos movimientos explicados:
- **«How I work» pasa del puesto 3 al 9.** Hoy es una sección de texto («orchestrator», «agent that builds in the terminal», «gates») que aparece antes de haber visto un solo producto de la sección Projects. Después de los proyectos funciona como «así se hizo todo esto».
- **Pad Works y Wattai suben antes de Showrunner.** Son los dos con producto publicado y en venta o en tienda; Showrunner, Lithic y EventClick son más técnicos o de nicho para un primer visitante.

El menú sigue la misma secuencia (hoy: Elixir, Brandcut, Work, Projects, Showrunner, Wattai, Lithic, Photo station, Services, About, Contact). Propuesta de menú: **Work** (baja a la tira / proyectos), **Brandcut**, **Services**, **About**, **Contact →**; el resto de nombres entra en el submenú o en la propia sección Projects. Menos palabras en el borde significa menos decisiones en los primeros 10 s.

## 5. Lo que hay que resolver antes (decisiones de Martín)

1. **Idioma.** La portada pública está en inglés, pero Services y About están en español. Hay que decidir uno solo, o publicar el interruptor ES / EN que ya existe en la rama local `portada-orden` (18 commits que **no están en origin**; ver `docs/ESTADO.md`). Esta propuesta usa el inglés porque es el idioma de todo el resto de la portada y de las meta etiquetas.
2. **«Free» o «invitación».** El botón de Brandcut en la portada dice «Get your free reel»; `/brandcut/` dice «Request your invitation» y «It is not an open app». La tarjeta de Brandcut de la tira debe usar la frase verdadera. No se propone una frase nueva aquí.
3. **Contacto principal.** La portada ya tiene `hola@martinmake.com` y un WhatsApp. El botón **Contact →** debería abrir la opción que Martín prefiera primero.
4. **La tira de 4: ¿cuáles cuatro?** Se proponen Elixir, Wattai, Pad Works y Brandcut. Si Martín prefiere mostrar Showrunner, es un intercambio de una tarjeta.
5. **Hacer algo con los 81 MB de la película** (auditoría, problema 4) antes de ponerla más arriba en la página.

## 6. Cómo comprobar que funcionó (sin inventar métricas)

- Prueba de papel: mostrar la primera pantalla (390 y 1440) durante 10 segundos a cinco personas que no conozcan a Martín, taparla y preguntar las 4 preguntas de la sección 2. Pasa si al menos 4 de 5 contestan 1, 2 y 4; las respuestas sirven de dato, no se promedian.
- Revisión técnica: `python3 tools/prueba_sitio.py` (rama `chore/prueba-sitio`) debe seguir pasando tras reordenar secciones (los enlaces `#…` del menú se verifican como anclas).
- Capturas a 390, 768 y 1440 antes de publicar; nada cortado, sin desborde horizontal.

## 7. Qué NO propone este documento

- No cambia `index.html` ni ningún video; no publica.
- No propone textos de marketing nuevos, cifras, clientes ni testimonios.
- No decide entre inglés y español.
- No toca `/brandcut/` ni `/elixir/`.

## 8. Esfuerzo estimado (para Martín, no es compromiso)

Cambios de HTML y CSS en una sola página (`index.html`): una pieza nueva arriba (texto + tira de 4 tarjetas), mover bloques de sitio y ajustar el menú. Sin vídeos nuevos, sin dependencias. Se haría en una rama aparte, con capturas antes de publicar.
