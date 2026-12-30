# REVISIÓN 200 · los dos videos nuevos de Showrunner antes de publicarlos · 30-12-2026

**PARA MARTÍN**
1. **Qué se encontró:** nada ALTO. En los 4 videos no hay clientes, correos, rutas, llaves, errores ni trabajos ajenos; todo lo que se ve es Showrunner, el teaser y el show de Elixir. Hay 1 hallazgo MEDIO (el título «4K, vertical o ProRes» del video del editor nombra «vertical» y no se ve) y 7 BAJOS.
2. **Qué quedó corregido:** nada; esta orden solo informa. Lo que corregiría la nube va en la lista del final.
3. **Qué decides tú:** si publicas con el MEDIO como está (si Showrunner sí exporta vertical, es verdad pero no se ve) o pides un título sin «vertical»; y si es cierto que Showrunner «corre en tu computador, sin internet», porque lo dice un video y no se puede ver.

**¿Se puede publicar? SÍ.** Condición suave: que confirmes las dos frases de arriba.

Revisado: PR 13, `claude/project-thread-ml2wzt`, commit `fbd0429c` (la rama no avanzó; no se tocó), contra `origin/main` `9964110`. 27 archivos, +355 / −51; 4 videos (59,8 MB), 4 pósters, 4 imágenes para compartir y 8 páginas nuevas.

| Punto | Resultado |
|---|---|
| 200-1 Nada privado en la imagen | OK · 125 cuadros vistos · 0 hallazgos de privacidad |
| 200-2 El texto es lo que se ve | 1 MEDIO · 3 BAJOS |
| 200-3 Las páginas nuevas | OK · 2 BAJOS |
| 200-4 Lo de antes sigue | OK · 2 BAJOS |

## 200-1 · Nada privado en la imagen: OK

`ffmpeg` estaba instalado. Un cuadro cada 2 s a 960 de ancho, con `nice -n 10`, de a un video, en `~/Documents/revision-200/` (fuera del repo):

| Video | Duración | Cuadros vistos |
|---|---|---|
| `showrunner-editor-en.mp4` | 0:58 | 29 |
| `showrunner-editor-es.mp4` | 0:58 | 29 |
| `showrunner-show-en.mp4` | 0:54 | 27 |
| `showrunner-show-es.mp4` | 0:54 | 27 |
| Los 4 pósters | — | 4 |
| Cuadros extra cada 0,5 s, editor inglés, 0:45–0:52 (para comprobar el título de exportar) | — | 9 |

**Total: 125 imágenes, todas miradas una por una.** También miré las 2 imágenes de 1200 × 630 que hacen las páginas nuevas.

Qué se ve: la ventana del editor con el proyecto «Elixir · Teaser 2» (los planos, la mezcla de 15 pistas, sonidos con nombres como «AIRE_1», «CHOQUE_1», «GOLPE_1»), la ventana de exportar, la Fábrica de fondos, el catálogo de transiciones («Resultados», «Siguiente paso», datos de muestra) y el show «Elixir · Live show» con su teléfono dibujado.

Busqué y no hay: nombres ni logos de clientes, correos, rutas del Mac, nombres de proyectos ajenos, llaves, frases de un trabajo real ni avisos de error. Los únicos textos propios son Elixir, Showrunner Editor y martinmake.com. Ninguna barra del sistema ni pestañas del navegador salen en pantalla.

Solo anoto, sin ser privado: la letra de la aplicación sale en español en los dos videos en inglés (ver 200-2).

## 200-2 · Lo que dice el texto es lo que se ve: 1 MEDIO · 3 BAJOS

Verificado contra los cuadros (segundo del video):

| Texto del video | Se ve |
|---|---|
| «53 planos, una línea de tiempo» (0:06) | sí: la línea de tiempo llega a «Plano 53» |
| «Cortas y la línea de tiempo cierra el hueco» (0:10–0:16) | sí: se corta y los planos siguientes se corren |
| «Títulos que se mueven solos» (0:18–0:24) | sí: «TITLE» y luego «ELIXIR» |
| «Ruedas de color y curvas en cada clip» (0:26–0:30) | sí: ruedas, curva maestra y «Ver antes / después» |
| «Un solo look para toda la película» · «Ocho looks» (0:32–0:36) | sí: ocho looks más «Ninguno» |
| «Una mezcladora completa dentro del editor» (0:38–0:44) | sí: una mezcla con volumen, efectos y medidor por pista |
| «Exporta en 4K, vertical o ProRes» (0:46–0:49) | **4K sí (0:48) y ProRes 422 sí (0:49); «vertical» no** |
| «Run the whole show from one computer» (0:02) · «Your phone is the remote» (0:04–0:10) | sí |
| «Entra y te espera» (0:12–0:20) | sí: «reposo · vuelta 1 · 12 s» |
| «Fondos vivos para cualquier pantalla» (0:22–0:30) | sí, con «Ultra-wide» |
| «128 transiciones para elegir» (0:32–0:36) | sí: «Todas 128» |
| «Film on the wall, too» · «Corre en tu computador, sin internet» (0:38–0:48) | el cine en la pared sí; **«sin internet» no se puede ver** |
| «A negro, con un toque» (0:50) | sí: «Pantalla en negro» y «Quitar negro» |

