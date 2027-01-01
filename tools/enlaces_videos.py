#!/usr/bin/env python3
"""Un enlace propio por video, para compartirlo solo.

Cada video de VIDEOS queda en dos páginas con la vista previa (portada y título) escrita en el HTML,
que es lo que leen WhatsApp, el correo y las redes:
    español  martinmake.com/ver/<nombre>/
    inglés   martinmake.com/watch/<nombre>/
más una lista de todos en /ver/ y /watch/, y su propio mapa para buscadores, sitemap-videos.xml.

Para sumar, cambiar o sacar un video: edita VIDEOS y corre
    python3 tools/enlaces_videos.py            (páginas y sitemap; crea las portadas que falten)
    python3 tools/enlaces_videos.py --portadas (además rehace todas las portadas; necesita Pillow)
Después pon en la página donde se ve el video:
    <button class="mm-share" type="button" data-share="<nombre>" hidden></button>
No cambies el nombre de un video ya publicado: los enlaces que la gente ya mandó dejarían de abrir.
Las páginas de ver/ y watch/ no se editan a mano: este programa las reescribe.
"""
import html, os, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITIO = 'https://martinmake.com'
FECHA = '2026-12-30'  # lastmod del sitemap: cámbiala cuando cambien los textos o los videos

ELIXIR_ES = 'En un mundo que le entregó su mente a las máquinas, un hombre lleva la única inteligencia que nunca se conectó.'
ELIXIR_EN = 'In a world that gave its mind to the machines, one man carries the only intelligence that never connected.'
MUSICA = ('Reel de Elixir Creator, la saga de ciencia ficción hecha con IA. Música: Martín Campos.',
          'A reel from Elixir Creator, the sci-fi saga made with AI. Music: Martín Campos.')
P_ELIXIR = ('/elixir/', 'Sobre la película', 'About the film')
P_BRANDCUT = ('/brandcut/', 'Conoce Brandcut', 'See Brandcut')
P_PADWORKS = ('/#padworks', 'Conoce Pad Works', 'See Pad Works')
P_SHOWRUNNER = ('/#showrunner', 'Conoce Showrunner', 'See Showrunner')
BM = '/brandcut/media/'

