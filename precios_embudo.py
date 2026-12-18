"""Embudo de la página /precios/.

Reutiliza la plantilla de la portada (misma calculadora y mismos precios) y solo agrega:
encabezado, problemas, diagnóstico de 5 preguntas, cierre con alternativa gratuita,
barra inferior en celular y eventos de medición. No define ni cambia ningún precio.
"""
import re

COM = 'https://comunidad.networkedasociados.com/'
MARCA = '<div style="border-top: 1px solid #18233A"><div id="precios"'
OCULTAS = ('inicio', 'curso', 'test', 'investigacion', 'comunidad', 'fundador')

HERO = '''<div class="px-hero"><div class="px-in">
<p class="px-k">Networked Academy · Productos y precios</p>
<h1>No necesitas otra estrategia. Necesitas convertirte en un mejor trader.</h1>
<p class="px-lead">Networked es un ecosistema para desarrollar al trader: psicología, ejecución y gestión del riesgo, con herramientas propias y acompañamiento. Empiezas gratis y subes de nivel cuando tú lo decidas.</p>
<div class="nx-cta px-cta"><a class="nx-btn nx-primary" href="#diagnostico" data-diag="hero" style="padding: 15px 24px">Hacer mi diagnóstico</a><a class="__SEC__" href="#precios" style="padding: 15px 24px">Ver productos y precios</a></div>
<p class="px-nota">5 preguntas · sin registro · «Trabajando en ti para crecer juntos»</p>
</div></div>
<div class="px-prob"><div class="px-in">
<p class="px-k">¿Te suena?</p>
<h2>El problema casi nunca es la estrategia.</h2>
<ul class="px-list"><li><b>Tienes un plan, pero no lo sigues.</b><span>Disciplina y plan</span></li><li><b>Una pérdida te saca del día.</b><span>Manejo de la pérdida</span></li><li><b>Entras por miedo a quedarte por fuera.</b><span>Codicia y FOMO</span></li><li><b>Operas de más cuando estás ansioso.</b><span>Paciencia y estrés</span></li></ul>
<p class="px-sub">Son las cuatro áreas que mide nuestro Test Psicotrading. <a href="__COM__test">Hacer el test gratis</a></p>
</div></div>
<div class="px-diag" id="diagnostico"><div class="px-in"><div class="px-box"><div>
<p class="px-k">Diagnóstico · 5 preguntas</p>
<h2>Te decimos por dónde empezar.</h2>
<p class="px-sub">Te recomendamos una ruta según lo que necesitas, no según lo que más cuesta. Sin registro y sin pedirte datos.</p></div>
<a class="nx-btn nx-primary" href="#diagnostico" data-diag="bloque" style="padding: 15px 24px">Empezar diagnóstico</a></div></div></div>
<div class="px-final"><div class="px-in">
<h2>Da el siguiente paso cuando estés listo.</h2>
<p class="px-sub">Entrar al equipo no es una compra automática: te registras gratis, presentas el examen de admisión y el mentor revisa tu perfil.</p>
<div class="nx-cta px-cta"><a class="nx-btn nx-primary" href="__COM__" style="padding: 15px 24px">Crear mi cuenta gratis</a>__WA__Hablar con John</a></div>
<p class="px-free"><b>¿Todavía no es el momento?</b> Empieza sin pagar: <a href="__COM__">curso gratuito</a> · <a href="__COM__test">Test Psicotrading</a> · <a href="../#investigacion">investigación de brokers y empresas de fondeo</a>.</p>
<p class="px-risk">El trading implica riesgo y puede ocasionar pérdidas. No prometemos rentabilidades. Networked puede recibir comisiones por enlaces de afiliado; eso no condiciona las evaluaciones.</p>
</div></div>
'''