Duraciones: 0:58 y 0:54 coinciden con los archivos (58,3 s y 54,4 s). «Sala simulada» / «Simulated venue» está donde la sala es dibujada: la etiqueta sobre el cuadro de las dos páginas del show (`/ver/` y `/watch/showrunner-en-vivo/`), y en la portada la línea bajo el video (`index.html:1528`) más el `aria-label` del video (`index.html:1526`).

Faltas de ortografía en los dos idiomas: ninguna (títulos, descripciones, subtítulos de los videos y textos de las páginas).

- **MEDIO 1 · «vertical» no se ve.** `media/showrunner-editor-en.mp4` y `showrunner-editor-es.mp4`, 0:46–0:49: el título dice «Export in 4K, vertical or ProRes» / «Exporta en 4K, vertical o ProRes», y el subtítulo «listo para el cine o el celular». Se ve 1920 × 820, 4K y ProRes, pero ningún formato vertical. Arreglo: sacar «vertical» del título (quedaría «Exporta en 4K o ProRes») o mostrar la opción vertical antes del cuadro 0:50. Es texto grabado en el video: lo corrige quien lo editó.
- **BAJO 1 · «sin internet» sin prueba en pantalla.** `media/showrunner-show-en.mp4` y `-es.mp4`, 0:38–0:48, y el póster de cada uno. Es una afirmación del producto: Martín confirma que es cierta. Arreglo: si no es del todo cierta, «Corre en tu computador» a secas.
- **BAJO 2 · la letra de la aplicación sale en español en los videos en inglés.** `media/showrunner-editor-en.mp4` (todo el video: «Importar…», «Exportar…», «Ruedas», «Mezcla»), `media/showrunner-show-en.mp4` (teléfono con «SIGUIENTE», «Anterior», «Negro», «En vivo»). Los subtítulos sí están en inglés. Arreglo: una línea en la página que diga que la aplicación está en español, o nada si así se quiere mostrar.
- **BAJO 3 · lo que no se ve de «en tus colores».** `media/showrunner-show-en.mp4`, 0:22–0:30: «Drawn live, in your colors». Se ve la pestaña «Color» pero nunca se cambia un color. Arreglo: cambiar un color en el video, o «Drawn live».

## 200-3 · Las páginas nuevas: OK · 2 BAJOS

8 páginas: `watch/` y `ver/` de `showrunner-funciones` y `showrunner-en-vivo`, más sus tarjetas en las listas.

| Dato | `showrunner-funciones` | `showrunner-en-vivo` |
|---|---|---|
| Título | «Lo que hace Showrunner Editor» / «What Showrunner Editor does» | «Un show en vivo desde el celular» / «A live show from your phone» |
| Descripción propia | sí, en cada idioma | sí, en cada idioma |
| Dirección propia (`og:url` = canónica) | `…/ver/showrunner-funciones/`, `…/watch/showrunner-funciones/` | `…/ver/showrunner-en-vivo/`, `…/watch/showrunner-en-vivo/` |
| Imagen | `compartir/img/showrunner-funciones.jpg`, 1200 × 630 (la página lo declara y lo mide), 98 KB | `compartir/img/showrunner-en-vivo.jpg`, 1200 × 630, 90 KB |
| Video en español | `/media/showrunner-editor-es.mp4` (en `/ver/`) | `/media/showrunner-show-es.mp4` (en `/ver/`) |
| Video en inglés | `/media/showrunner-editor-en.mp4` (en `/watch/`) | `/media/showrunner-show-en.mp4` (en `/watch/`) |
| Póster | `…-editor-es-poster.jpg` / `…-en-poster.jpg`, el del idioma | `…-show-es-poster.jpg` / `…-en-poster.jpg`, el del idioma |
| `hreflang` es ↔ en | recíproco; cada página se nombra a sí misma | igual |
| `lang`, `og:locale`, `twitter:image` | `es`/`en`, `es_CL`/`en_US`, igual a `og:image` | igual |
| Archivos que nombran | los 4 videos, los 4 pósters y las 2 imágenes existen | igual |
| Enlaces internos | ninguno roto; botón «Conoce Showrunner» / «See Showrunner» lleva a `/#showrunner` | igual |