# nombre · grupo · título (es, en) · texto (es, en) · video · portada · (ancho, alto) · duración · proyecto
# opcionales: es = otro video para la página en español (video, portada; misma medida y duración) · tel = versión para teléfono (video, portada, ancho, alto) · aviso (es, en), siempre visible · mudo
VIDEOS = [
    dict(id='elixir-1', g='elixir', t=('Elixir Creator · Parte 1', 'Elixir Creator · Part 1'), d=(ELIXIR_ES, ELIXIR_EN),
         v='/media/elixir-parte-1.mp4?v=2', p='/media/elixir-parte-1-poster.jpg', s=(1920, 820), dur='2:50', pr=P_ELIXIR),
    dict(id='elixir-2', g='elixir', t=('Elixir Creator · Parte 2', 'Elixir Creator · Part 2'), d=(ELIXIR_ES, ELIXIR_EN),
         v='/media/elixir-parte-2.mp4', p='/media/elixir-parte-2-poster.jpg', s=(1920, 820), dur='1:59', pr=P_ELIXIR),
    dict(id='showrunner', g='showrunner', t=('Showrunner Editor', 'Showrunner Editor'),
         d=('El editor detrás de Elixir y Brandcut. Hecho para aprender cómo se hace cine con IA.',
            'The editor behind Elixir and Brandcut. Built to learn how cinema gets made with AI.'),
         v='/media/showrunner-test3.mp4', p='/media/showrunner-test3-poster.jpg', s=(1280, 720), dur='0:24', pr=P_SHOWRUNNER),
    dict(id='showrunner-elixir', g='showrunner', t=('Elixir en Showrunner Editor', 'Elixir in Showrunner Editor'),
         d=('Un recorrido por la película dentro del editor.', 'A tour of the film inside the editor.'),
         aviso=('Demo recreada', 'Re-created demo'),
         v='/media/showrunner-elixir-recorrido.mp4', p='/media/showrunner-elixir-recorrido-poster.jpg', s=(1920, 1080), dur='1:29', pr=P_SHOWRUNNER),
    dict(id='showrunner-funciones', g='showrunner', t=('Lo que hace Showrunner Editor', 'What Showrunner Editor does'),
         d=('Cortar, títulos, color, sonido y exportar, sobre el teaser de Elixir.', 'Cutting, titles, color, sound and export, on the Elixir teaser.'),
         v='/media/showrunner-editor-en.mp4', p='/media/showrunner-editor-en-poster.jpg', s=(1920, 1080), dur='0:58', pr=P_SHOWRUNNER,
         es=('/media/showrunner-editor-es.mp4', '/media/showrunner-editor-es-poster.jpg')),
    dict(id='showrunner-en-vivo', g='showrunner', t=('Un show en vivo desde el celular', 'A live show from your phone'),
         d=('Showrunner lleva la pantalla grande y tu celular la controla.', 'Showrunner runs the big screen and your phone controls it.'),
         aviso=('Sala simulada', 'Simulated venue'),
         v='/media/showrunner-show-en.mp4', p='/media/showrunner-show-en-poster.jpg', s=(1920, 1080), dur='0:54', pr=P_SHOWRUNNER,
         es=('/media/showrunner-show-es.mp4', '/media/showrunner-show-es-poster.jpg')),
    dict(id='mastering-kit', g='padworks', t=('Pad Works · Mastering Kit', 'Pad Works · Mastering Kit'),
         d=('Los seis plugins, uno tras otro, sobre la misma canción.', 'The six plugins, one after the other, on the same song.'),
         v='/media/padworks-kit-h.mp4', p='/media/padworks-kit-h-poster.jpg', s=(1280, 720), dur='1:15', pr=P_PADWORKS,
         tel=('/media/padworks-kit-v.mp4', '/media/padworks-kit-v-poster.jpg', 720, 1280)),
    dict(id='balanze', g='padworks', t=('Pad Works · BALANZE 2.1', 'Pad Works · BALANZE 2.1'),
         d=('Sonaba increíble en el estudio. Después la pusiste en el auto.', 'Sounded great in the studio. Then you played it in the car.'),
         v='/media/padworks-balanze-el-auto.mp4', p='/media/padworks-balanze-el-auto-poster.jpg', s=(720, 1280), dur='0:12', pr=P_PADWORKS),
    dict(id='brandcut', g='brandcut', t=('Brandcut · Tu marca, en un reel', 'Brandcut · Your brand, in a reel'),
         d=('Pega tu página web o tu logo. En minutos, tienes un reel con tu marca.', 'Paste your website or your logo. In minutes, you get a reel with your brand.'),
         v=BM + 'promo/hero_brandcut_web.mp4', p=BM + 'promo/hero_brandcut_poster.jpg', s=(720, 1280), dur='0:35', pr=P_BRANDCUT),
    dict(id='el-tropiezo', g='brandcut', t=('El tropiezo · Pad Works', 'The stumble · Pad Works'),
         d=('Un reel hecho con Brandcut: una mujer tropieza y su café sale volando hacia la cámara.',
            'A reel made with Brandcut: a woman trips and her coffee flies toward the camera.'), mudo=1,
         v=BM + 'padworks_el_tropiezo.mp4', p=BM + 'padworks_el_tropiezo.jpg', s=(1080, 1920), dur='0:14', pr=P_BRANDCUT),
    # Si Suno negara la licencia de la música de Elixir (ver SOUND_ON en brandcut/index.html), saca también de aquí
    # los tres videos que siguen y borra sus carpetas en ver/ y watch/.
    dict(id='elixir-compilado', g='elixir', t=('Elixir Creator · Compilado', 'Elixir Creator · Compilation'), d=MUSICA,
         v=BM + 'elixir_compilado_web.mp4', p=BM + 'elixir_compilado_poster.jpg', s=(720, 1280), dur='1:00', pr=P_ELIXIR),
    dict(id='elixir-a-la-cara', g='elixir', t=('Elixir Creator · «A la cara»', 'Elixir Creator · “Face to face”'), d=MUSICA,
         v=BM + 'elixir_reel_a_la_cara_web.mp4', p=BM + 'elixir_reel_a_la_cara_poster.jpg', s=(720, 1280), dur='0:14', pr=P_ELIXIR),
    dict(id='elixir-la-pelea', g='elixir', t=('Elixir Creator · «La pelea»', 'Elixir Creator · “The fight”'), d=MUSICA,
         v=BM + 'elixir_reel_b_la_pelea_web.mp4', p=BM + 'elixir_reel_b_la_pelea_poster.jpg', s=(720, 1280), dur='0:14', pr=P_ELIXIR),
    dict(id='tres-actitudes', g='brandcut', t=('Tres actitudes', 'Three attitudes'),
         d=('Un reel hecho con Brandcut: una sudadera azul de Martin Make, en tres poses.',
            'A reel made with Brandcut: a blue Martin Make hoodie, in three poses.'), aviso=('Pieza de ejemplo', 'Example piece'), mudo=1,
         v=BM + 'tres_actitudes_martinmake_web.mp4', p=BM + 'tres_actitudes_martinmake_poster.jpg', s=(720, 1280), dur='0:10', pr=P_BRANDCUT),
    dict(id='el-rey', g='brandcut', t=('El rey', 'The king'),
         d=('Un reel hecho con Brandcut para un producto de muestra.', 'A reel made with Brandcut for a sample product.'),
         v=BM + 'el_rey_ES_web.mp4', p=BM + 'el_rey_ES_poster.jpg', s=(1080, 1920), dur='0:14', pr=P_BRANDCUT),
    dict(id='lista-con-fotos', g='brandcut', t=('Lista con fotos · EventClick', 'Photo list · EventClick'),
         d=('Un reel hecho con Brandcut. Las fotos son generadas.', 'A reel made with Brandcut. The photos are generated.'),
         aviso=('Fotos generadas', 'Photos are generated'), mudo=1,
         v=BM + 'eventclick_lista_con_fotos.mp4', p=BM + 'eventclick_lista_con_fotos.jpg', s=(1080, 1920), dur='0:15', pr=P_BRANDCUT),
    dict(id='brandcut-teaser', g='brandcut', t=('Teaser de Brandcut', 'Brandcut teaser'),
         d=('De tu página web a un reel en minutos.', 'From your website to a reel in minutes.'), mudo=1,
         v=BM + 'teaser_brandcut_web.mp4', p=BM + 'teaser_brandcut_poster.jpg', s=(720, 1280), dur='0:27', pr=P_BRANDCUT),
]

