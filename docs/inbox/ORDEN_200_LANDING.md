# ORDEN 200 · MM LANDING · REVISAR LOS DOS VIDEOS NUEVOS DE SHOWRUNNER ANTES DE PUBLICARLOS
SUBIDA: git push origin docs/revision-200
ESTADO: ESPERA EL SÍ DE MARTÍN para esta orden, escrito en la ventana MM LANDING. Nadie lo escribe por él.
CUÁNDO: ya. LIVIANA. Corre junto a la fila de Pad Works.
PERMISOS: comandos simples, de a uno, parado en la carpeta correcta. Sin «cd … &&», sin «git -C», sin tuberías en el push. Lo que pida permiso se anota SALTADO y se sigue.
LÍMITES: sin main, sin merge, sin PR, sin publicar, sin corregir, sin Chrome, sin convertir video, sin instalar, sin borrar, sin gasto, sin leer llaves. Nada en «Nuevo vol». El repo es PÚBLICO: se sube solo el informe, sin capturas y sin escribir nombres de clientes; si aparece uno, di «un cliente», el video y el segundo.
CÓDIGO: PR 13, claude/project-thread-ml2wzt, fbd0429cf790dd8a5a2f860866826578f9ab834a, contra origin/main 9964110. Si la rama avanzó, usa la punta nueva y anótala. No la toques: es de la nube.
POR QUÉ: mezclar ese PR publica martinmake.com, con cuatro videos que muestran Showrunner por dentro. Hace falta alguien que no los hizo.

200-1 NADA PRIVADO EN LA IMAGEN. De cada uno de los cuatro videos (editor y show, en inglés y español) saca con ffmpeg un cuadro cada 2 segundos, a 960 de ancho, «nice -n 10», de a uno, en ~/Documents/revision-200/, y MÍRALOS TODOS, también los cuatro pósters. Busca nombres o logos de clientes, correos, rutas del Mac, nombres de proyectos ajenos, llaves, frases de un trabajo real o avisos de error en pantalla. Cualquiera es ALTO. Si ffmpeg no está, SALTADO: no lo instales.
200-2 LO QUE DICE EL TEXTO ES LO QUE SE VE. Títulos, textos de los videos, duración y descripciones: que nada prometa algo que no se ve, que «Simulated venue» y «Sala simulada» estén donde la sala es dibujada, y sin faltas en los dos idiomas.
200-3 LAS PÁGINAS NUEVAS. En watch/ y ver/, showrunner-funciones y showrunner-en-vivo: título, descripción, imagen de 1200 × 630 y dirección propias; la página en español usa el video en español y la inglesa el inglés; se enlazan entre sí; todo archivo que nombran existe.
200-4 LO DE ANTES SIGUE. tools/prueba_sitio.py en verde; ningún video publicado se perdió ni cambió de dirección; el sitemap trae las páginas nuevas; cuánto pesa de más la portada y si los videos nuevos esperan al botón de reproducir.
ACEPTACIÓN: cada punto con OK o hallazgo (ALTO, MEDIO, BAJO), con archivo y línea, o video y segundo; cuántos cuadros miraste; y un sí o un no a «¿se puede publicar?».
INFORME: docs/REVISION_200.md en docs/revision-200, salida desde main, solo con ese archivo. Esa rama nunca se mezcla: quedaría publicada.
CIERRE: PARA MARTÍN en 3 líneas, arriba del informe. Local = origin. «200 LANDING: CERRADA · hora» en la rama estado, solo en local.
