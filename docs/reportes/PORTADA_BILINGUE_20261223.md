# Portada bilingüe · 23-12-2026

Rama `claude/project-thread-zvngre`, desde `claude/project-thread-oc468m` (PR 3). Sin publicar. Maqueta aprobada por Martín el 23-12: `feat/maqueta-portada`.

## Qué cambia

- **Primera pantalla nueva:** titular, contacto y cuatro tarjetas (Elixir, Wattai, Pad Works, Brandcut).
- **Orden:** Elixir, Brandcut, Pad Works, Wattai, Showrunner, Lithic, EventClick, estación de fotos, Cómo trabajo, Servicios, Sobre mí.
- **Idioma:** español si el navegador está en español, inglés para el resto. Botón ES / EN; la elección se recuerda y se comparte con `/brandcut/` (clave `mm-lang`).
- **Correcciones de Martín:** «App de consumo · publicada» y «Desarrollador independiente».
- **Menú:** Trabajo, Brandcut, Servicios, Sobre mí, Contacto.

## Dónde están los textos

El inglés está en `index.html`; el español, en `texts.js`. Servicios y Sobre mí ya existían en español: ahí lo traducido es el inglés. Las traducciones son de Claude y las revisa Martín.

`#work` ahora es la tira de tarjetas; «Cómo trabajo» pasó a `#how`.

## Arreglos hechos de paso

- «Showrunner» y «EventClick» se cortaban o tocaban el borde en teléfonos.
- El menú no se leía sobre las secciones claras.
- «Contact» podía llegar a un punto equivocado: faltaba el tamaño de algunas imágenes.
- Los adhesivos fijos se esconden mientras tapan la primera pantalla.
- «Probás» → «Pruebas» en la ventana de Web apps.

## Falta (marcado, no inventado)

- Imagen «PROYECTOS»: la actual dice PROJECTS. En español va un título tipográfico en su lugar (`.pj-cover-es`).
- `/elixir/` sigue solo en inglés.
- «Live photo station» queda en inglés en los dos idiomas, como en la maqueta.

## Comprobado

Chromium, en español e inglés, a 1440, 1366, 1280, 1024, 768, 390, 360 y 320 px: sin desborde horizontal ni errores. Las cuatro tarjetas caben en la primera pantalla salvo en 360 × 640 y 320 × 568. Botón de idioma, menú, tarjetas, ventanas de servicio y demo de fotos probados. `tools/prueba_sitio.py`: OK. No se probó en Safari ni en un iPhone real.