L = {
    'es': dict(i=0, dir='ver', otro='watch', loc='es_CL', play='Reproducir', mudo='Sin sonido', mas='Más videos', todos='Todos los videos',
               sitio='Ver todo el trabajo', inicio='Inicio', idioma='Idioma', lista_d='Películas, reels y productos de Martin Make, el estudio de Martín Campos en Santiago de Chile.',
               no='Tu navegador no puede reproducir este video.'),
    'en': dict(i=1, dir='watch', otro='ver', loc='en_US', play='Play', mudo='No sound', mas='More videos', todos='All videos',
               sitio='See all the work', inicio='Home', idioma='Language', lista_d="Films, reels and products by Martin Make, Martín Campos's studio in Santiago, Chile.",
               no="Your browser can't play this video."),
}
PLAY = '<span><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z"/></svg></span>'
e = lambda s: html.escape(s, quote=True)


def pagina(lang, ruta, titulo, desc, img, alt, cuerpo, tipo):
    """ruta: '' para la lista, '<nombre>/' para un video."""
    T = L[lang]
    es, en = f'{SITIO}/ver/{ruta}', f'{SITIO}/watch/{ruta}'
    url = es if lang == 'es' else en
    conm = ''.join(f'<a href="/{L[k]["dir"]}/{ruta}" lang="{k}" hreflang="{k}" data-lang="{k}"' + (' aria-current="true"' if k == lang else '') + f'>{k.upper()}</a>' for k in ('es', 'en'))
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Página hecha por tools/enlaces_videos.py: no la edites a mano. -->
<title>{e(titulo)} · Martin Make</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{tipo}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Martin Make">
<meta property="og:locale" content="{T['loc']}">
<meta property="og:image" content="{SITIO}{img}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(titulo)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITIO}{img}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{es}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/compartir/ver.css">
<script src="/compartir/compartir.js" defer></script>
</head>
<body>
<header>
  <a class="brand" href="/"><img src="/favicon.svg" alt="" width="30" height="30"><span>Martin Make.</span></a>
  <nav class="lang" aria-label="{T['idioma']}">{conm}</nav>
