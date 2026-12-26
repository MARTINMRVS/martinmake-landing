// Spanish texts of the home page (index.html).
//
// · English lives in index.html itself: it is what a visitor without JavaScript and a search engine read.
//   The ES / EN switch keeps the English original in memory and puts it back.
// · Each key of HOME_ES matches one attribute in index.html:
//     data-t="key" (text) · data-t-html="key" (text with <b>/<br>/<span>) · data-t-alt="key" ·
//     data-t-aria="key" · data-t-content="key" (<meta content>).
//   A key missing here stays in English.
// · JOURNEY (the four service windows) and COVERS (the photo station demo) hold both languages.
// · First visit: Spanish if the browser's first language is Spanish, English for anything else. After that,
//   the visitor's choice, remembered under 'mm-lang' and shared with /brandcut/.
//
// «Services» and «About» were already written in Spanish; there the English is the translation. In the rest,
// the Spanish is. Translations by Claude, to be reviewed by Martín.

const HOME_ES = {
  // <head>
  meta_title: 'Martin Make — Herramientas de IA, apps y películas de Martín Campos | Santiago, Chile',
  meta_description: 'Estudio de Martín Campos en Santiago de Chile: herramientas de IA, apps y películas. Elixir Creator, reels de Brandcut, plugins de audio Pad Works, Showrunner, Wattai y Lithic.',

  // Header
  nav_home: 'Martin Make, inicio',
  nav_menu: 'Abrir menú',
  nav_lang: 'Idioma / Language',
  nav_work: 'Trabajo',
  nav_services: 'Servicios',
  nav_about: 'Sobre mí',
  nav_contact: 'Contacto →',

  // Stickers
  rail: 'Accesos directos',
  st_elixir: 'Elixir Creator, la película',
  st_elixir_film: 'LA PELÍCULA →',
  st_made: '— HECHO POR —',
  st_email: 'Escribir un correo',

  // First screen
  intro_title: 'Herramientas de IA, apps y películas de Martín Campos',
  intro_sub: 'Estudio en Santiago de Chile. Diseñado y construido de punta a punta.',
  intro_contact: 'Contacto',
  intro_work: 'Ver el trabajo',
  card_elixir_alt: 'Primer plano de un rostro con un casco metálico gastado, de la película Elixir Creator',
  card_elixir: 'Una saga de ciencia ficción hecha con IA.',
  card_elixir_tag: 'Película · 2 partes',
  card_wattai_alt: 'Una mano apunta la cámara de un teléfono a un refrigerador en una cocina oscura',
  card_wattai: 'En App Store y Google Play.',
  card_wattai_tag: 'App de consumo · publicada',
  card_pw_alt: 'El plugin de audio GROWL como equipo físico, desarmado en sus capas',
  card_pw_tag: 'Software de audio · de punta a punta',
  card_bc_alt: 'Cuadro del video de Brandcut: un monitor de computador antiguo con humo saliendo',
  card_bc: 'En minutos, tienes un reel con tu marca.',
  card_bc_tag: 'Reels para tu marca',

  // Elixir
  ex_lede: 'En un mundo que le entregó su mente a las máquinas, un hombre lleva la única inteligencia que nunca se conectó.',
  ex_sub: 'Una saga de ciencia ficción hecha con IA. Idea original, guion, música y producción de Martín Campos.',
  ex_v1: 'Elixir Creator, parte 1, 2:50', ex_v2: 'Elixir Creator, parte 2, 1:59',
  ex_play1: 'Reproducir la parte 1, 2:50', ex_play2: 'Reproducir la parte 2, 1:59',
  ex_part1: 'Parte 1', ex_part2: 'Parte 2',
  ex_credit: 'Martin Make · 2026 · 2 partes',
  ex_more: 'Sobre la película y sus cuadros <span>→</span>',

  // Brandcut
  bc_title: 'Tu marca, en un reel<span class="dot">.</span>',
  bc_lede: 'Pega tu página web o tu logo. En minutos, tienes un reel con tu marca.',
  bc_cta: 'Pide tu reel gratis <span class="arrow">→</span>',
  bc_video: 'Video de presentación de Brandcut, 35 segundos',

  // Pad Works
  pw_eyebrow: '<i>01</i> Software de audio · de punta a punta',
  pw_lede: 'Una empresa de plugins, construida desde la idea hasta el pago.',
  pw_alt: 'El plugin GROWL como equipo físico, desarmado en sus capas',
  pw_5k: 'Interfaz y experiencia', pw_5: 'El plugin que tocas',
  pw_4: 'El motor que diseña el sonido',
  pw_3k: 'Agentes orquestados', pw_3: 'Idea → especificación → construcción',
  pw_2k: 'Pruebas automáticas', pw_2: 'pluginval · pruebas de nulo · prueba de oído',
  pw_1k: 'Lanzamiento', pw_1: 'Instalador, licencias, padworks.io',
  pw_video: 'Interfaz de los plugins de Pad Works, video sin sonido',
  pw_repeat_alt: 'Interfaz del plugin REPEAT', pw_growl_alt: 'Interfaz del plugin GROWL',
  pw_repeat: 'REPEAT · stutter y freeze', pw_growl: 'GROWL · fuzz de bajo y filtro de envolvente',
  pw_pay: 'Pagos', pw_pay_d: 'Compra y claves de licencia con Lemon Squeezy',
  pw_web_d: 'padworks.io, diseñado y publicado por nosotros',
  pw_formats: 'Formatos',

  // Wattai
  wt_eyebrow: '<i>02</i> App de consumo · publicada',
  wt_lede: 'Apunta tu teléfono a cualquier electrodoméstico. Sabe cuánto cuesta de verdad.',
  wt_alt: 'Un teléfono escanea un refrigerador con Wattai',
  wt_video: 'La app Wattai, video sin sonido',
  wt_body: 'La cámara reconoce el electrodoméstico, la app convierte las tarifas reales de Chile en un costo mensual y cada espacio de tu casa tiene su propio número. En App Store y Google Play.',

  // Showrunner
  sr_eyebrow: '<i>03</i> Editor de video con IA',
  sr_lede: 'El editor detrás de Elixir y Brandcut. Hecho para aprender cómo se hace cine con IA.',
  sr_video: 'Demo de Showrunner Editor, 24 segundos',
  sr_tour_video: 'Elixir en Showrunner Editor, demo recreada, 1:29',
  sr_tour: 'Elixir en Showrunner Editor · Demo recreada · 1:29',
  sr_1: 'Edición inteligente', sr_1d: 'Una línea de tiempo que entiende planos, tomas y ritmo.',
  sr_2: 'Modelos integrados', sr_2d: 'Las herramientas de generación, conectadas directo a la edición.',
  sr_3: 'Storyboard y libro de marca', sr_3d: 'Del primer cuadro a un mundo consistente.',
  sr_4: 'Presentaciones', sr_4d: 'El mismo motor mueve shows en vivo en pantallas LED.',

  // Lithic
  lt_eyebrow: '<i>04</i> IA para arqueología',
  lt_lede: 'Piedra, metal y cerámica, clasificadas y documentadas con IA.',
  lt_body: 'Un laboratorio digital para arqueólogos y consultoras: clasificación, documentación y catálogo de hallazgos líticos, metálicos y cerámicos, con las notas de terreno junto a cada pieza.',
  lt_cta: 'Visitar Lithic <span class="arrow">→</span>',

  // EventClick
  ec_eyebrow: '<i>05</i> Trabajo para cliente · marketplace',
  ec_lede: 'Un marketplace de eventos para Chile. Concepto, producto y el paso a una nueva plataforma web.',
  ec_1_alt: 'Pantalla de inicio de EventClick', ec_2_alt: 'Categorías de EventClick',

  // Live photo station
  ph_eyebrow: "<i>Clientes</i> Servicio en vivo · hecho para Fashion's Park",
  ph_lede: 'Del obturador a una portada de revista impresa, en segundos, en el evento.',
  ph_1: 'Disparo', ph_1d: 'La cámara va conectada por cable a la estación.',
  ph_1_alt: 'Una fotógrafa con la cámara conectada por cable retrata a una mujer tras bambalinas en un desfile',
  ph_2: 'Elegir juntos', ph_2d: 'El teléfono es el control: quien fotografía y quien posa eligen la toma.',
  ph_2_alt: 'Una fotógrafa le muestra a una invitada la toma en un teléfono conectado a su cámara',
  ph_3: 'Color y marco', ph_3d: 'Color ajustado al lugar, marco de portada según la ocasión.',
  ph_3_alt: 'Una mujer con un vestido gris drapeado camina por la pasarela, con el público sentado a la izquierda',
  ph_4: 'En pantalla', ph_4d: 'La portada aparece con un QR y un código de impresión.',
  ph_4_alt: 'Invitados frente a una pantalla grande en un recinto de eventos',
  ph_5: 'Mesa de impresión', ph_5d: 'Dos o más operadores imprimen y entregan por código.',
  ph_5_alt: 'Dos operadores en una mesa con un computador y una impresora entregan una foto impresa a un invitado',
  ph_try: 'Pruébalo · elige la ocasión', ph_occ: 'Ocasión',
  ph_fashion: 'Desfile', ph_wedding: 'Matrimonio', ph_party: 'Fiesta', ph_concert: 'Concierto',
  ph_s1: 'Recibida', ph_s2: 'Enderezada', ph_s3: 'Corte vertical', ph_s4: 'Color corregido', ph_s5: 'Marco puesto', ph_s6: 'Subida · QR',
  ph_code: 'Código de impresión',
  ph_before: 'Antes', ph_after: 'Después',
  ph_before_alt: 'La foto antes del proceso', ph_after_alt: 'La foto con color y marco de portada',
  mag_edition: 'EDICIÓN Nº 01', mag_live: 'Fotografía en vivo', mag_date: 'ESTA NOCHE',
  ph_cta: 'Reserva la estación para tu evento <span class="arrow">→</span>',

  // How I work
  how_k: 'Cómo trabajo',
  how_word: 'Sistemas<span class="dot">.</span>',
  how_lede: 'Una persona, la producción de un estudio. Todos los productos pasan por el mismo sistema: un orquestador que planifica, un agente que construye en la terminal y controles que nada se salta.',

  // Services (original Spanish)
  sv_label: '● Servicios · abierto a proyectos',
  sv_title: '¿Tienes una idea?<br><span class="accent">La hacemos realidad.</span>',
  sv_lead: 'Analizamos tu idea, diseñamos cada componente y construimos un producto con <b>identidad clara</b> y <b>consistencia real</b>. Desde la marca hasta el código. Sin templates, sin atajos — solo craft.',
  sv_1: 'Diseño de marca', sv_1n: '01 · MARCA', sv_1a: 'Ver journey: Diseño de marca',
  sv_1d: 'Identidad visual, logo, paleta, tipografía, brand kit completo y sistema escalable.',
  sv_2: 'Diseño web', sv_2n: '02 · WEB', sv_2a: 'Ver journey: Diseño web',
  sv_2d: 'Landings, portafolios y sitios de producto. Diseño premium, hecho a medida — no templates.',
  sv_3: 'Web apps', sv_3n: '03 · APPS', sv_3a: 'Ver journey: Web apps',
  sv_3d: 'Aplicaciones web funcionales: dashboards, herramientas internas, plataformas SaaS.',
  sv_4: 'Apps móviles & software', sv_4n: '04 · MÓVIL', sv_4a: 'Ver journey: Apps móviles',
  sv_4d: 'iOS, Android, desktop. Del concepto al App Store, end-to-end.',
  sv_social: '<b>Contenido para redes:</b> tu mes de reels y posts, listo para publicar. <a href="brandcut/">Conoce Brandcut <span class="arrow">→</span></a>',
  sv_ask: 'Conversemos.',

  // About (original Spanish)
  ab_title: 'Hecho por <span class="accent">Martín.</span>',
  ab_bio: 'Desarrollador independiente desde <b>Santiago, Chile</b>. Diseño, construyo y publico apps que resuelven problemas reales. <b>Músico, vibecoder, maker</b> — craft over hype.',

  // Service window
  jm_close: 'Cerrar',
  jm_philosophy: 'Craft, no templates. <em>Personas, no usuarios.</em> Productos, no proyectos.',
  jm_cta: 'Conversemos <span class="arrow">→</span> hola@martinmake.com'
};

