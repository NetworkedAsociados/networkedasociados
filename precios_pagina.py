"""Página /precios/ en cinco secciones: productos, paquetes, afiliados, Academia y preguntas.

Reutiliza la plantilla de la portada (misma calculadora, mismos combos y mismo panel de afiliados).
Los precios de las cuatro tarjetas deben coincidir con los de la plantilla: se comprueba al construir.
"""
import re

COM = 'https://comunidad.networkedasociados.com/'
MARCA = '<div style="border-top: 1px solid #18233A"><div id="precios"'
FUERA = {'inicio': '../#inicio', 'curso': '../#curso', 'test': '../#test', 'investigacion': '../#investigacion',
         'comunidad': '../#comunidad', 'fundador': '../#fundador', 'peg': '../#peg', 'preguntas': '#faq', 'equipo': COM}

PRODUCTOS = (
    ('curso', 'Curso gratuito de trading', 'Gratis', '', 'Aprende los fundamentos del trading y comienza a construir tu proceso desde cero.',
     ('10 módulos de formación', '20 lecciones educativas', 'Fundamentos del trading', 'Introducción a nuestra metodología'), 'Comenzar gratis'),
    ('libro', 'Libro + plataforma de psicotrading', '25 USD', 'pago único', 'Desarrolla tu disciplina, trabaja tus emociones y fortalece tu mentalidad como trader.',
     ('Libro La Bitácora Rota y Una Promesa', 'Más de 102 ejercicios de psicotrading', 'Acceso a la plataforma de ejercicios', 'Herramientas de desarrollo psicológico'), 'Comprar ahora'),
    ('nrz', 'Plantilla NRZ', '49 USD', 'al mes', 'Utiliza nuestras herramientas para estructurar tu análisis del mercado y mejorar tu proceso de ejecución.',
     ('Licencia de la plantilla NRZ', 'Herramientas especializadas de análisis', 'Aplicación de nuestra metodología', 'Beneficios exclusivos para afiliados elegibles'), 'Obtener plantilla NRZ'),
    ('mentoria', 'Comunidad y mentoría privada', '199 USD', 'al mes', 'Trabaja directamente con nuestro equipo en un entorno privado de aprendizaje, acompañamiento y desarrollo profesional.',
     ('Comunidad privada', 'Mentorías especializadas', 'Transmisiones privadas', 'Retos y actividades prácticas', 'Chat exclusivo de Networked', 'Acceso a las funciones correspondientes de Networked Academy'), 'Unirme al equipo'),
)

FAQ = (
    ('¿Necesito experiencia previa en trading?', 'No. El curso gratuito empieza desde cero.'),
    ('¿Qué diferencia existe entre los productos?', 'El curso gratuito enseña las bases. El libro con su plataforma trabaja la psicología y la disciplina, con un pago único. La plantilla NRZ es la herramienta para tu análisis y ejecución. La comunidad y mentoría es el acompañamiento directo del equipo.'),
    ('¿Puedo comprar únicamente la plantilla NRZ?', 'Sí. Cada producto se puede adquirir por separado.'),
    ('¿Qué incluye la comunidad y mentoría?', 'Comunidad privada, mentorías especializadas, transmisiones privadas, retos y actividades prácticas, y el chat exclusivo de Networked dentro de Networked Academy.'),
    ('¿Qué incluye cada paquete completo?', 'Networked Complete reúne comunidad y mentoría, plantilla NRZ y el libro con su sistema de ejercicios. Los demás paquetes muestran en su tarjeta los productos que incluyen.'),
    ('¿Cómo funcionan los descuentos?', 'Dependen de dos cosas: la duración del plan y tu afiliación. El porcentaje que ves en el simulador ya es el descuento total; no se suma a otros.'),
    ('¿Cómo puedo acceder a los beneficios de afiliación?', 'Afiliarte no tiene costo: te registras con los enlaces oficiales del equipo, cumples el mínimo de cada empresa y tu mentor habilita el beneficio.'),
    ('¿Los pagos son mensuales o anticipados?', 'El plan mensual se paga mes a mes. Los planes trimestral, semestral y anual se pagan en un solo pago anticipado; el valor al mes que ves es una referencia, no una cuota.'),
    ('¿Cómo funcionan las renovaciones y cancelaciones?', 'Al renovar conservas tu precio de lanzamiento. Puedes cancelar si hay una justa causa y dentro de un máximo de 10 días; el valor a devolver se prorratea y se cobra una multa por uso de la plataforma, que depende del plan y del tiempo de uso. Los detalles están en la <a href="__BASE__legal/reembolsos.html">Política de reembolsos</a>.'),
    ('¿Cómo recibo acceso después de realizar el pago?', 'Tu acceso se activa en tu cuenta de Networked Academy. Si necesitas ayuda, escríbenos por WhatsApp.'),
    ('¿Puedo utilizar el aplicativo desde mi celular?', 'Sí. Networked Academy se instala como app en el celular o en el computador, gratis.'),
    ('¿Networked garantiza rentabilidad?', 'No. El trading implica riesgo y puede ocasionar pérdidas. Networked ofrece formación, herramientas y acompañamiento; no promete resultados.'),
)


