#!/usr/bin/env python3
"""Prueba del sitio: falla (código 1) si hay
  1. un enlace interno roto (a href, y #ancla dentro de la misma página o de otra),
  2. un video (o su póster) que no existe,
  3. una página sin título (falta <title> o está vacío).

Ignora comentarios HTML, el contenido de <template> y los elementos con el atributo data-pendiente (huecos ocultos a propósito, con el archivo por llegar).
Solo lee archivos; no abre red ni servidor. Uso:
    python3 tools/prueba_sitio.py [carpeta_raiz]      (por defecto, la raíz del repo)
"""
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import unquote

SKIP_DIRS = {'.git', 'node_modules', '.wt'}
EXTERNAL = re.compile(r'^(?:[a-z][a-z0-9+.-]*:|//)', re.I)
VIDEO_STR = re.compile(r'''["']([^"'\s`$]+\.(?:mp4|webm|mov))["']''', re.I)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self._in_title = None, False
        self.links, self.videos, self.ids = [], [], set()
        self.plantilla = 0  # dentro de <template>: contenido inerte, no se revisa

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'template':
            self.plantilla += 1
        if self.plantilla:
            return
        if 'data-pendiente' in a:  # hueco oculto a propósito: el archivo llega cuando Martín apruebe el reel
            return
        if a.get('id'):
            self.ids.add(a['id'])
        if a.get('name') and tag == 'a':
            self.ids.add(a['name'])
        if tag == 'title':
            self._in_title, self.title = True, ''
        elif tag == 'a' and a.get('href') is not None:
            self.links.append(a['href'])
        elif tag in ('video', 'source'):
            for k in ('src', 'poster'):
                if a.get(k):
                    self.videos.append(a[k])
        for k, v in a.items():  # carga diferida: data-src-wide, data-poster-tall, etc.
            if v and (k.startswith('data-src') or k.startswith('data-poster')) and re.search(r'\.(mp4|webm|mov)$', v, re.I):
                self.videos.append(v)

    def handle_endtag(self, tag):
        if tag == 'template' and self.plantilla:
            self.plantilla -= 1
        if tag == 'title':
            self._in_title = False

    def handle_data(self, data):
        if self._in_title and self.title is not None:
            self.title += data


def paginas(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if f.endswith('.html'):
                yield os.path.join(dp, f)


def resolver(root, pagina, ref):
    """Devuelve la ruta de archivo a la que apunta ref (sin query ni #)."""
    ref = unquote(ref.split('#')[0].split('?')[0])
    base = root if ref.startswith('/') else os.path.dirname(pagina)
    ruta = os.path.normpath(os.path.join(base, ref.lstrip('/') if ref.startswith('/') else ref))
    if os.path.isdir(ruta) or ref.endswith('/') or ref == '':
        ruta = os.path.join(ruta, 'index.html')
    elif not os.path.exists(ruta) and not os.path.splitext(ruta)[1]:
        ruta = os.path.join(ruta, 'index.html')
    return ruta


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..'))
    problemas, parseadas = [], {}
    paginas_ = sorted(paginas(root))
    for p in paginas_:
        pr = Page()
        txt = open(p, encoding='utf-8', errors='replace').read()
        pr.feed(txt)
        txt = re.sub(r'<!--.*?-->', '', txt, flags=re.S)
        txt = re.sub(r'<template\b.*?</template>', '', txt, flags=re.S)
        txt = re.sub(r'<video\b[^>]*\bdata-pendiente\b.*?</video>', '', txt, flags=re.S)
        parseadas[p] = (pr, txt)
    rel = lambda p: os.path.relpath(p, root)
    for p, (pr, txt) in parseadas.items():
        if not (pr.title or '').strip():
            problemas.append(f'SIN TÍTULO     {rel(p)}: falta <title> o está vacío')
        for href in pr.links:
            h = href.strip()
            if not h or EXTERNAL.match(h) or h.lower().startswith('javascript:'):
                continue
            if h.startswith('#'):
                if len(h) > 1 and h[1:] not in pr.ids and h[1:] != 'top':
                    problemas.append(f'ANCLA ROTA     {rel(p)}: «{h}» no existe en la página')
                continue
            dest = resolver(root, p, h)
            if not os.path.isfile(dest):
                problemas.append(f'ENLACE ROTO    {rel(p)}: «{h}» → {rel(dest)} no existe')
            elif '#' in h and dest in parseadas and h.split('#', 1)[1] and h.split('#', 1)[1] not in parseadas[dest][0].ids:
                problemas.append(f'ANCLA ROTA     {rel(p)}: «{h}» no existe en {rel(dest)}')
        vistos = set(pr.videos)
        vistos |= {m for m in VIDEO_STR.findall(txt)}
        for v in sorted(vistos):
            if EXTERNAL.match(v):
                continue
            if not os.path.isfile(resolver(root, p, v)):
                problemas.append(f'VIDEO FALTA    {rel(p)}: «{v}» no existe')
    js = [os.path.join(dp, f) for dp, dn, fn in os.walk(root) for f in fn if f.endswith('.js') and not any(s in dp.split(os.sep) for s in SKIP_DIRS)]
    for j in js:
        for v in sorted(set(VIDEO_STR.findall(open(j, encoding='utf-8', errors='replace').read()))):
            if not EXTERNAL.match(v) and not (os.path.isfile(resolver(root, os.path.join(os.path.dirname(j), 'x.html'), v)) or os.path.isfile(resolver(root, os.path.join(root, 'x.html'), v))):
                problemas.append(f'VIDEO FALTA    {rel(j)}: «{v}» no existe')
    print(f'Páginas revisadas: {len(paginas_)} ({", ".join(rel(p) for p in paginas_)})')
    if problemas:
        print(f'FALLA: {len(problemas)} problema(s)')
        for x in problemas:
            print('  ' + x)
        return 1
    print('OK: sin enlaces internos rotos, sin videos faltantes, todas las páginas con título')
    return 0


if __name__ == '__main__':
    sys.exit(main())