</header>
{cuerpo}
<footer>© 2026 Martin Make · <a href="/">martinmake.com</a></footer>
</body>
</html>
'''


def tarjeta(x, T):
    i = T['i']
    return (f'<li><a class="card" href="/{T["dir"]}/{x["id"]}/"><span class="mini"><img src="/compartir/img/{x["id"]}.jpg" alt="" width="1200" height="630" loading="lazy"></span>'
            f'<strong>{e(x["t"][i])}</strong><small>{x["dur"]}</small></a></li>')


def cuadro(x, T, video, portada, w, h, clase=''):
    t = e(x['t'][T['i']])
    aviso = f'<span class="tag">{e(x["aviso"][T["i"]])}</span>' if 'aviso' in x else ''
    return (f'<div class="frame{clase}" style="--w:{w};--h:{h}">\n'
            f'    <video controls playsinline preload="none" controlslist="nodownload noplaybackrate" disablepictureinpicture width="{w}" height="{h}" aria-label="{t}, {x["dur"]}" poster="{portada}" src="{video}">{T["no"]}</video>\n'
            f'    <button class="tap" type="button" aria-label="{T["play"]}: {t}, {x["dur"]}" hidden>{PLAY}</button>{aviso}\n  </div>')


def de_video(x, lang):
    T, (w, h) = L[lang], x['s']
    i = T['i']
    if 'tel' in x:
        cuadros = cuadro(x, T, x['v'], x['p'], w, h, ' solo-ancho') + '\n  ' + cuadro(x, T, *x['tel'], ' solo-tel')
    else:
        cuadros = cuadro(x, T, *(x['es'] if lang == 'es' and 'es' in x else (x['v'], x['p'])), w, h)
    # Los otros videos: primero los del mismo proyecto, después el resto en el orden de VIDEOS.
    otros = sorted((o for o in VIDEOS if o is not x), key=lambda o: o['g'] != x['g'])[:6]
    datos = x['dur'] + (f' · {T["mudo"]}' if x.get('mudo') else '')
    cuerpo = f'''<main class="{'alto' if h > w else 'ancho'}">
  {cuadros}
  <div class="info">
    <h1>{e(x['t'][i])}</h1>
    <p class="dur">{datos}</p>
    <p class="lede">{e(x['d'][i])}</p>
    <div class="actions">
      <button class="mm-share grande" type="button" data-share="{x['id']}" hidden></button>
      <a class="cta" href="{x['pr'][0]}">{e(x['pr'][1 + i])} <span aria-hidden="true">→</span></a>
    </div>
  </div>
</main>
<section class="mas">
  <h2>{T['mas']}</h2>
  <ul class="grid">
    {(chr(10) + '    ').join(tarjeta(o, T) for o in otros)}
  </ul>
  <p class="resto"><a href="/{T['dir']}/">{T['todos']} →</a><a href="/">{T['sitio']} →</a></p>