def _tarjeta(p):
    pid, nombre, precio, periodo, desc, benef, boton = p
    lis = ''.join(f'<li>{b}</li>' for b in benef)
    sello = '<span class="px-sello">Servicio principal</span>' if pid == 'mentoria' else ''
    return (f'<article class="px-card px-{pid}">{sello}<h3>{nombre}</h3>'
            f'<p class="px-precio"><b>{precio}</b>{" <span>" + periodo + "</span>" if periodo else ""}</p>'
            f'<p class="px-desc">{desc}</p><ul>{lis}</ul>'
            f'<a class="nx-btn {"nx-primary" if pid in ("curso", "mentoria") else "__SEC__"}" href="{COM}" data-prod="{pid}">{boton}</a></article>')


def _bloques():
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    return ('<div class="px-hero"><div class="px-in"><p class="px-k">Networked Academy · Productos y precios</p>'
            '<h1>Todo lo que necesitas para desarrollar tu trading.</h1>'
            '<p class="px-lead">Formación, herramientas y acompañamiento profesional en un solo ecosistema. Elige lo que necesitas o accede a nuestros paquetes completos con beneficios exclusivos.</p>'
            '<div class="nx-cta px-cta"><a class="nx-btn nx-primary" href="#productos" style="padding: 14px 22px">Ver productos</a>'
            '<a class="__SEC__" href="#precios" style="padding: 14px 22px">Ver paquetes y descuentos</a></div></div></div>\n'
            '<div class="px-prods" id="productos"><div class="px-in"><h2>Productos individuales</h2><div class="px-grid">'
            + ''.join(_tarjeta(p) for p in PRODUCTOS) + '</div>'
            '<p class="px-mini">Precios en USD. La compra y el registro se completan dentro de Networked Academy.</p></div></div>\n'
            '<div class="px-faq" id="faq"><div class="px-in"><h2>Preguntas frecuentes</h2><div class="px-dets">' + faq + '</div>'
            '<p class="px-risk">El trading implica riesgo y puede ocasionar pérdidas. No prometemos rentabilidades. Networked puede recibir comisiones por enlaces de afiliado; '
            'eso no condiciona las evaluaciones. «Trabajando en ti para crecer juntos».</p></div></div>\n')


CUERPO = '''<nav class="px-bar" aria-label="Secciones de precios"><a href="#productos">Productos</a><a href="#precios">Paquetes</a><a href="#afiliados">Afiliados</a></nav>
<script>
(function () {
  window.dataLayer = window.dataLayer || [];
  var utm = {};
  try {
    var guard = JSON.parse(sessionStorage.getItem('nx_utm') || '{}');
    new URLSearchParams(location.search).forEach(function (v, k) { if (k.indexOf('utm_') === 0) { guard[k] = v; } });
    sessionStorage.setItem('nx_utm', JSON.stringify(guard)); utm = guard;
  } catch (e) {}
  function track(ev, d) { var o = { event: ev, pagina: 'precios', dispositivo: innerWidth < 700 ? 'celular' : 'escritorio' }, k; for (k in utm) { o[k] = utm[k]; } for (k in (d || {})) { o[k] = d[k]; } window.dataLayer.push(o); }
  window.nxTrack = track; track('ver_pagina');
  function primera(x) { return (x.innerText || '').trim().split('\\n')[0].slice(0, 60); }
  document.addEventListener('click', function (e) {
    var t = e.target, a = t.closest('a'), x;
    if ((x = t.closest('[data-prod]'))) { track('producto_clic', { producto: x.getAttribute('data-prod') }); }
    else if ((x = t.closest('.nx-opt'))) { track('paquete_plan', { plan: primera(x) }); }
    else if ((x = t.closest('#precios .nx-pill'))) { track('paquete_afiliacion', { opcion: primera(x) }); }
    else if ((x = t.closest('summary'))) { track('pregunta_abierta', { pregunta: primera(x) }); }
    if (a && a.href) {
      var et = primera(a);
      if (a.href.indexOf('comunidad.networkedasociados.com') > -1) {
        try { var u = new URL(a.href), k; for (k in utm) { if (!u.searchParams.has(k)) { u.searchParams.set(k, utm[k]); } } a.href = u.href; } catch (err) {}
        track(a.hasAttribute('data-prod') && a.getAttribute('data-prod') !== 'curso' ? 'compra_inicio' : 'registro_clic', { etiqueta: et });
      } else if (a.href.indexOf('wa.me') > -1) { track('whatsapp_clic', { etiqueta: et }); }
      else if (/afiliado/i.test(et)) { track('afiliados_consulta', { etiqueta: et }); }
    }
  });
})();
</script>
'''

