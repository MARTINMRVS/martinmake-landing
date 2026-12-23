# Maqueta de la portada propuesta · 23-12-2026

Rama `feat/maqueta-portada` (desde `docs/propuesta-portada`). Página: **`maqueta-portada/index.html`**. **No está enlazada desde ningún lugar del sitio**, no está en `sitemap.xml`, tiene `noindex, nofollow` y lleva una franja visible «Maqueta de propuesta · no es el sitio publicado». No cambia `index.html` ni ninguna otra página. No se publicó nada.

Para verla en local desde la raíz del repo: `python3 -m http.server 8000` y abrir `http://localhost:8000/maqueta-portada/`.

## Qué muestra

Lo descrito en las secciones 3 y 4 de `PROPUESTA_PORTADA.md`:

1. **Primera pantalla:** `<h1>` «Martin Make», titular «AI tools, apps and films by Martín Campos.», subtítulo «Studio in Santiago, Chile. Designed and built end to end.», botones **Contact →** y **See the work ↓**.
2. **Tira de prueba de 4 tarjetas** (Elixir Creator, Wattai, Pad Works, Brandcut), cada una con una imagen y una frase que ya están en el sitio y un enlace a su sección actual.
3. **Orden propuesto del resto** como esquema (11 filas, con las que cambian de lugar marcadas con borde terracota).

Todo texto sale del sitio publicado (`<title>`, `llms.txt`, textos de cada sección). Las imágenes son las que ya están en el repo (`media/elixir-poster.jpg`, `media/wattai.webp`, `media/growl-3d.webp`, `brandcut/media/promo/hero_brandcut_poster.jpg`). Fuentes propias de `brandcut/fonts/` (sin Google). Las únicas frases nuevas son las de la franja de aviso y las notas del esquema (en español, para Martín).

## Medidas (Chrome headless, servidor local)

| Ancho | Desborde horizontal | Imágenes rotas | Peticiones fallidas | Tarjetas visibles sin scroll |
|---|---|---|---|---|
| 1440 × 900 | no (1440 = 1440) | 0 | 0 | **las 4 completas** (de 469 a 775 px) |
| 768 × 1024 | no (768 = 768) | 0 | 0 | **las 4 completas** (de 394 a 633 px) |
| 390 × 844 | no (390 = 390) | 0 | 0 | **las 4 completas** (de 383 a 751 px; en teléfono pasan a una lista de 4 filas con miniatura) |

**Cambio del 23-12 (orden 62-1):** a 390 px la tira ya no es una cuadrícula de 2 × 2 (la segunda fila quedaba cortada en el borde de la pantalla) sino una lista de 4 filas: miniatura de 84 px a la izquierda, nombre y frase a la derecha. Se ve entera sin scroll, con 93 px de margen sobre el borde inferior de una pantalla de 844 px. A 768 y 1440 px no cambia nada.

## Capturas

En `docs/arki/maqueta-capturas/`:

| | Primera pantalla | Página completa |
|---|---|---|
| 1440 | `maqueta_1440_primera_pantalla.jpg` | `maqueta_1440_completa.jpg` |
| 768 | `maqueta_768_primera_pantalla.jpg` | `maqueta_768_completa.jpg` |
| 390 | `maqueta_390_primera_pantalla.jpg` | `maqueta_390_completa.jpg` |

## Lo que la maqueta no resuelve (decide Martín)

- Idioma de la portada (Services y About siguen en español en el esquema; ver la propuesta, sección 5).
- Qué decir en la tarjeta de Brandcut sobre «gratis» o «por invitación»: la maqueta usa solo «In minutes, you get a reel with your brand.»
- Si el menú propuesto (Work · Brandcut · Services · About · Contact) es el que Martín quiere; en teléfono es un icono sin función.
- Las tarjetas enlazan a las secciones actuales (`../#padworks`, etc.); no hay versión final de cada sección.