</section>'''
    return pagina(lang, x['id'] + '/', x['t'][i], x['d'][i], f'/compartir/img/{x["id"]}.jpg', x['t'][i], cuerpo, 'video.other')


def de_lista(lang):
    T = L[lang]
    cuerpo = f'''<section class="mas lista">
  <h1>{T['todos']}</h1>
  <p class="lede">{T['lista_d']}</p>
  <ul class="grid">
    {(chr(10) + '    ').join(tarjeta(o, T) for o in VIDEOS)}
  </ul>
  <p class="resto"><a href="/">{T['sitio']} →</a></p>
</section>'''
    return pagina(lang, '', T['todos'] + ' · Martin Make', T['lista_d'], '/compartir/img/elixir-1.jpg', T['todos'], cuerpo, 'website').replace(' · Martin Make · Martin Make</title>', ' · Martin Make</title>')


def portada(x):
    """1200×630, con el cuadro entero al centro y su propio fondo desenfocado: WhatsApp a veces recorta a un cuadrado."""
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
    W, H = 1200, 630
    im = Image.open(RAIZ + x['p']).convert('RGB')
    esc = max(W / im.width, H / im.height)
    f = im.resize((round(im.width * esc) + 1, round(im.height * esc) + 1))
    a, b = (f.width - W) // 2, (f.height - H) // 2
    f = ImageEnhance.Brightness(f.crop((a, b, a + W, b + H)).filter(ImageFilter.GaussianBlur(80))).enhance(0.4)
    esc = min(W / im.width, H / im.height)
    n = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    f.paste(n, ((W - n.width) // 2, (H - n.height) // 2))
    k = 4  # el botón se dibuja 4 veces más grande y se achica, para que el borde quede suave
    c = Image.new('RGBA', (112 * k, 112 * k))
    d = ImageDraw.Draw(c)
    d.ellipse((4, 4, 112 * k - 4, 112 * k - 4), fill=(14, 10, 7, 175), outline=(241, 231, 216, 215), width=2 * k)
    d.polygon([(44 * k, 34 * k), (44 * k, 78 * k), (80 * k, 56 * k)], fill=(255, 255, 255, 255))
    c = c.resize((112, 112), Image.LANCZOS)
    f.paste(c, ((W - 112) // 2, H - 112 - 44), c)  # abajo al centro: no tapa títulos ni caras
    f.save(f'{RAIZ}/compartir/img/{x["id"]}.jpg', quality=84, optimize=True, progressive=False)


def escribir(ruta, txt):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, 'w', encoding='utf-8', newline='\n') as f:
        f.write(txt)


def main():
    for x in VIDEOS:
        for a in [x['v'], x['p'], *x.get('tel', ())[:2], *x.get('es', ())]:
            if not os.path.isfile(RAIZ + a.split('?')[0]):
                sys.exit(f'FALTA {a} (video «{x["id"]}»)')
        if '--portadas' in sys.argv or not os.path.isfile(f'{RAIZ}/compartir/img/{x["id"]}.jpg'):
            os.makedirs(f'{RAIZ}/compartir/img', exist_ok=True)
            portada(x)
    urls = []
    for lang, T in L.items():
        escribir(f'{RAIZ}/{T["dir"]}/index.html', de_lista(lang))
        urls.append(f'{SITIO}/{T["dir"]}/')
        for x in VIDEOS:
            escribir(f'{RAIZ}/{T["dir"]}/{x["id"]}/index.html', de_video(x, lang))
            urls.append(f'{SITIO}/{T["dir"]}/{x["id"]}/')
        for d in sorted(os.listdir(f'{RAIZ}/{T["dir"]}')):
            if os.path.isdir(f'{RAIZ}/{T["dir"]}/{d}') and d not in {x['id'] for x in VIDEOS}:
                print(f'OJO: {T["dir"]}/{d}/ ya no está en VIDEOS; bórrala a mano si de verdad se retira')
    lineas = ''.join(f'  <url><loc>{u}</loc><lastmod>{FECHA}</lastmod></url>\n' for u in urls)
    escribir(f'{RAIZ}/sitemap-videos.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + lineas + '</urlset>\n')
    print(f'{len(VIDEOS)} videos · {len(urls)} páginas')


if __name__ == '__main__':
    main()