CSS = '''<style>
__OCULTAR__{display:none!important}
.nx-resumen,#precios>.nx-rv:first-child>div:last-child:not(:first-child){display:none!important}
#nx-app div:has(>.nx-top){display:flex;flex-direction:column}
#nx-app div:has(>.nx-top)>*{min-width:0}
#nx-app div:has(>.nx-top)>#academia{width:100%;box-sizing:border-box}
.px-hero{order:1}.px-prods{order:2}__ORDEN__.px-faq{order:5}
.nx-more,.nx-more[data-open="false"]{display:flex!important;flex-direction:column}
.nx-more>:nth-child(1),.nx-more>:nth-child(2),.nx-more>:nth-child(4){display:none!important}
.nx-more>:nth-child(6){order:1;margin-top:28px!important}.nx-more>:nth-child(7){order:2}.nx-more>:nth-child(8){order:3}.nx-more>:nth-child(9){order:4}.nx-more>:nth-child(10){order:5}.nx-more>:nth-child(11){order:6}.nx-more>:nth-child(5){order:7}.nx-more>:nth-child(3){order:8}
.nx-shots>figure:nth-child(3){order:-1}
#afiliados{scroll-margin-top:96px}
.px-in{max-width:1240px;margin:0 auto;padding:0 32px}
.px-hero{padding:48px 0 12px;background:radial-gradient(900px 380px at 85% -20%,rgba(47,123,255,.2),transparent 70%)}
.px-hero h1{margin:12px 0 0;max-width:820px;font-family:Sora,sans-serif;font-size:clamp(32px,3.8vw,50px);line-height:1.08;letter-spacing:-.025em;color:#EEF3FC}
.px-k{margin:0;font-family:'JetBrains Mono',ui-monospace,monospace;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:#7FB0FF}
.px-lead{margin:16px 0 0;max-width:680px;font-size:18px;color:#C9D3E6}
.px-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.px-prods{padding:36px 0 64px;scroll-margin-top:70px}.px-faq{padding:64px 0;border-top:1px solid #18233A;scroll-margin-top:70px}
.px-prods h2,.px-faq h2{margin:0;font-family:Sora,sans-serif;font-size:clamp(24px,2.4vw,32px);letter-spacing:-.02em;color:#EEF3FC}
.px-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:22px}
.px-card{position:relative;display:flex;flex-direction:column;padding:24px 22px 22px;border:1px solid #1F2E4D;border-top:3px solid var(--c);border-radius:16px;background:#080E1A;transition:transform .2s,border-color .2s}
.px-card:hover{transform:translateY(-3px)}
.px-curso{--c:#2F7BFF}.px-libro{--c:#D8B45A}.px-nrz{--c:#9B8CFF}.px-mentoria{--c:#C9D3E6;background:linear-gradient(180deg,#0E1830,#080E1A);border-color:#3A5EA8}
.px-sello{position:absolute;top:-13px;right:16px;padding:4px 10px;border-radius:99px;background:#C9D3E6;color:#04070D;font-size:12px;font-weight:700}
.px-card h3{margin:0;min-height:2.5em;font-family:Sora,sans-serif;font-size:19px;line-height:1.25;color:#EEF3FC}
.px-precio{margin:12px 0 0;color:#A3B0C9;font-size:14px}.px-precio b{font-family:Sora,sans-serif;font-size:32px;color:#EEF3FC;letter-spacing:-.02em}
.px-curso .px-precio b{color:#3DDC97}
.px-desc{margin:12px 0 0;font-size:15px;line-height:1.5;color:#A3B0C9}
.px-card ul{list-style:none;margin:16px 0 22px;padding:16px 0 0;border-top:1px solid #18233A;display:grid;gap:9px;font-size:14.5px;color:#C9D3E6}
.px-card li{position:relative;padding-left:24px}.px-card li::before{content:"";position:absolute;left:2px;top:.42em;width:10px;height:5px;border-left:2px solid var(--c);border-bottom:2px solid var(--c);transform:rotate(-45deg)}
.px-card .nx-btn{margin-top:auto;justify-content:center;padding:14px 16px}
.px-mini{margin:18px 0 0;font-size:13.5px;color:#7F8CA8}
.px-dets{margin-top:22px;max-width:860px;border-top:1px solid #18233A}
.px-dets details{border-bottom:1px solid #18233A}
.px-dets summary{display:flex;justify-content:space-between;gap:16px;align-items:center;min-height:56px;padding:6px 0;cursor:pointer;list-style:none;font-weight:600;font-size:17px;color:#EEF3FC}
.px-dets summary::-webkit-details-marker{display:none}.px-dets summary::after{content:"+";font-size:22px;font-weight:400;color:#7FB0FF}
.px-dets details[open] summary::after{content:"–"}
.px-dets p{margin:0 0 18px;max-width:720px;font-size:16px;line-height:1.55;color:#A3B0C9}.px-dets a{color:#7FB0FF}
.px-risk{margin:26px 0 0;max-width:860px;font-size:13.5px;color:#7F8CA8}
.px-bar{display:none}
@media (max-width:1100px){.px-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){
.px-in{padding:0 20px}.px-hero{padding:28px 0 4px}.px-hero h1{font-size:30px}.px-lead{font-size:16px}
.px-prods{padding:28px 0 44px}.px-faq{padding:44px 0}
.px-grid{grid-template-columns:1fr;gap:14px}.px-card{padding:20px 18px 18px}.px-card h3{min-height:0}.px-precio b{font-size:28px}.px-card ul{margin:14px 0 18px;padding-top:14px}
.px-dets summary{font-size:16px}
.px-bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:60;padding:0 8px env(safe-area-inset-bottom,0px);background:rgba(4,7,13,.95);border-top:1px solid #18233A;backdrop-filter:blur(10px);font-family:Inter,system-ui,sans-serif}
.px-bar a{flex:1;padding:15px 4px;text-align:center;color:#C9D3E6;text-decoration:none;font-weight:600;font-size:14.5px}
.nx-wa{bottom:calc(64px + env(safe-area-inset-bottom,0px))!important}
.nx-pie{padding-bottom:calc(140px + env(safe-area-inset-bottom,0px))!important}
}
</style>
'''


