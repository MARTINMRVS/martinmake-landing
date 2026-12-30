// Botón «Compartir» de cada video: <button class="mm-share" type="button" data-share="<nombre>" hidden></button>
// El enlace es martinmake.com/ver/<nombre>/ (español) o /watch/<nombre>/ (inglés). Los nombres y las páginas salen
// de tools/enlaces_videos.py. En teléfonos abre el menú de compartir; en computador copia el enlace.
(function () {
  var SITE = 'https://martinmake.com';
  var T = {
    es: { share: 'Compartir', aria: 'Compartir este video', copied: 'Enlace copiado', prompt: 'Copia este enlace:' },
    en: { share: 'Share', aria: 'Share this video', copied: 'Link copied', prompt: 'Copy this link:' }
  };
  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V4M8 7.5 12 3.5l4 4M5 12v6.5A1.5 1.5 0 0 0 6.5 20h11a1.5 1.5 0 0 0 1.5-1.5V12"/></svg>';

  var css = document.createElement('style');
  css.textContent =
    '.mm-share{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid rgba(185,170,144,.45);' +
    'background:transparent;color:#f1e7d8;font-family:"Geist",sans-serif;font-weight:500;font-size:13px;line-height:1;letter-spacing:0;text-transform:none;white-space:nowrap;cursor:pointer;transition:border-color .2s,color .2s}' +
    '.mm-share span{font:inherit!important;letter-spacing:0!important;color:inherit!important}' +
    '.mm-share[hidden]{display:none}.mm-share svg{width:16px;height:16px;flex:none}' +
    '.mm-share:hover,.mm-share.ok{border-color:#e08a64;color:#e08a64}.mm-share:focus-visible{outline:2px solid #e08a64;outline-offset:2px}' +
    '.mm-share-box{margin-top:12px}.mm-share-link{display:block;margin-top:10px;width:100%;max-width:340px;padding:9px 10px;border-radius:8px;border:1px solid #3a2c21;background:#0e0a07;color:#f1e7d8;font:13px "Geist",sans-serif}';
  document.head.appendChild(css);

  // Idioma del botón: el del bloque donde está. Idioma del enlace: el de la página si tiene las dos versiones
  // (Brandcut, /ver/, /watch/); en las que solo están en inglés, el que la persona eligió antes o el de su navegador.
  function near(b) { var n = b.closest('[lang]'); return n && n.lang.slice(0, 2) === 'es' ? 'es' : 'en'; }
  function linkLang(b) {
    if (/^\/(ver|watch|brandcut)(\/|$)/.test(location.pathname)) return near(b);
    var s = null; try { s = localStorage.getItem('mm-lang'); } catch (e) {}
    if (s === 'es' || s === 'en') return s;
    return /^es/i.test((navigator.languages && navigator.languages[0]) || navigator.language || '') ? 'es' : 'en';
  }
  function urlOf(b) { return SITE + (linkLang(b) === 'es' ? '/ver/' : '/watch/') + b.dataset.share + '/'; }

  function paint(b) {
    var t = T[near(b)];
    b.classList.remove('ok');
    b.innerHTML = ICON + '<span aria-live="polite">' + t.share + '</span>';
    b.title = t.aria;
    b.hidden = false;
  }
  function copied(b) {
    b.classList.add('ok');
    b.querySelector('span').textContent = T[near(b)].copied;
    clearTimeout(b._t); b._t = setTimeout(function () { paint(b); }, 2200);
  }
  // Sin permiso para copiar: se muestra el enlace, ya seleccionado.
  function showLink(b, url) {
    var i = b.nextElementSibling;
    if (!i || !i.classList.contains('mm-share-link')) {
      i = document.createElement('input'); i.className = 'mm-share-link'; i.readOnly = true;
      b.insertAdjacentElement('afterend', i);
    }
    i.value = url; i.setAttribute('aria-label', T[near(b)].prompt); i.focus(); i.select();
  }
  function copy(b, url) {
    if (!navigator.clipboard) { showLink(b, url); return; }
    navigator.clipboard.writeText(url).then(function () { copied(b); }, function () { showLink(b, url); });
  }
  function share(b) {
    var url = urlOf(b);
    // Solo el enlace, sin texto: así WhatsApp arma la vista previa y no repite el título.
    if (navigator.share && matchMedia('(pointer: coarse)').matches) {
      navigator.share({ url: url }).catch(function (e) { if (!e || e.name !== 'AbortError') copy(b, url); });
    } else copy(b, url);
  }

  function each(s, f) { Array.prototype.forEach.call(document.querySelectorAll(s), f); }
  each('.mm-share[data-share]', function (b) { paint(b); b.addEventListener('click', function () { share(b); }); });
  document.addEventListener('langchange', function () { each('.mm-share[data-share]', paint); });

  // Páginas /ver/ y /watch/: la portada con su botón parte el video con sonido y controles.
  each('.frame', function (f) {
    var v = f.querySelector('video'), tap = f.querySelector('.tap');
    v.controls = false; tap.hidden = false;
    tap.addEventListener('click', function () { v.controls = true; tap.hidden = true; v.focus(); var p = v.play(); if (p) p.catch(function () {}); });
    f.addEventListener('contextmenu', function (e) { e.preventDefault(); });
  });
  each('.lang a[data-lang]', function (a) { a.addEventListener('click', function () { try { localStorage.setItem('mm-lang', a.dataset.lang); } catch (e) {} }); });
})();
