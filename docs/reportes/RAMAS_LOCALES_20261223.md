# Ramas locales `portada-orden` y `showrunner-page` frente a `main` · 23-12-2026 (orden 62-5)

Solo lectura: no se movió, borró ni subió ninguna de las dos ramas. Comparadas con `origin/main` (`6fc1de80`) con `git cherry`, `git diff` y `git log`. Ambas salen del mismo punto, `abbdef5`, y `main` ya avanzó 7 commits desde allí.

## ¿El repo es público?

**Sí.** `MARTINMRVS/martinmake-landing` responde a la API de GitHub sin credenciales (`private: false`, HTTP 200). Si se subieran estas ramas, **cualquiera podría leerlas**: llevan textos «en revisión» y rutas de material interno (`brandcut-material`). El número de WhatsApp que figura en sus commits (`3e95d21`) **ya está publicado en `main`** (`brandcut/texts.js:18`), así que no es un motivo nuevo; el motivo para no subirlas es que son versiones viejas que se prestarían a confusión.

## Resumen en una frase por rama

- **`showrunner-page`**: **no trae nada que valga la pena publicar.** Es una versión más vieja de lo que `main` ya tiene.
- **`portada-orden`**: **trae una cosa que no está publicada y es valiosa: la portada en español e inglés con interruptor ES / EN.** El resto es viejo.

## `showrunner-page` (28 commits propios, 3 equivalentes a `main`; 7 atrás)

Diferencia de árbol contra `main`: 6 archivos modificados, 2 agregados, 5 que `main` tiene y la rama no. Mirado archivo por archivo, **en todos `main` es la versión más nueva**:

| Archivo | Rama vs `main` | Qué pasa |
|---|---|---|
| `index.html`, `llms.txt`, `sitemap.xml` | título, descripción y `og:` anteriores («Indie App Studio»); sitemap sin Brandcut | `main` ya los actualizó (commit `292378b`, SEO) |
| `brandcut/index.html` | héroe con el video viejo (`promo_EN_musicaA_web.mp4`) y `<title>` vacío | `main` ya usa «Hero - brandcut» (`6fc1de8`) |
| `brandcut/texts.js` | **0 líneas de diferencia** | ya está entero en `main` |
| `elixir/index.html` | dice «editado en **Brandcut**» (el nombre mezclado) | `main` dice «Showrunner»; el nombre correcto es decisión de Martín |
| `hire/index.html` | página de contacto vieja | `main` la tiene como redirección noindex a `/#contact` |

Lo único que la rama tiene y `main` no: **`og-image.png`** (superado por `media/og-martinmake.jpg`, que usa hoy la portada) y **`showrunner/index.html`**, una redirección a `/brandcut/` para quien tenga el enlace viejo `/showrunner/`.

**Qué sí podría rescatarse (opcional, 1 archivo):** la redirección `showrunner/index.html`, si `martinmake.com/showrunner/` estuvo alguna vez enlazado fuera. En `origin/main` no existe la carpeta `showrunner/` (no se probó la URL en vivo).

**Riesgo de dejarla donde está:** solo el respaldo. Está únicamente en este Mac.

## `portada-orden` (18 commits propios, ninguno equivalente en `main`; 7 atrás)

Es la rama más antigua (9 y 10 de diciembre). La mayor parte son las primeras versiones de Brandcut, que `main` reemplazó: su `brandcut/index.html` tiene 553 líneas que `main` ya no tiene y le faltan los precios (`price_` aparece 0 veces) y todo lo hecho después. **Fusionarla entera sería un retroceso.**

Lo que trae y **no** está publicado (verificado en `main`):

| Qué | Dónde en la rama | En `main` |
|---|---|---|
| **Portada en español e inglés con interruptor ES / EN** (121 elementos `data-i18n`, la elección se recuerda en `localStorage` `mm-lang` y se comparte con `/brandcut/`) | `home-texts.js` (143 líneas, nuevo) + `index.html` (cerca de 526 líneas tocadas) | no existe (`home-texts.js` ausente, 0 `data-i18n`) |
| Contraste del botón no elegido del interruptor (`16af1cb`) | `index.html` | no existe |
| «**How it was made**» de Elixir: cuatro pasos con los fotogramas aprobados (`e046dcd`) | `index.html:1015, 1363-1368` | no existe |
| `/showrunner/` como redirección | `showrunner/index.html` | no existe |

Lo que **ya** está en `main` por otra vía y no hay que rescatar: el interruptor ES / EN de `/brandcut/` (`c441ce0`), el orden Elixir → Brandcut → Showrunner Editor (`c4353af`) y las imágenes para compartir.

**Qué haría falta para rescatar el interruptor de la portada:** sacar solo `home-texts.js` y las marcas `data-i18n` de `index.html` y aplicarlos sobre el `index.html` actual de `main` (ya cambió: contacto directo, SEO). No sirve un merge. El español está escrito por Claude y marcado «por revisar por Martín» en el propio archivo. **Esto conecta con la decisión de idioma de la portada** (ver `docs/arki/MAQUETA_IDIOMA.md`, rama `feat/maqueta-portada`): si Martín elige «base en inglés con interruptor», esta rama es el punto de partida.

## Qué recomiendo (sin hacerlo)

1. **No subirlas tal cual** (repo público; son versiones viejas con textos sin revisar).
2. Hacer un **respaldo fuera de este Mac** de las dos (por ejemplo, un `git bundle` en el disco externo cuando haya uno): hoy son la única copia.
3. Si Martín elige el interruptor ES / EN para la portada, rescatar de `portada-orden` solo `home-texts.js` y el bloque «How it was made», en una rama nueva desde `main`.
4. `showrunner-page` se puede dar por superada; guardar su respaldo y no tocarla más.