CUERPO = '''<div class="px-bar"><a class="nx-btn nx-primary" href="#diagnostico" data-diag="barra">Mi diagnóstico</a><a class="__SEC__" href="#precios">Ver precios</a></div>
<dialog class="px-dlg" id="px-dlg" aria-labelledby="px-dt"><button type="button" class="px-x" id="px-x" aria-label="Cerrar el diagnóstico">×</button><div id="px-body"></div></dialog>
<script>
(function () {
  var COM = '__COM__', WA = 'https://wa.me/573102173493?text=';
  window.dataLayer = window.dataLayer || [];
  var utm = {};
  try {
    var guard = JSON.parse(sessionStorage.getItem('nx_utm') || '{}');
    new URLSearchParams(location.search).forEach(function (v, k) { if (k.indexOf('utm_') === 0) { guard[k] = v; } });
    sessionStorage.setItem('nx_utm', JSON.stringify(guard)); utm = guard;
  } catch (e) {}
  function track(ev, d) { var o = { event: ev, pagina: 'precios' }, k; for (k in utm) { o[k] = utm[k]; } for (k in (d || {})) { o[k] = d[k]; } window.dataLayer.push(o); }
  window.nxTrack = track; track('ver_pagina');
  var Q = [
    ['exp', '¿Cuál es tu experiencia en trading?', [['nuevo', 'Estoy empezando'], ['demo', 'He operado en demo o por poco tiempo'], ['real', 'Opero en real o en cuentas de fondeo']]],
    ['dif', '¿Qué es lo que más te cuesta hoy?', [['base', 'No sé por dónde empezar'], ['psico', 'Disciplina y emociones'], ['ejec', 'Mis entradas y salidas'], ['riesgo', 'Cuidar mi capital'], ['const', 'Ser constante y medir mi avance']]],
    ['obj', '¿Qué quieres lograr primero?', [['aprender', 'Aprender las bases'], ['habito', 'Construir disciplina'], ['herr', 'Tener una herramienta para ejecutar'], ['equipo', 'Trabajar con un equipo y un mentor']]],
    ['pres', '¿Cuánto puedes invertir en tu formación ahora?', [['0', 'Por ahora, nada'], ['50', 'Hasta 50 USD'], ['200', 'Hasta 200 USD al mes'], ['mas', 'Prefiero un plan largo con descuento']]],
    ['acomp', '¿Cómo prefieres avanzar?', [['solo', 'Por mi cuenta, a mi ritmo'], ['guia', 'Con ejercicios guiados'], ['mentor', 'Con mentor y comunidad']]]
  ];
  var R = {
    curso: ['Curso gratuito de índices sintéticos', 'Bases del método', 'Es la puerta de entrada: 10 módulos sin costo. Cuando lo termines sabrás mejor qué nivel necesitas.', 'Empezar el curso gratis', COM],
    libro: ['Libro y sistema de ejercicios', 'Pilar: Psicología', 'Tu mayor reto hoy está en la disciplina y las emociones. El libro y sus ejercicios trabajan justo eso, a tu ritmo.', 'Ver este nivel y su precio', '#precios'],
    nrz: ['Plantilla NRZ', 'Pilar: Ejecución', 'Buscas ordenar tus entradas y salidas. La plantilla NRZ es la herramienta del equipo para MetaTrader 5.', 'Ver este nivel y su precio', '#precios'],
    mentoria: ['Comunidad y mentoría', 'Los tres pilares, con seguimiento', 'Quieres avanzar acompañado. La comunidad y mentoría incluye seguimiento y sesiones en directo. Se entra por admisión.', 'Ver cómo entrar al equipo', '#equipo'],
    complete: ['Networked Complete', 'Los tres pilares, con seguimiento', 'Quieres acompañamiento y prefieres un plan largo. Complete reúne comunidad, mentoría, plantilla NRZ y libro; el descuento depende de la duración y de tu afiliación.', 'Simular mi precio', '#precios']
  };
  function recomendar(a) {
    if (a.pres === '0' || (a.exp === 'nuevo' && a.dif === 'base')) { return 'curso'; }
    var acompanado = a.acomp === 'mentor' || a.obj === 'equipo';
    if (acompanado && a.pres === 'mas') { return 'complete'; }
    if (acompanado && a.pres === '200') { return 'mentoria'; }
    if (a.dif === 'ejec' || a.obj === 'herr') { return 'nrz'; }
    if (a.dif === 'psico' || a.dif === 'const' || a.obj === 'habito' || a.acomp === 'guia') { return 'libro'; }
    return 'curso';
  }
  var dlg = document.getElementById('px-dlg'), body = document.getElementById('px-body'), paso = 0, resp = {};
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pintar() {
    if (paso < Q.length) {
      var q = Q[paso];
      body.innerHTML = '<p class="px-k">Pregunta ' + (paso + 1) + ' de ' + Q.length + '</p><div class="px-prog"><i style="width:' + ((paso + 1) / Q.length * 100) + '%"></i></div><h3 id="px-dt">' + esc(q[1]) + '</h3><div class="px-ops">' +
        q[2].map(function (o) { return '<button type="button" data-v="' + o[0] + '"' + (resp[q[0]] === o[0] ? ' aria-pressed="true"' : '') + '>' + esc(o[1]) + '</button>'; }).join('') + '</div>' +
        (paso ? '<button type="button" class="px-atras" data-atras="1">← Pregunta anterior</button>' : '');
    } else {
      var id = recomendar(resp), r = R[id];
      var txt = 'Hola John, hice el diagnóstico en la página de precios. Mi ruta recomendada: ' + r[0] + '. Respuestas: ' + Q.map(function (q) { var o = q[2].filter(function (x) { return x[0] === resp[q[0]]; })[0]; return o ? o[1] : ''; }).join(' / ') + '.';
      body.innerHTML = '<p class="px-k">Tu ruta recomendada</p><h3 id="px-dt">' + esc(r[0]) + '</h3><p class="px-pilar">' + esc(r[1]) + '</p><p class="px-por">' + esc(r[2]) + '</p>' +
        '<a class="nx-btn nx-primary px-go" data-res="' + id + '" href="' + r[4] + '">' + esc(r[3]) + '</a>' +
        (id === 'curso' ? '' : '<p class="px-mini">Puedes empezar hoy sin pagar: <a href="' + COM + '">curso gratuito</a> y <a href="' + COM + 'test">Test Psicotrading</a>.</p>') +
        '<a class="px-wa" target="_blank" rel="noopener" href="' + WA + encodeURIComponent(txt) + '">Enviar mi resultado a John por WhatsApp (opcional)</a><p class="px-mini">No guardamos tus respuestas. Solo se abre WhatsApp con el texto y tú decides si lo envías.</p>' +
        '<button type="button" class="px-atras" data-reiniciar="1">Repetir el diagnóstico</button>';
      track('diagnostico_fin', { recomendacion: id });
    }
    var f = body.querySelector('button, a'); if (f) { f.focus(); }
  }
  function abrir(origen) { paso = 0; resp = {}; pintar(); if (dlg.showModal) { dlg.showModal(); } else { dlg.setAttribute('open', ''); } track('diagnostico_inicio', { origen: origen }); }
  function cerrar() { if (dlg.close) { dlg.close(); } else { dlg.removeAttribute('open'); } }
  document.getElementById('px-x').addEventListener('click', cerrar);
  dlg.addEventListener('click', function (e) { if (e.target === dlg) { cerrar(); } });
  body.addEventListener('click', function (e) {
    var b = e.target.closest('button, a'); if (!b) { return; }
    if (b.dataset.v) { resp[Q[paso][0]] = b.dataset.v; paso++; pintar(); }
    else if (b.dataset.atras) { paso--; pintar(); }
    else if (b.dataset.reiniciar) { paso = 0; resp = {}; pintar(); }
    else if (b.dataset.res && b.getAttribute('href').charAt(0) === '#') { cerrar(); }
  });
  document.addEventListener('click', function (e) {
    var t = e.target, a = t.closest('a'), x;
    if ((x = t.closest('[data-diag]'))) { e.preventDefault(); abrir(x.getAttribute('data-diag')); return; }
    if ((x = t.closest('.nx-opt'))) { track('plan_elegido', { plan: (x.innerText || '').trim().split('\\n')[0] }); }
    else if ((x = t.closest('#precios .nx-pill'))) { track('afiliacion_elegida', { opcion: (x.innerText || '').trim().split('\\n')[0] }); }
    else if ((x = t.closest('.nx-prod .nx-card'))) { track('producto_clic', { producto: (x.innerText || '').trim().split('\\n')[0] }); }
    else if ((x = t.closest('.nx-faq'))) { track('pregunta_abierta', { pregunta: (x.innerText || '').trim().slice(0, 60) }); }
    if (a && a.href) {
      var etiqueta = (a.innerText || a.getAttribute('aria-label') || '').trim().slice(0, 40);
      if (a.href.indexOf('comunidad.networkedasociados.com') > -1) {
        try { var u = new URL(a.href), k; for (k in utm) { if (!u.searchParams.has(k)) { u.searchParams.set(k, utm[k]); } } a.href = u.href; } catch (err) {}
        track('registro_clic', { etiqueta: etiqueta });
      } else if (a.href.indexOf('wa.me') > -1) { track('whatsapp_clic', { etiqueta: etiqueta }); }
    }
  });
})();
</script>
'''

