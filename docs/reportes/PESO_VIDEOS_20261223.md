# Peso de videos · propuesta y una muestra · 23-12-2026

Rama `docs/peso-videos`, desde `origin/main` (`6fc1de80`). **No se reemplazó ningún video del sitio**; no se tocó `index.html` ni `/brandcut/`. Se comprimió **un solo** video de muestra y se dejó junto a este informe, en `docs/peso-videos/`, fuera de `media/`.

## 1. La muestra

Video elegido: `brandcut/media/tres_actitudes_martinmake_web.mp4`, el de peor relación peso / duración del sitio (7,89 MB para 10,3 s, 6,1 Mbps, 720×1280, 24 fps, sin pista de audio).

Comando:

```
ffmpeg -i tres_actitudes_martinmake_web.mp4 -c:v libx264 -preset slow -crf 27 \
  -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart muestra_tres_actitudes_crf27.mp4
```

| | Original | Muestra (CRF 27) |
|---|---|---|
| Archivo | `brandcut/media/tres_actitudes_martinmake_web.mp4` | `docs/peso-videos/muestra_tres_actitudes_crf27.mp4` |
| Peso | 7.888.882 bytes (7,89 MB) | **1.341.193 bytes (1,34 MB)**, −83 % |
| Bitrate de video | 6,1 Mbps | 1,04 Mbps |
| Medidas, duración | 720×1280, 10,29 s | 720×1280, 10,29 s (iguales) |
| Faststart (`moov` antes de `mdat`) | — | sí |
| VMAF contra el original | — | **90,0** |
| SSIM / PSNR contra el original | — | 0,953 / 41,5 dB |

Escala de referencia del VMAF (la métrica que usan los servicios de streaming): 93 o más, diferencia casi imposible de ver; 85–93, buena; menos de 80, se nota.

Otras dos pasadas de prueba sobre el mismo video (medidas, **no guardadas** en el repo):

| CRF | Peso | VMAF |
|---|---|---|
| 24 | 3,40 MB (−57 %) | 93,9 |
| **27 (la muestra)** | **1,34 MB (−83 %)** | **90,0** |
| 30 | 0,61 MB (−92 %) | 85,5 |

### Comparación a la vista

`docs/peso-videos/comparacion_cuadros.jpg`: arriba el original, abajo la muestra, en tres cuadros (1,5 s, 5 s y 8,5 s). A tamaño de pantalla (este video se muestra de ~170 a 360 px de ancho en `/brandcut/`) no hay diferencia que se vea; el logo final y el texto siguen nítidos. Martín debe mirar el archivo y decir si lo aprueba; ese es el criterio que falta.

## 2. Propuesta para los demás videos pesados

**Son estimaciones, no mediciones**: peso estimado = bitrate objetivo × duración. Solo la muestra anterior se comprimió de verdad. Criterio: pasar a 720×1280 los de 1080×1920 (se muestran como máximo a ~360 px de ancho; con pantalla de alta densidad, 720 px alcanzan) y apuntar a ~1,3 Mbps; mantener 1280×720 en los horizontales, que sí se ven a 806 px de ancho en escritorio, con ~1,8 Mbps.

| Video | Hoy | s | Peso hoy | Mbps hoy | Propuesta | Mbps objetivo | Peso estimado | Ahorro |
|---|---|---|---|---|---|---|---|---|
| `brandcut/media/tres_actitudes_martinmake_web.mp4` | 720×1280 | 10,3 | 7,89 MB | 6,1 | 720×1280 | **medido: 1,04** | **1,34 MB (medido)** | **−83 %** |
| `brandcut/media/el_rey_ES_web.mp4` | 1080×1920 | 14,0 | 7,35 MB | 4,2 | 720×1280 | 1,3 | ~2,3 MB | ~−69 % |
| `brandcut/media/padworks_el_tropiezo.mp4` | 1080×1920 | 14,7 | 7,31 MB | 4,0 | 720×1280 | 1,3 | ~2,4 MB | ~−67 % |
| `media/showrunner-teaser.mp4` (queda sin uso si se publica `video/showrunner-test3`) | 1280×720 | 10,0 | 5,61 MB | 4,5 | 1280×720 | 1,8 | ~2,2 MB | ~−60 % |
| `brandcut/media/reels/eventclick_2_lo_que_ves_web.mp4` | 1080×1920 | 14,0 | 4,79 MB | 2,7 | 720×1280 | 1,3 | ~2,3 MB | ~−53 % |
| `brandcut/media/reels/eventclick_1_pregunta_de_temporada_web.mp4` | 1080×1920 | 11,1 | 4,64 MB | 3,3 | 720×1280 | 1,3 | ~1,8 MB | ~−61 % |
| `brandcut/media/muro_1280x720.mp4` (fondo en tablet y escritorio) | 1280×720 | 10,0 | 3,59 MB | 2,9 | 1280×720 | 1,8 | ~2,2 MB | ~−37 % |
| `brandcut/media/promo/hero_brandcut_web.mp4` (el «Hero» de la portada) | 720×1280 | 35,5 | 8,16 MB | 1,8 | 720×1280 | 1,3 | ~5,8 MB | ~−29 % |

Suma de los 8: hoy 49,3 MB; con los pesos de la tabla, ~20,3 MB (unos 29 MB menos).

Notas:

- **Son los videos del problema 6 de la auditoría.** `elixir_compilado_web.mp4` y su respaldo mudo (1,0 Mbps) y `teaser_brandcut_web.mp4` (0,36 Mbps) ya son livianos; no se tocan.
- **La película de Elixir** (4:45, 80,8 MB, 2,27 Mbps, alojada en un bucket de terceros, fuera del repo): no se descargó ni se re-codificó. Una versión móvil de 720p a ~1,2 Mbps pesaría ~43 MB (285 s × 1,2 Mbps ÷ 8): decide Martín si quiere una copia propia.
- **Audio:** la muestra no tiene pista de audio (el original tampoco). Los videos con música (`el_rey_ES`, `hero_brandcut`, `padworks_el_tropiezo`, `showrunner-test3`) deben conservar su audio (AAC 96–128 kbps, unos 0,4–0,5 MB por cada 35 s); las estimaciones de arriba cuentan solo el video, así que hay que sumar eso.
- **Riesgo:** los videos con mucho grano o movimiento rápido sufren más con un bitrate bajo que esta muestra (oscura y con pocos cortes). Hay que comprimir y mirar cada uno antes de reemplazar.
- **El «Hero» de la portada** (`hero_brandcut_web.mp4`) ya está a 1,8 Mbps y se publicó hace 4 días; la ganancia es modesta (~−29 %). Es el último de la lista.

## 3. Cómo se aplicaría (cuando Martín diga que sí)

1. Martín aprueba (o rechaza) la muestra mirando `comparacion_cuadros.jpg` y el mp4.
2. Se comprime cada video con el mismo comando, nombre nuevo (`…_lite.mp4`, al lado del original) y se mide VMAF contra el original; se descarta lo que baje de 88.
3. Se cambia la ruta en el HTML en una rama aparte, con capturas antes y después y la prueba `tools/prueba_sitio.py`.
4. Los originales se quedan en el repo hasta que Martín diga otra cosa; nada se borra.