const JOURNEY = {
  es: {
    brand: { num: '01 · MARCA', title: 'Diseño de marca', steps: [
      { icon: 'listen', kw: 'DESCUBRIR', t: 'Escuchamos tu idea', d: 'Entendemos tu problema, tu audiencia y tu visión. Brainstorming juntos — tu negocio + nuestra experiencia.' },
      { icon: 'design', kw: 'DISEÑAR', t: 'Diseñamos el sistema', d: 'Paleta, tipografía, logo, sistema visual completo. Cada decisión con propósito — nada genérico.' },
      { icon: 'build', kw: 'CONSTRUIR', t: 'Construimos juntos', d: 'Iteración con feedback constante. Ves el progreso en cada etapa — no hay sorpresas al final.' },
      { icon: 'launch', kw: 'LANZAR', t: 'Brand kit, todo tuyo', d: 'Brand kit exportable con todos los archivos editables. Tu marca, tu independencia.' }
    ] },
    web: { num: '02 · WEB', title: 'Diseño web', steps: [
      { icon: 'listen', kw: 'DESCUBRIR', t: 'Escuchamos tu idea', d: 'Definimos objetivos, audiencia y mensaje. Tu visión + nuestra experiencia construyendo en la web.' },
      { icon: 'design', kw: 'DISEÑAR', t: 'Diseñamos la solución', d: 'Wireframes, diseño responsivo, SEO desde el día uno. Premium, hecho a medida — sin templates.' },
      { icon: 'build', kw: 'CONSTRUIR', t: 'Construimos juntos', d: 'Desarrollo iterativo, feedback constante. Tú decides, nosotros ejecutamos.' },
      { icon: 'launch', kw: 'LANZAR', t: 'Sitio live, todo tuyo', d: 'Sitio live, dominio configurado, código entregado. Listo para crecer.' }
    ] },
    apps: { num: '03 · APPS', title: 'Web apps', steps: [
      { icon: 'listen', kw: 'DESCUBRIR', t: 'Escuchamos tu idea', d: 'Mapeamos flujos, casos de uso y problemas reales de quienes la van a usar todos los días.' },
      { icon: 'design', kw: 'DISEÑAR', t: 'Diseñamos la solución', d: 'Prototipos interactivos, flujos de usuario, arquitectura. La UX se prueba antes de codear.' },
      { icon: 'build', kw: 'CONSTRUIR', t: 'Construimos juntos', d: 'Desarrollo iterativo con releases tempranos. Pruebas features mientras construimos.' },
      { icon: 'launch', kw: 'LANZAR', t: 'Tu plataforma, tu equipo', d: 'Dashboard, hosting, documentación para tu equipo. Sin ataduras, lista para escalar.' }
    ] },
    mobile: { num: '04 · MÓVIL', title: 'Apps móviles & software', steps: [
      { icon: 'listen', kw: 'DESCUBRIR', t: 'Escuchamos tu idea', d: 'Entendemos a tu usuario móvil — contexto, fricciones, momentos clave. Tu idea en términos de gente real.' },
      { icon: 'design', kw: 'DISEÑAR', t: 'Diseñamos nativo', d: 'Diseño nativo iOS y Android, prototipo en tu teléfono desde el día uno. Se siente real, no maqueta.' },
      { icon: 'build', kw: 'CONSTRUIR', t: 'Construimos juntos', d: 'Builds frecuentes en tu device, feedback continuo. Cada release es probable, no perfecta — perfectible.' },
      { icon: 'launch', kw: 'LANZAR', t: 'App Store, todo tuyo', d: 'Publicación en App Store y Google Play, actualizaciones incluidas. Tu app, tus métricas.' }
    ] }
  },
  en: {
    brand: { num: '01 · BRAND', title: 'Brand design', steps: [
      { icon: 'listen', kw: 'DISCOVERY', t: 'We listen to your idea', d: 'We learn your problem, your audience and your vision. We brainstorm together: your business + our experience.' },
      { icon: 'design', kw: 'DESIGN', t: 'We design the system', d: 'Palette, typography, logo, a complete visual system. Every decision has a purpose. Nothing generic.' },
      { icon: 'build', kw: 'BUILD', t: 'We build it together', d: 'Iteration with constant feedback. You see progress at every stage, so there are no surprises at the end.' },
      { icon: 'launch', kw: 'LAUNCH', t: 'A brand kit, all yours', d: 'An exportable brand kit with every editable file. Your brand, your independence.' }
    ] },
    web: { num: '02 · WEB', title: 'Web design', steps: [
      { icon: 'listen', kw: 'DISCOVERY', t: 'We listen to your idea', d: 'We define goals, audience and message. Your vision + our experience building on the web.' },
      { icon: 'design', kw: 'DESIGN', t: 'We design the solution', d: 'Wireframes, responsive design, SEO from day one. Premium and made to measure, no templates.' },
      { icon: 'build', kw: 'BUILD', t: 'We build it together', d: 'Iterative development, constant feedback. You decide, we execute.' },
      { icon: 'launch', kw: 'LAUNCH', t: 'A live site, all yours', d: 'Site live, domain set up, code handed over. Ready to grow.' }
    ] },
    apps: { num: '03 · APPS', title: 'Web apps', steps: [
      { icon: 'listen', kw: 'DISCOVERY', t: 'We listen to your idea', d: 'We map flows, use cases and the real problems of the people who will use it every day.' },
      { icon: 'design', kw: 'DESIGN', t: 'We design the solution', d: 'Interactive prototypes, user flows, architecture. The UX is tested before any code.' },
      { icon: 'build', kw: 'BUILD', t: 'We build it together', d: 'Iterative development with early releases. You try features while we build.' },
      { icon: 'launch', kw: 'LAUNCH', t: 'Your platform, your team', d: 'Dashboard, hosting, documentation for your team. No strings attached, ready to scale.' }
    ] },
    mobile: { num: '04 · MOBILE', title: 'Mobile apps & software', steps: [
      { icon: 'listen', kw: 'DISCOVERY', t: 'We listen to your idea', d: 'We learn about your mobile user: context, friction, key moments. Your idea in terms of real people.' },
      { icon: 'design', kw: 'DESIGN', t: 'We design native', d: 'Native iOS and Android design, a prototype on your phone from day one. It feels real, not like a mockup.' },
      { icon: 'build', kw: 'BUILD', t: 'We build it together', d: 'Frequent builds on your device, continuous feedback. Every release can be tested: not perfect, perfectible.' },
      { icon: 'launch', kw: 'LAUNCH', t: 'App Store, all yours', d: 'Release on the App Store and Google Play, updates included. Your app, your metrics.' }
    ] }
  }
};