CSS = '''<style>
__OCULTAR__{display:none!important}
.nx-resumen{display:none!important}.nx-more[data-open="false"]{display:block!important}
#nx-app div:has(>.nx-top){display:flex;flex-direction:column}
#nx-app div:has(>.nx-top)>*{min-width:0}
#nx-app div:has(>.nx-top)>#peg,#nx-app div:has(>.nx-top)>#academia{width:100%;box-sizing:border-box}
.px-hero{order:1}.px-prob{order:2}.px-diag{order:3}__ORDEN__.px-final{order:10}
.px-in{max-width:1240px;margin:0 auto;padding:0 32px}
.px-hero{padding:72px 0 56px;background:radial-gradient(900px 420px at 85% -10%,rgba(47,123,255,.22),transparent 70%)}
.px-hero h1{margin:14px 0 0;max-width:860px;font-family:Sora,sans-serif;font-size:clamp(34px,4.4vw,58px);line-height:1.06;letter-spacing:-.025em;color:#EEF3FC}
.px-k{margin:0;font-family:'JetBrains Mono',ui-monospace,monospace;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:#7FB0FF}
.px-lead{margin:22px 0 0;max-width:640px;font-size:19px;color:#C9D3E6}
.px-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.px-nota{margin:18px 0 0;font-size:14px;color:#7F8CA8}
.px-prob,.px-diag,.px-final{padding:64px 0;border-top:1px solid #18233A}
.px-prob h2,.px-diag h2,.px-final h2{margin:12px 0 0;font-family:Sora,sans-serif;font-size:clamp(28px,3vw,40px);line-height:1.1;letter-spacing:-.02em;color:#EEF3FC}
.px-final h2{margin-top:0}
.px-list{list-style:none;margin:32px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:0 48px}
.px-list li{display:flex;flex-direction:column;gap:6px;padding:20px 0;border-top:1px solid #1B2740}
.px-list b{font-size:19px;font-weight:600;color:#EEF3FC}.px-list span{font-size:14px;color:#7FB0FF}
.px-sub{margin:16px 0 0;max-width:640px;font-size:16px;color:#A3B0C9}.px-sub a,.px-free a,.px-mini a{color:#7FB0FF}
.px-sub a,.px-free a{display:inline-block;padding:9px 0}
.px-box{display:flex;gap:28px 48px;flex-wrap:wrap;align-items:center;justify-content:space-between;padding:32px;border:1px solid #23406F;border-radius:20px;background:linear-gradient(135deg,rgba(47,123,255,.14),rgba(10,16,30,.6))}
.px-free{margin:28px 0 0;padding:18px 20px;border:1px solid #1B2740;border-radius:14px;max-width:760px;font-size:16px;color:#C9D3E6}
.px-risk{margin:18px 0 0;max-width:760px;font-size:13.5px;color:#7F8CA8}
.px-bar{display:none}
.px-dlg{box-sizing:border-box;width:min(560px,calc(100vw - 24px));max-width:none;max-height:calc(100dvh - 24px);padding:28px 24px 24px;border:1px solid #23406F;border-radius:20px;background:#070C16;color:#C9D3E6;font-family:Inter,system-ui,sans-serif}
.px-dlg::backdrop{background:rgba(2,4,9,.78)}
.px-x{position:absolute;top:10px;right:12px;width:44px;height:44px;border:0;background:none;color:#A3B0C9;font-size:28px;cursor:pointer}
.px-prog{height:4px;margin:12px 0 22px;border-radius:4px;background:#16223A;overflow:hidden}.px-prog i{display:block;height:100%;background:linear-gradient(90deg,#2F7BFF,#7FB0FF);transition:width .25s}
.px-dlg h3{margin:0;font-family:Sora,sans-serif;font-size:24px;line-height:1.2;color:#EEF3FC}
.px-ops{display:grid;gap:10px;margin-top:20px}
.px-ops button{min-height:52px;padding:12px 16px;text-align:left;font:500 16px Inter,system-ui,sans-serif;color:#EEF3FC;background:#0B1322;border:1px solid #1F2E4D;border-radius:12px;cursor:pointer;transition:border-color .15s,background .15s}
.px-ops button:hover,.px-ops button[aria-pressed="true"]{border-color:#2F7BFF;background:#0F1B33}
.px-atras{margin-top:16px;padding:10px 0;border:0;background:none;color:#7F8CA8;font:500 14px Inter,system-ui,sans-serif;cursor:pointer}
.px-pilar{margin:8px 0 0;font-size:14px;color:#7FB0FF}.px-por{margin:14px 0 0;font-size:16px;line-height:1.55}
.px-go{display:flex;justify-content:center;margin-top:20px;padding:15px 20px}
.px-mini{margin:12px 0 0;font-size:13.5px;color:#7F8CA8}
.px-wa{display:block;margin-top:18px;padding:13px 16px;text-align:center;border:1px solid #1F2E4D;border-radius:12px;color:#C9D3E6;text-decoration:none;font-weight:600;font-size:15px}
@media (max-width:640px){
.px-in{padding:0 20px}.px-hero{padding:36px 0 40px}.px-hero h1{font-size:33px}.px-lead{font-size:17px}
.px-prob,.px-diag,.px-final{padding:44px 0}.px-box{padding:22px 18px}
.px-bar{display:flex;gap:8px;position:fixed;left:0;right:0;bottom:0;z-index:60;padding:10px 12px calc(10px + env(safe-area-inset-bottom,0px));background:rgba(4,7,13,.94);border-top:1px solid #18233A;backdrop-filter:blur(10px)}
.px-bar a{flex:1;justify-content:center;padding:13px 10px!important;font:600 15px Inter,system-ui,sans-serif}
.nx-wa{bottom:calc(78px + env(safe-area-inset-bottom,0px))!important}
.nx-pie{padding-bottom:calc(150px + env(safe-area-inset-bottom,0px))!important}
}
</style>
'''


