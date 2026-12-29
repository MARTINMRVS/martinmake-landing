ORDEN 164 · LANDING · UNA SOLA VERSIÓN DE MARTINMAKE.COM PARA APROBAR
SUBIDAS: al terminar todo, una vez cada una y solas: «git push origin ensayo/web-164» y «git push origin estado».
ESTADO: ESPERA EL SÍ DE MARTÍN, escrito en la ventana de la landing. LIVIANA.
PERMISOS: comandos simples, de a uno, parado en la carpeta correcta. Sin «cd … &&», sin «git -C», sin tuberías en los push. Si algo pide permiso, no esperes: anótalo SALTADO con el motivo y sigue.
LÍMITES: main se publica solo, así que no se toca. Sin merge a main, sin abrir PR, sin gasto, sin borrar, sin escribir en «Nuevo vol». El repo es PÚBLICO: no subas portada-orden, showrunner-page, videos sin publicar, productos sin anunciar ni datos de clientes.
PARA QUÉ: hay varios arreglos chicos aprobables en ramas sueltas, hechos sobre versiones viejas de la web. Martín necesita ver uno solo.
BASE: origin/main 11e5baa. Copia de trabajo aparte.

164-1 QUÉ SIGUE SUELTO. Compara con main de hoy: feat/balanze-enlace, fix/whatsapp-ingles, feat/contraste-2, fix/auditoria-sitio, fix/accesibilidad, seo/contacto-directo, el PR 1 (claude/project-thread-nyajpg) y el PR 2. Por rama: ya publicado, sirve todavía, quedó viejo o depende de una decisión de Martín. Compara contenido, no solo commits: hubo squash y una vuelta atrás de la portada.
  Cierre: tabla con una línea por rama y su prueba (archivo y qué texto o regla está o falta).
164-2 LA VERSIÓN JUNTA. Rama ensayo/web-164 desde main, un commit por arreglo para poder sacar cualquiera. Entran solo:
  a) el enlace a BALANZE (feat/balanze-enlace);
  b) lo que en 164-1 dé «sirve todavía» de contraste, accesibilidad y WhatsApp en inglés;
  c) un título principal (h1) en la portada, que hoy no tiene: el titular que ya se ve pasa a ser h1 sin cambiar texto ni aspecto.
  NO entran: la portada bilingüe (Martín la devolvió), textos nuevos, «About», el titular B ni videos: esperan su decisión.
  Cierre: «git diff --stat» contra main solo con esos cambios; un h1 exacto en portada, brandcut y elixir.
164-3 LO QUE SE COMPARTE Y SE BUSCA. En las cuatro páginas: título, descripción, imagen para compartir (que exista y pese menos de 1 MB), dirección canónica, sitemap.xml, robots.txt y llms.txt coherentes entre sí y con lo publicado. Corrige en la rama solo lo objetivamente roto; lo que cambie un texto visible va como propuesta.
  Cierre: tabla página por página.
164-4 PRUEBA. «tools/prueba_sitio.py» sobre la rama con servidor local, y enlaces internos y externos con curl, solo leyendo, sin comprar ni llenar formularios. Compara contra main: una falla que ya estaba se informa como vieja.
164-5 VERLO, SOLO SI EL MAC ESTÁ TRANQUILO (carga bajo 4 y nadie con PESADO EN CURSO). Chrome sin ventana, uno a la vez, antes y después de la portada a 390 y 1440, en ~/Documents/web-164/index.html. TINT, DREAM y Showrunner tienen el turno: revisa cada 20 minutos hasta las 09:30 y, si no hay hueco, SALTADA.

ACEPTACIÓN: 164-1 a 164-4 cerradas; la rama se puede mezclar sin choques con main; main sigue en 11e5baa o en lo que Martín haya mezclado.
CIERRE: en docs/ESTADO.md «164 LANDING: CERRADA · hora», las tablas y PARA MARTÍN en 3 líneas: qué cambia en la web, dónde verla y qué ramas y PR se podrían cerrar. Mezclar publica: lo decide él.
