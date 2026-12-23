# Gris legible · 23-12-2026 (orden 70-3)

Rama `feat/gris-legible`, desde `feat/publicable-1`. Sin publicar; `main` no se tocó.

## Qué cambia

El gris de los textos pequeños (etiquetas «01 · BRAND», pies, números, rótulos) **`#6b5d4c` → `#8e7b65`**. Mismo matiz, más claro. Es el tono más oscuro (paso de 1/1000 en brillo, canales redondeados) que llega a 4,5 : 1 sobre el fondo más claro donde aparece este gris. Sigue siendo más tenue que el texto de apoyo `#b9aa90`, así que la jerarquía se mantiene.

Archivos (variable del gris en cada página, más el archivo de tokens): `index.html` (`--fg-mute` y un texto dentro de un dibujo decorativo, línea 1442), `brandcut/index.html` (`--mute`), `elixir/index.html` (`--mute`), `martinmake-tokens.css` (`--color-fg-mute`). **No se tocó** el «MADE BY» del adhesivo (`index.html:1274`): va sobre papel claro y con el gris nuevo bajaría de contraste.

## Cierre 1 · contraste medido en las tres páginas

Chrome (control remoto), recorriendo cada página entera para activar lo que aparece al hacer scroll. Por cada texto visible: color contra el fondo real (se apilan los fondos semitransparentes hasta uno opaco; texto con opacidad incluido). Umbral WCAG AA 4,5 : 1 para texto normal.

| Página | Ancho | Textos en gris | Contraste mínimo antes | Contraste mínimo después |
|---|---|---|---|---|
| Portada | 390 | 29 | 2,87 | **4,51** |
| Portada | 1440 | 39 | 2,87 | **4,51** |
| /brandcut/ | 390 | 17 | 3,09 | **4,85** |
| /brandcut/ | 1440 | 17 | 3,09 | **4,85** |
| /elixir/ | 390 | 10 | 3,14 | **4,92** |
| /elixir/ | 1440 | 10 | 3,14 | **4,92** |

Los 29 + 17 + 10 (390) y 39 + 17 + 10 (1440) textos grises pasan 4,5 : 1. (El informe de accesibilidad hablaba de 3,0–3,1 y 57 elementos: con la medición por texto y recorrido completo salen 2,87 como peor caso en la portada.)

## Lo que esta medición NO cubre (sigue pendiente, no es el gris)

- Otros textos que fallan 4,5 : 1 sin ser este gris (medición a 1440 px, después del cambio): en la portada, **4 textos azules `#0000ee` en About a 2,1 : 1** (parecen enlaces sin estilo, sin verificar a mano), **6 textos rojos `#c4302b` en «Live photo station» a 3,6 : 1** y 10 textos de color `#000` sobre fondo oscuro a 1,03 : 1 (no se identificó qué son); en `/brandcut/`, 4 textos sobre imagen o video. `/elixir/`: 0. No se tocaron: no es el gris que pedía la orden.
- Las secciones «How I work» y «Pad Works» de la portada cambian de color con el scroll (la medición da 1 : 1 en ese estado intermedio, que no es real): no se puede medir con una sola foto.
- Texto sobre video o imagen en Brandcut (lo que ya decía el informe de accesibilidad).
- Contraste en Safari / iPhone real: no se probó.

## Cierre 2 · capturas antes y después

`docs/reportes/capturas-gris-legible/`, «antes» (paquete `feat/publicable-1`) a la izquierda y «después» a la derecha, a 390 y 1440 px, en las tres páginas. Los videos y el muro animado salen en otro cuadro en cada lado (no es parte del cambio).

`python3 tools/prueba_sitio.py` → `OK`, salida 0.