def aplicar(tp):
    """Recibe el texto de la plantilla y devuelve (plantilla de precios, css, html extra del body)."""
    w = lambda s: f'#nx-app div:has(>{s}):not(:has(>.nx-top))'
    raiz = '#nx-app div:has(>.nx-top)>'
    for s, destino in FUERA.items():
        tp = tp.replace(f'href="#{s}"', f'href="{destino}"')
    wa = re.search(r'<a class="([^"]*)" href="https://wa\.me/[^"]*"[^>]*>(?:<svg[^\n]*?</svg>)?Hablar con John</a>', tp)
    cab = re.search(r'(<span style="color: #7F8CA8">\d+ /</span> )Productos y precios(</p><h2 style="[^"]*">)Tu mejor precio está en el largo plazo\.</h2>', tp)
    cambios = (('Afiliarte no tiene costo.', '<span id="afiliados"></span>Tu afiliación también puede generar beneficios.'),
               ('La Academia en tu celular.', 'Mucho más que una academia de trading.'),
               ('afi: 3, plan: 3', 'afi: 0, plan: 0'))
    assert wa and cab and tp.count(MARCA) == 1 and all(tp.count(a) == 1 for a, _ in cambios), 'La plantilla cambió: revisar precios_pagina.py'
    assert all(p[2] == 'Gratis' or p[2] in tp for p in PRODUCTOS), 'Un precio de las tarjetas no coincide con la plantilla'
    tp = tp.replace(cab.group(0), 'Paquetes completos y descuentos' + cab.group(2) + 'Obtén más beneficios pagando menos.</h2>')
    for a, b in cambios:
        tp = tp.replace(a, b)
    tp = re.sub(r'<span style="color: #7F8CA8">\d+ /</span> ', '', tp)
    tp = tp.replace(MARCA, _bloques().replace('__SEC__', wa.group(1)) + MARCA)
    ocultar = ','.join(['#inicio', '.nx-ticker', '.nx-eco', '.nx-pilares', '#curso', '#test', '#investigacion', '#peg', '#comunidad', '#equipo', '#preguntas', '#fundador', '.nx-retos']
                       + [w(s) for s in ('#curso', '#test', '#investigacion', '#peg', '#comunidad', '#equipo', '#preguntas', '#fundador', '.nx-ticker')])
    orden = ''.join(f'{w(s)},{raiz}{s}{{order:{n}}}' for s, n in (('#precios', 3), ('#academia', 4), ('.nx-pie', 9)))
    return tp, CSS.replace('__OCULTAR__', ocultar).replace('__ORDEN__', orden), CUERPO
