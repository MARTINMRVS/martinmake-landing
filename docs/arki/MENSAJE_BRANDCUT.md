# Mensaje de Brandcut · un solo texto para el botón · 23-12-2026 (orden 62-3)

Rama `docs/mensaje-brandcut`, desde `origin/main` (`6fc1de80`). **Solo propuesta: no se aplicó ningún cambio** a `index.html`, `brandcut/index.html` ni `brandcut/texts.js`. Números de línea: los de `origin/main` a esta fecha.

## 1. El choque, en una frase

La portada invita con **«Get your free reel»**; `/brandcut/` invita con **«Request your invitation»** y dice que «no es una app abierta». Las dos cosas son ciertas a la vez en `/brandcut/` (el primer reel es gratis, y se pide por invitación), pero ninguna de las dos páginas dice las dos.

## 2. Qué promete hoy cada página

| Página | Lo que promete | Lo que NO dice |
|---|---|---|
| **Portada** (`index.html`) | Un reel **gratis** («Get your free reel»), pegando tu web o tu logo, **en minutos**. Sin límite, sin condición. | Que es por invitación, que es uno por marca, que depende de que Martín lo tenga encendido, ni que existen planes de pago. |
| **/brandcut/** (`texts.js`) | Arriba, igual que la portada: pegas tu web o logo y **en minutos** tienes un reel. Más abajo corrige: «funciona por invitación», «no es una app abierta», «funciona solo mientras Martín lo tiene encendido». Precios: **Reel de regalo, gratis, uno por marca**; Plan Semanal CLP 89.990 al mes; Plan Diario CLP 159.990 al mes; Brandcut Basic CLP 19.990 al mes. | Nada de lo anterior en el botón de arriba, que dice «Request your invitation» sin mencionar que el primer reel es gratis. |
| **llms.txt / metadatos** | «Paste your website or your logo and get a reel with your brand» (`llms.txt:12`, `texts.js:24,26,264,266`): promesa inmediata, sin invitación. | La invitación. |

Resultado: quien llega desde la portada espera «pegar y recibir»; quien llega a `/brandcut/` lee «pegar y recibir» en el titular y «por invitación» en el botón y en la sección 4.

## 3. Cada aparición, con archivo y línea

**Botón / llamada a la acción**

| Archivo:línea | Texto hoy | Qué dice del acceso |
|---|---|---|
| `index.html:1307` | «Get your free reel →» | gratis, inmediato |
| `brandcut/texts.js:39` | `hero_button`: «Request your invitation» | invitación |
| `brandcut/texts.js:279` | `hero_button` (ES): «Pide tu invitación» | invitación |
| `brandcut/texts.js:242` | `try_button`: «Request your invitation» (botón principal de la sección 4, cuando no hay WhatsApp) | invitación |
| `brandcut/texts.js:482` | `try_button` (ES): «Pide tu invitación» | invitación |
| `brandcut/texts.js:244` | `try_button_wa`: «Talk to us on WhatsApp» (es el que se ve hoy, porque hay número de WhatsApp) | canal, no promesa |
| `brandcut/texts.js:484` | `try_button_wa` (ES): «Escríbenos por WhatsApp» | canal, no promesa |
| `brandcut/index.html:566` | botón del héroe (`data-contact-hero`, lleva `hero_button`) | invitación |
| `brandcut/index.html:989` | botón de la sección 4 (`data-contact-main`, lleva `try_button` / `try_button_wa`) | invitación o WhatsApp |

**Texto de apoyo que explica el acceso**

| Archivo:línea | Texto | |
|---|---|---|
| `brandcut/texts.js:218-221` (ES `458-461`) | «Brandcut works by invitation.» · «Tell us about your brand and we will write back with your invitation.» · «By invitation» · «It is not an open app. Each brand gets its own invitation, by email.» | por invitación |
| `brandcut/texts.js:223` (ES `463`) | «It runs only while Martin has it on.» | depende de Martín |
| `brandcut/texts.js:225` (ES `465`) | «Send your website or logo, and what the reel is for.» | cómo se pide |
| `brandcut/texts.js:230-231` (ES `470-471`) | «Gift reel · Free · One per brand» · «One reel for your brand, on us.» | **gratis, uno por marca** |
| `brandcut/texts.js:247, 251` (ES `487, 491`) | asunto y cuerpo del correo: «Brandcut invitation», «I would like an invitation to Brandcut.» | invitación |
| `brandcut/texts.js:232` | mensaje de WhatsApp: «Hola, quiero mi reel de regalo de Brandcut» | regalo |

**Promesa inmediata («pega y recibe», sin invitación)**

| Archivo:línea | Texto |
|---|---|
| `index.html:1306` | «Paste your website or your logo. In minutes, you get a reel with your brand.» |
| `brandcut/texts.js:38` (ES `278`) | `hero_lede`: igual |
| `brandcut/texts.js:24, 26` (ES `264, 266`) | meta descripción y `og:description` |
| `llms.txt:12` | «paste your website or your logo and get a reel with your brand.» |

## 4. Propuesta: un solo texto

> **EN: «Request your free reel»  ·  ES: «Pide tu reel gratis»**

Se usa igual en la portada y en `/brandcut/` (el botón del héroe y el de la sección 4).

Por qué esas palabras, solo con lo que ya promete el sitio:

- **«free / gratis»**: es verdad para el primer reel (`texts.js:230-231`: gratis, uno por marca). Es lo que ya promete la portada, así que no se quita nada a quien llega de allí.
- **«Request / Pide»**: es verdad para el acceso (`texts.js:218-221, 223`): se pide, y Martín responde con la invitación. Es lo que ya dice `/brandcut/`, pero sin la palabra «invitación» en el botón, para que no contradiga el «gratis» de la portada (no hay dato de cómo reacciona el visitante; es una decisión de redacción).
- **No promete «en minutos» ni «pega y recibe»**: esa frase queda fuera del botón (ver el punto siguiente).

Línea de apoyo, debajo del botón de la portada (opcional, con palabras del sitio): **«One per brand, by invitation.» / «Uno por marca, por invitación.»** (`price_gift_per` y `inv1_title`).

Dos decisiones que quedan para Martín, sin aplicar:

1. **El botón de WhatsApp** (`texts.js:244`, «Talk to us on WhatsApp», que es el que se ve hoy en la sección 4) es un canal, no una promesa; puede quedarse tal cual o pasar a «Request your free reel on WhatsApp».
2. **La frase «Paste your website or your logo. In minutes, you get a reel with your brand.»** (portada y `/brandcut/`) choca con «no es una app abierta» y «solo mientras Martín lo tiene encendido». No es parte del botón, pero es la otra mitad del mismo choque. Si Martín la quiere alinear, el sitio ya tiene una frase que dice cómo se pide: «Send your website or logo, and what the reel is for.» (`texts.js:225`). No se propone texto nuevo.

## 5. Dónde habría que cambiar (cuando Martín diga que sí)

Solo estas líneas, y en una rama aparte con capturas y la prueba `tools/prueba_sitio.py`:

`index.html:1307` · `brandcut/texts.js:39, 242, 279, 482` (y, si se decide, `244, 484`).
