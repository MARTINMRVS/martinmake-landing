# Los 7 videos livianos · 70-6 · 24-12-2026

Hechos en este Mac, de a uno, con `ffmpeg` (H.264, `preset slow`, CRF 27, audio AAC 96 k, `faststart`, 1080×1920 reducido a 720×1280; los de 1280×720 y 720×1280 conservan su tamaño). Los originales no se tocaron y **ningún video se subió**: están en `~/Documents/martinmake-videos-livianos/` (solo en el Mac). Esta rama lleva solo este informe. Calidad medida contra el original con VMAF (umbral que me puse: 88), SSIM y PSNR.

| Video | Resolución | Segundos | Antes | Después | Baja | CRF | VMAF | SSIM | PSNR (dB) |
|---|---|---|---|---|---|---|---|---|---|
| `brandcut/media/el_rey_ES_web.mp4` | 1080x1920→720x1280 | 14.0 | 7.01 MB | 3.16 MB | 55 % | 27 | 89.7 | 0.967 | 40.7 |
| `brandcut/media/reels/eventclick_2_lo_que_ves_web.mp4` | 1080x1920→720x1280 | 14.0 | 4.57 MB | 0.90 MB | 80 % | 27 | 93.5 | 0.989 | 44.0 |
| `brandcut/media/padworks_el_tropiezo.mp4` | 1080x1920→720x1280 | 14.7 | 6.97 MB | 1.52 MB | 78 % | 27 | 92.4 | 0.984 | 43.5 |
| `media/showrunner-teaser.mp4` | 1280x720→1280x720 | 10.0 | 5.35 MB | 3.93 MB | 27 % | 27 | 93.3 | 0.980 | 38.1 |
| `brandcut/media/reels/eventclick_1_pregunta_de_temporada_web.mp4` | 1080x1920→720x1280 | 11.1 | 4.43 MB | 0.77 MB | 83 % | 27 | 93.4 | 0.988 | 43.9 |
| `brandcut/media/muro_1280x720.mp4` | 1280x720→1280x720 | 10.0 | 3.42 MB | 1.08 MB | 68 % | 27 | 95.5 | 0.982 | 42.3 |
| `brandcut/media/promo/hero_brandcut_web.mp4` | 720x1280→720x1280 | 35.5 | 7.78 MB | 6.28 MB | 19 % | 27 | 92.1 | 0.985 | 42.0 |
| **Total (7)** | | | **39.54 MB** | **17.64 MB** | **55 %** | | | | |

Todos pasan el umbral de VMAF 88 (el más bajo: «El rey», 89,7, que tiene mucho grano y destellos). Duración y audio idénticos al original en los 7 (los de EventClick, Pad Works y el muro no llevan audio, igual que el original).

## Peso de las páginas (solo los videos de la lista)

Suma de archivos si se reprodujeran todos los de la lista; el navegador baja solo los que se ven o se tocan, así que es el tope, no el peso al abrir.

| Página | Videos de la lista | Antes | Después | Baja |
|---|---|---|---|---|
| `/` | 2 | 13.13 MB | 10.20 MB | 22 % |
| `/brandcut/` | 6 | 34.18 MB | 13.71 MB | 60 % |

(El promo de 35 s está en las dos páginas, es el mismo archivo.)

## Prueba local (79-3), sin subir nada

Copia del sitio (`origin/main`, `9a2d2e9`) en `~/Documents/martinmake-sitio-liviano/` con los 7 videos cambiados por los livianos (mismo nombre). En Chrome, a 390×844, los 7 se cargan y avanzan (720×1280 los verticales, 1280×720 el muro y el teaser; duraciones iguales al original). En la copia, `/brandcut/` a 390 y a 1440 reproduce el promo, el muro y el reel de EventClick que no está en la lista, y a 1440 el muro y el promo; en la portada parten Pad Works y Wattai, pero el teaser de Showrunner y el promo no arrancaron en mi prueba automática (0×0), sin que se sepa si es la prueba (la carga perezosa de la portada con `file://`) o los archivos, porque los mismos archivos sí parten al cargarlos directamente (tabla de arriba). **Sin verificar:** la portada en un servidor real con los videos livianos.

Para comparar a ojo: `~/Documents/martinmake-videos-livianos/comparacion/` tiene, por video, una hoja con tres cuadros del original (arriba) y los mismos del liviano (abajo). Los vi en «El rey»: no se distinguen a ese tamaño; en el resto no los miré uno a uno.

## Lo que decide Martín

Reemplazar los 7 originales por estos en el repo (un commit aparte, sin cambiar nombres) o dejarlos. Nada se aplicó.
