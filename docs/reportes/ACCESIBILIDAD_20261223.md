# Accesibilidad de las páginas · 23-12-2026 (orden 62-4)

Rama `fix/accesibilidad`, desde `origin/main` (`6fc1de80`). Páginas: portada, `/brandcut/`, `/elixir/` (`/hire/` es solo una redirección a la portada). Medido con Chrome headless a 1440 px: contraste calculado por elemento (texto contra su fondo real, umbral WCAG AA 4,5:1, o 3:1 en texto grande), recorrido real con la tecla Tab, y `prefers-reduced-motion: reduce` emulado. No es una auditoría con lector de pantalla: no se probó VoiceOver.

## Lo que ya estaba bien (medido)

- **Foco con teclado:** en las 3 páginas, las 47 paradas de Tab (18 portada, 26 Brandcut, 3 Elixir) muestran un indicador de foco. En Brandcut es propio (anillo terracota de 2 px); en portada y Elixir es el anillo por defecto del navegador. Ninguna parada queda sin indicador.
- **Textos alternativos:** ninguna `<img>` sin atributo `alt`. Los `alt=""` de la portada (9) son decorativos: logo, 3 imágenes de fondo en movimiento y 5 fotos de la estación que ya tienen su texto al lado (`<b>` y `<span>`).
- **Movimiento reducido:** con la preferencia activa no queda ninguna animación infinita ni ningún video en reproducción en las 3 páginas.
- Enlace «saltar al contenido» en portada y Brandcut; un solo `<main>` por página; ningún salto de nivel de títulos (h1 → h3).

## Corregido en esta rama (no cambia el diseño: solo atributos y una regla de CSS)

| Cambio | Archivo | Antes → después |
|---|---|---|
| Idioma de la página `es` → `en` (9 de 11 secciones están en inglés) y `lang="es"` en las secciones Services y About, que sí están en español | `index.html` (`<html>`, secciones `#services` y `#about`) | un lector de pantalla leía en español texto inglés → lee cada parte en su idioma |
| Nombre accesible en los 5 videos de la portada (Elixir, promo de Brandcut, Pad Works, Showrunner Editor, Wattai); el medidor contaba 4 sin nombre | `index.html` | 4 sin nombre medidos → 0 |
| Nombre en el video de la película | `elixir/index.html` | 1 → 0 |
| Los 3 videos de «muro de pantallas» (puramente decorativos) pasan a `aria-hidden="true"` | `brandcut/index.html` | un lector los anunciaba como video sin nombre |
| Con movimiento reducido, el desplazamiento suave de la portada se apaga (`scroll-behavior: auto` dentro de `prefers-reduced-motion`) | `index.html` (CSS) | `smooth` → `auto` medido |

`tools/prueba_sitio.py` con salida 0 en esta rama (4 páginas, sin enlaces rotos ni videos faltantes). Capturas no hacen falta: ningún píxel cambia.

## Lo que NO se corrigió, porque cambiaría el diseño o necesita una decisión (lista)

1. **Contraste del texto de apoyo: el más importante.** El color `--fg-mute` (`#6b5d4c`, `index.html:172`, `brandcut/index.html:129`, `elixir/index.html:18`, `martinmake-tokens.css:25`) sobre el fondo casi negro da **3,0 a 3,1 : 1**, y se usa en textos de 9 a 12 px (etiquetas «01 · BRAND», «Consumer app · live», pies de foto «Before / After», créditos y pie de Elixir, menú de la portada). Mínimo AA: 4,5 : 1. Medido: 45 elementos en la portada, 10 en Elixir, 2 en Brandcut. **Corregirlo es aclarar ese gris**; sube de forma visible. Propuesta: un tono desde `#6b5d4c` hacia `#8e7f6a` (aproximadamente 4,5 : 1; falta medirlo con la herramienta antes de aplicar). Es una decisión de diseño de Martín.
2. **Texto sobre video o imagen en Brandcut** (el titular `h1` del héroe, los botones «Pide tu invitación» y «Escríbenos por WhatsApp», rótulos «Marca / Receta» de las tarjetas): 18 elementos con fondo de imagen o video, donde el contraste **no se puede calcular de forma fiable** y cambia con el cuadro. Pendiente de revisión a ojo cuadro por cuadro. Quedan «sin verificar».
3. **La portada no tiene ningún `<h1>`** (0 medidos). Agregarlo exige elegir qué texto lo lleva (hoy el título está dentro de un logotipo) y puede cambiar el diseño. Los lectores de pantalla pierden el punto de entrada.
4. **Desplazamiento suave desde código:** los botones del tipo `onclick="…scrollIntoView({behavior:'smooth'})"` (por ejemplo los de la portada, `index.html` cerca de la línea 1180) siguen desplazando suave aunque la persona pidiera menos movimiento, porque el valor explícito pasa por encima del CSS. Hay que cambiarlos a una función común que lea `prefers-reduced-motion` (toca varias líneas de JavaScript).
5. **Videos creados por JavaScript** (las miniaturas de los 3 reels del calendario de `/brandcut/`) no llevan nombre ni `aria-hidden`; el medidor los cuenta como «sin nombre» (también cuenta los 3 muros ya marcados como decorativos, que el medidor no reconoce, por eso el número de Brandcut no baja).
6. **Anillo de foco por defecto en portada y Elixir:** es azul oscuro (`rgb(0,95,204)`) sobre fondo casi negro: existe pero se ve poco. Un anillo terracota como el de Brandcut es un cambio visual pequeño; decisión de diseño.
7. **Sin verificar:** lector de pantalla real (VoiceOver), orden de lectura en teléfono, tamaño mínimo de los botones táctiles (24 px) y contraste en 390 px.
