# Landing lista para publicar · 23-12-2026 (bloque N1)

Rama `claude/project-thread-oc468m`, desde `feat/publicable-1`. Sin publicar: `main` no se tocó. Los 7 videos tampoco.

## Qué trae y cómo dejar fuera cada parte

| Parte | Commit | Para dejarla fuera |
|---|---|---|
| Botón «Request your free reel» / «Pide tu reel gratis» | `f087672` (une `feat/boton-brandcut`) | `git revert -m 1 f087672` |
| Gris `#6b5d4c` → `#8e7b65` | `748de71` (une `feat/gris-legible`) y `9aaa308` | primero `git revert 9aaa308`, luego `git revert -m 1 748de71` |
| WhatsApp: «Hola, quiero mi reel gratis de Brandcut» / «Hi, I would like my free Brandcut reel» | `6b8bc24` | `git revert 6b8bc24` |
| Correo: «Mi reel gratis de Brandcut» / «My free Brandcut reel», asunto y cuerpo | `0ccc166` | `git revert 0ccc166` |
| Cierre de /brandcut/: «Pide tu reel gratis.» y «Uno por marca» en vez de «por invitación», en los dos idiomas | `e5acf49` | `git revert e5acf49` |
| Rojo de los textos pequeños de la estación de fotos, `#c4302b` → `#d64843` | `bf0bdec` | `git revert bf0bdec` |

Cada reversión se probó por separado y ninguna choca.

## Contraste medido

Chromium, recorriendo las tres páginas a 390 y 1440 px, con 0,9 s de espera por tramo. Mínimo exigido: 4,5 : 1 en texto normal (WCAG AA).

- **Rojo de la estación** («Clients» y 01 a 05): 3,60 → **4,60**. El punto grande del título y los fondos rojos con texto blanco quedan igual.
- **Azules de About: no existían.** El informe anterior anotó 4 textos `#0000ee` a 2,1 : 1. Son los enlaces de contacto: medidos sin congelar la página dan **15,35** (WhatsApp, GitHub, TikTok) y **5,34** (correo), y en las capturas se ven claros. Lo más probable es que la medición anterior los tomara a mitad de su transición de color. No se cambió nada.
- **Lithic:** el gris nuevo empeoraba tres rótulos del dibujo, que van sobre papel claro (5,57 → 3,55). Vuelven a su tono original.

## Lo que sigue bajo 4,5 : 1 (ya estaba así, no se tocó)

- «How I work» y «AI for archaeology», gris sobre papel: 3,63.
- «04» de Lithic, terracota sobre papel: 3,07.
- «02» de Showrunner, rojo: 4,40.
- El título y los botones de Brandcut van sobre degradado o imagen, y los adhesivos son dibujos: esta medición no sirve para ellos.
- No se probó en Safari ni en un iPhone real.

## Cierre de /brandcut/

La página terminaba con «funciona por invitación» aunque el botón ofrece un reel gratis. La propuesta solo usa datos que el sitio ya daba: gratis, uno por marca, no es una app abierta, se pide por WhatsApp o correo. Sin plazos ni condiciones nuevas. Si se saca el botón, conviene sacar también este cambio.

## Comprobaciones

- `python3 tools/prueba_sitio.py`: OK, salida 0.
- Enlaces de contacto de `/brandcut/` leídos en el navegador, en español e inglés: llevan los mensajes nuevos.
- Capturas en `capturas-listo-para-publicar/`: a la izquierda `feat/publicable-1`, a la derecha esta rama. Se tomaron sin videos y sin las tipografías de Google (la red de la nube las bloquea), por eso la portada sale con otra letra en ambos lados.
