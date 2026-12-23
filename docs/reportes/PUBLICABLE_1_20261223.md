# Paquete «publicable 1» · sin cambio visible · 23-12-2026 (orden 70-1)

Rama `feat/publicable-1`, creada desde `origin/main` (`6fc1de80`). Reúne, con tres `git merge --no-ff` sin conflictos, las ramas `fix/auditoria-sitio` (`b1be9e2`), `fix/accesibilidad` (`cec8bd5`) y `chore/prueba-sitio` (`56baede`). **No se publicó nada**; `main` no se tocó.

## Qué trae (todo sin cambiar el diseño ni el mensaje)

- `alt` descriptivos en las 5 fotos de «Live photo station» y 10 copias livianas de imágenes (originales intactos).
- `lang="en"` en la página, `lang="es"` en Services y About; nombre accesible en 6 videos; muros decorativos ocultos al lector de pantalla; sin desplazamiento suave si la persona pidió menos movimiento.
- `tools/prueba_sitio.py`: falla si hay enlace interno roto, video que no existe o página sin título.
- Informes: `AUDITORIA_SITIO_20261223.md` y `ACCESIBILIDAD_20261223.md`.

## Cierre 1 · prueba del sitio

`python3 tools/prueba_sitio.py` sobre esta rama → `OK: sin enlaces internos rotos, sin videos faltantes, todas las páginas con título`, **salida 0**.

## Cierre 2 · capturas a 390, 768 y 1440 contra `main`

Chrome (control remoto), mismo equipo, caché apagada, recorrido completo de la página por tramos del alto de la ventana (390×844, 768×1024, 1440×900), videos en pausa y animaciones congeladas. Comparación tramo a tramo con SSIM (1,0000 = idéntico).

| Página | Ancho | Tramos | SSIM mínimo | SSIM promedio |
|---|---|---|---|---|
| Portada | 390 | 18 | 0,6285 | 0,9787 |
| Portada | 768 | 16 | 0,9750 | 0,9977 |
| Portada | 1440 | 16 | 0,8854 | 0,9902 |
| /brandcut/ | 390 | 14 | 0,8787 | 0,9870 |
| /brandcut/ | 768 | 13 | 0,8526 | 0,9792 |
| /brandcut/ | 1440 | 14 | 0,7763 | 0,9643 |
| /elixir/ | 390 · 768 · 1440 | 4 · 3 · 4 | 1,0000 | 1,0000 |

Los tramos con SSIM bajo se miraron uno por uno: la diferencia es el **cuadro de video** que estaba cargado en un lado y negro en el otro (la portada, tramo 6 a 390 px: tarjeta de Pad Works) o el muro animado de `/brandcut/` en otro instante. Texto, medidas y posición de todo coinciden. Referencia de ruido: `main` contra `main` en `/brandcut/` a 1440 da 0,994 en pantalla fija y 0,78 en página entera sin congelar. Las fotos nuevas (WebP más chicas) se ven iguales a simple vista; SSIM entre antes y después de las imágenes: 0,97–0,998 (informe de auditoría).

Límite: no se probó en Safari ni en iPhone real, y el Chrome de prueba se midió en inglés.

Capturas, `main` a la izquierda y el paquete a la derecha, primera pantalla de cada página: `docs/reportes/capturas-publicable-1/`.
