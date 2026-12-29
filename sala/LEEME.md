# /sala/ · sala de revisión por enlace

Página genérica para mostrarle piezas a un cliente y recibir su nota (1 a 5) y un comentario por pieza.
Este repositorio es público: aquí **no** van contenidos, nombres de clientes ni enlaces. Solo el código.

- Sin `config.js` la página responde «Este enlace no está disponible». Así queda hasta que Martín apruebe la base.
- Con `config.js` (`window.SALA = { api, anon }`) y un enlace `…/sala/#<clave>`, lee `manifest.json` y las piezas
  desde el almacenamiento, en la carpeta que lleva el nombre de la clave, y guarda las notas con dos funciones
  que piden esa clave (`sala_leer`, `sala_guardar`).
- No está en el mapa del sitio y lleva `noindex`. No enlazarla desde ninguna página.
- Las piezas se muestran en copia reducida con marca de agua, sin botón ni menú de descarga.
  Una grabación de pantalla no se puede impedir.
- `marca/` son las mismas imágenes públicas de `/brandcut/`.