- **BAJO 4 · la imagen para compartir de las páginas en español sale en inglés.** `tools/enlaces_videos.py:221` hace la imagen desde `x['p']`, el póster en inglés, para las dos lenguas. Quien reciba `/ver/showrunner-funciones/` en WhatsApp verá «53 shots, one timeline», y `/ver/showrunner-en-vivo/` verá «Film on the wall, too». Arreglo: hacer la imagen de cada idioma desde su póster (`x['es'][1]` en `/ver/`) y subir una segunda imagen por video.
- **BAJO 5 · la imagen para compartir del show no lleva el aviso «Sala simulada».** `compartir/img/showrunner-en-vivo.jpg`. La etiqueta existe en la página y en la portada, pero quien ve solo la vista previa no la ve. Arreglo: sumar la etiqueta a esa imagen o un texto en `og:description`.

La lista nueva `/ver/` y `/watch/` y las tarjetas «Más videos» de las otras páginas ya traen los videos nuevos. En las páginas de los otros videos cambian solo las tarjetas (una sale y entra otra).

## 200-4 · Lo de antes sigue: OK · 2 BAJOS

- `tools/prueba_sitio.py`: OK, código 0, 40 páginas (36 de antes + 4 nuevas), sin enlaces rotos ni videos faltantes.
- `tools/enlaces_videos.py`: código 0, «17 videos · 36 páginas», y no cambia ningún archivo: lo publicado es lo que el programa genera.
- Ningún video publicado se perdió ni cambió de dirección: `git diff --name-status -M` no muestra archivos borrados ni renombrados, y el `og:url` de las 32 páginas que ya estaban es idéntico al de `main`. Las 32 direcciones del sitemap siguen y se suman 4.
- Sitemap: `sitemap-videos.xml` pasa de 32 a 36 direcciones; las 4 nuevas son `/ver/` y `/watch/` de `showrunner-funciones` y `showrunner-en-vivo`. `lastmod` de todo el archivo pasa a 2026-12-30 (`tools/enlaces_videos.py:22`), también el de las 32 que no cambiaron.
- La portada pesa de más: `index.html` 120 789 → 122 377 bytes (+1 588 B; +320 B comprimido). Los dos videos nuevos están en la sección Showrunner y esperan al botón: son `preload="none"` y llevan controles, y la portada no tiene `autoplay` en ellos; empezar uno pausa a los otros tres (`index.html:1535-1536`; la regla ya existía y ahora cubre los cuatro).
- **BAJO 6 · dos pósters más en la portada.** Los pósters `media/showrunner-editor-en-poster.jpg` (233 KB) y `media/showrunner-show-en-poster.jpg` (196 KB) se piden al cargar la portada: +429 KB que antes no estaban. No están marcados como diferidos. Arreglo: reducirlos a unos 60–100 KB (la portada ya usa pósters de 60 a 270 KB).
- **BAJO 7 · el repositorio crece 60 MB.** Los 4 videos pesan 17,1 + 17,0 + 12,8 + 12,9 = 59,8 MB. Cada persona descarga solo el de su idioma, pero el repositorio es público y esos archivos quedan para siempre en el historial. Arreglo: avisarlo; si más adelante pesa, bajar el bitrate (hoy van a unos 2 Mbit/s).

## Lo que no se probó

- No abrí Chrome ni miré las páginas dibujadas (la orden lo prohíbe): el aspecto de las páginas nuevas, la etiqueta «Sala simulada» sobre el cuadro, el botón de reproducir y el botón «Compartir» se revisaron en el código, no a la vista.
- No oí el audio de los videos: solo imagen. El audio es AAC en los 4.
- No probé cómo se ven en WhatsApp ni en otras redes.

## Lista para la nube (lo que corregiría)

1. `media/showrunner-editor-{en,es}.mp4`, 0:46–0:49: sacar «vertical» del título o mostrarlo. (MEDIO 1)
2. `media/showrunner-show-{en,es}.mp4`, 0:38–0:48 y sus pósters: confirmar «sin internet» o quitarlo. (BAJO 1)
3. `tools/enlaces_videos.py:221`: imagen para compartir por idioma, desde el póster de ese idioma. (BAJO 4)
4. `tools/enlaces_videos.py`: aviso «Sala simulada» en la imagen para compartir del show o en `og:description`. (BAJO 5)
5. Reducir a 60–100 KB los pósters de la portada de los dos videos nuevos. (BAJO 6)
6. Solo si Martín lo pide: aviso de que la aplicación sale en español en los videos en inglés (BAJO 2); un color cambiado en «en tus colores» (BAJO 3).

## Anotaciones

- La orden pedía comandos sin «cd … &&»: en esta sesión el directorio no persiste fuera del repo principal, así que usé «cd carpeta && comando» en las copias de trabajo.
- La revisión se hizo en una copia de solo lectura del commit `fbd0429c` (sin rama); la rama de la nube no se tocó.
- Sin Chrome, sin convertir video (solo `ffmpeg` para sacar cuadros), sin instalar, sin borrar, sin gasto y sin leer llaves. Nada pidió permiso. Sin «Nuevo vol». Carga del Mac al trabajar: 2 a 4.
- Los cuadros quedan en `~/Documents/revision-200/` (6,1 MB), fuera del repo.