const COVERS = {
  en: {
    fashion: { k1: 'COVER', l1: 'THE NIGHT IS YOURS', k2: 'EXCLUSIVE', l2: 'YOUR BEST ANGLE', tag: 'RUNWAY EDITION' },
    wedding: { k1: 'TODAY', l1: 'ALWAYS, FOREVER', k2: 'THE STORY', l2: 'SAY YES', tag: 'WEDDING EDITION' },
    party: { k1: 'HEADLINE', l1: 'BEST NIGHT EVER', k2: 'TRENDING', l2: 'SHINE LIVE', tag: 'PARTY EDITION' },
    concert: { k1: 'LIVE', l1: 'FRONT ROW', k2: 'ON STAGE', l2: 'LOUDER', tag: 'TOUR EDITION' }
  },
  es: {
    fashion: { k1: 'PORTADA', l1: 'LA NOCHE ES TUYA', k2: 'EXCLUSIVO', l2: 'TU MEJOR ÁNGULO', tag: 'EDICIÓN PASARELA' },
    wedding: { k1: 'HOY', l1: 'PARA SIEMPRE', k2: 'LA HISTORIA', l2: 'DI QUE SÍ', tag: 'EDICIÓN MATRIMONIO' },
    party: { k1: 'TITULAR', l1: 'LA MEJOR NOCHE', k2: 'TENDENCIA', l2: 'BRILLA EN VIVO', tag: 'EDICIÓN FIESTA' },
    concert: { k1: 'EN VIVO', l1: 'PRIMERA FILA', k2: 'EN ESCENA', l2: 'MÁS FUERTE', tag: 'EDICIÓN GIRA' }
  }
};