def aplicar(tp):
    """Recibe el texto de la plantilla y devuelve (plantilla del embudo, css, html extra del body)."""
    w = lambda s: f'#nx-app div:has(>{s}):not(:has(>.nx-top))'
    raiz = '#nx-app div:has(>.nx-top)>'
    for s in OCULTAS:
        tp = tp.replace(f'href="#{s}"', f'href="../#{s}"')
    wa = re.search(r'(<a class="([^"]*)" href="https://wa\.me/[^"]*"[^>]*>)(?:<svg[^\n]*?</svg>)?Hablar con John</a>', tp)
    cab = re.search(r'(<span style="color: #7F8CA8">\d+ /</span> Productos y precios</p><h2 style="[^"]*">)Tu mejor precio está en el largo plazo\.</h2>', tp)
    assert wa and cab and tp.count(MARCA) == 1, 'La plantilla cambió: revisar precios_embudo.py'
    tp = tp.replace(cab.group(0), cab.group(1) + 'Niveles de evolución: entra por el que necesites.</h2>')
    tp = re.sub(r'<span style="color: #7F8CA8">\d+ /</span> ', '', tp)
    bloques = HERO.replace('__SEC__', wa.group(2)).replace('__WA__', wa.group(1)).replace('__COM__', COM)
    tp = tp.replace(MARCA, bloques + MARCA)
    ocultar = ','.join(['#' + s for s in OCULTAS] + ['.nx-ticker', '.nx-eco', '.nx-pilares']
                       + [w(s) for s in ('#curso', '#test', '#investigacion', '#comunidad', '#fundador', '.nx-ticker')])
    orden = ''.join(f'{w(s)},{raiz}{s}{{order:{n}}}' for s, n in (('#peg', 4), ('#academia', 5), ('#precios', 6), ('.nx-retos', 7), ('#equipo', 8), ('#preguntas', 9), ('.nx-pie', 11)))
    orden += f'{raiz}.nx-retos{{order:7}}'
    css = CSS.replace('__OCULTAR__', ocultar).replace('__ORDEN__', orden)
    return tp, css, CUERPO.replace('__SEC__', wa.group(2)).replace('__COM__', COM)
