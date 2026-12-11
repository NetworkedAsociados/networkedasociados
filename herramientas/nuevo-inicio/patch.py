#!/usr/bin/env python3
"""Aplica las mejoras del sitio sobre una copia del diseño aprobado (no toca el lienzo)."""
import re, sys

SRC, OUT = sys.argv[1], sys.argv[2]
t = open(SRC, encoding='utf-8').read()


def rep(old, new, count=1):
    global t
    n = t.count(old)
    assert n == count, (old[:80], n)
    t = t.replace(old, new)


MONO = "font-family: 'JetBrains Mono', ui-monospace, monospace"
ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
COM = 'https://comunidad.networkedasociados.com/'
WA = 'https://wa.me/573102173493?text=Hola%20John%2C%20vengo%20de%20la%20p%C3%A1gina%20de%20Networked%20Asociados%20y%20quiero%20informaci%C3%B3n.'
CHAT = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.4-4A8 8 0 1 1 20 11.500z"/></svg>'


def lbl(txt):
    return f'<p style="margin: 0 0 14px; {MONO}; font-size: 13px; letter-spacing: 0.08em; text-transform: uppercase; color: #7FB0FF"><span style="color: #7F8CA8">00 /</span> {txt}</p>'


def h2(txt):
    return f'<h2 style="margin: 0; font-family: Sora, sans-serif; font-size: clamp(32px, 3.3vw, 46px); line-height: 1.08; letter-spacing: -0.02em">{txt}</h2>'


def ico(path, size=26):
    return (f'<span class="nx-ico" style="width: 52px; height: 52px; border-radius: 13px; display: flex; align-items: center; justify-content: center; color: #7FB0FF; '
            f'background: linear-gradient(135deg, rgba(47, 123, 255, 0.24), rgba(92, 200, 255, 0.08)); border: 1px solid #2A3A5E">'
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg></span>')


# ---------- estilos ----------
rep('@media (max-width:860px){.nx-top{position:static!important}}\n', '')
rep('.nx-photo img{transition:transform .6s cubic-bezier(.2,.7,.2,1)}', '''.nx-menu{display:flex;align-items:center;gap:4px 26px;flex-wrap:wrap}
.nx-burger{display:none;align-items:center;justify-content:center;width:46px;height:46px;border-radius:10px;border:1px solid #2A3A5E;background:rgba(12,19,34,.7);color:#EEF3FC;cursor:pointer}
@media (max-width:860px){.nx-burger{display:inline-flex}.nx-menu{display:none;flex-basis:100%;flex-direction:column;align-items:stretch;gap:0;padding:6px 0 14px}.nx-menu[data-open="true"]{display:flex}.nx-menu .nx-nav{padding:14px 4px;font-size:17px;border-bottom:1px solid #18233A}.nx-menu .nx-nav::after{display:none}.nx-menu .nx-btn{margin-top:14px;justify-content:center}}
@media (max-width:860px){.nx-top>div{padding-left:16px!important;padding-right:16px!important}}
@media (max-width:520px){.nx-top>div>a>span{font-size:15px!important;letter-spacing:.04em!important}.nx-wa{padding:0;width:54px;height:54px;justify-content:center}.nx-wa span{display:none}}
.nx-gold{border:1px solid rgba(200,160,74,.8);background:rgba(200,160,74,.10);color:#E8CF9A}
.nx-gold:hover{border-color:#E8CF9A;color:#E8CF9A;box-shadow:0 0 28px -8px rgba(200,160,74,.8)}
.nx-wa{position:fixed;right:18px;bottom:18px;z-index:40;display:inline-flex;align-items:center;gap:10px;padding:13px 18px;border-radius:999px;background:#1FAF5A;color:#04170C;font-weight:700;text-decoration:none;box-shadow:0 14px 40px -12px rgba(31,175,90,.9);transition:transform .2s}
.nx-wa:hover{color:#04170C;transform:translate3d(0,-2px,0)}
.nx-faq{border-top:0}
.nx-resumen{display:none}
@media (max-width:760px){.nx-resumen{display:block}.nx-more[data-open="false"]{display:none}}
.nx-photo img{transition:transform .6s cubic-bezier(.2,.7,.2,1)}''')

# ---------- menú (hamburguesa en celular) ----------
rep('''<a class="nx-nav" href="#curso">Aprende gratis</a>
<a class="nx-nav" href="#investigacion">Investigación</a>
<a class="nx-nav" href="#precios">Herramientas</a>
<a class="nx-nav" href="#fundador">Sobre Networked</a>
<a class="nx-nav" href="https://comunidad.networkedasociados.com/">Iniciar sesión</a>
<a class="nx-btn nx-primary" href="#comunidad" style="padding: 11px 18px; font-size: 15px">Únete al equipo</a>''',
    '''<button type="button" class="nx-burger" aria-label="Abrir o cerrar el menú" aria-expanded="{{ menuOpen }}" onClick="{{ toggleMenu }}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<div class="nx-menu" data-open="{{ menuOpen }}" onClick="{{ closeMenu }}">
<a class="nx-nav" href="#curso">Aprende gratis</a>
<a class="nx-nav" href="#investigacion">Investigación</a>
<a class="nx-nav" href="#academia">Herramientas</a>
<a class="nx-nav" href="#precios">Precios</a>
<a class="nx-nav" href="#fundador">Sobre Networked</a>
<a class="nx-nav" href="https://comunidad.networkedasociados.com/">Iniciar sesión</a>
<a class="nx-btn nx-primary" href="#equipo" style="padding: 11px 18px; font-size: 15px">Únete al equipo</a>
</div>''')
rep('alt="" style="width: 50px; height: 42px', 'alt="Logo de Networked Asociados" style="width: 50px; height: 42px')
rep('alt="" style="width: 44px; height: 37px', 'alt="Logo de Networked Asociados" style="width: 44px; height: 37px')

# ---------- portada: botón del test ----------
rep('<a class="nx-btn nx-ghost" href="#comunidad" style="padding: 15px 24px">Conoce el equipo Networked</a>',
    f'<a class="nx-btn nx-gold" href="{COM}test" style="padding: 15px 24px">Hacer el test gratis</a>\n'
    '<a class="nx-btn nx-ghost" href="#comunidad" style="padding: 15px 24px">Conoce el equipo Networked</a>')

# ---------- sección: Test Psicotrading (después del curso) ----------
areas = [('Disciplina y plan', '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/>'),
         ('Manejo de la pérdida', '<path d="M12 3.5l7 2.800v5.200c0 4.300-2.900 7.400-7 9-4.100-1.600-7-4.700-7-9V6.300z"/><path d="M9 12l2.200 2.200L15 10.200"/>'),
         ('Codicia y FOMO', '<path d="M3 17l5.500-5.500 4 4L21 7"/><path d="M15 7h6v6"/>'),
         ('Paciencia y estrés', '<path d="M7 3.500h10M7 20.500h10M8 3.500c0 4.500 8 4.500 8 8.500s-8 4-8 8.500M16 3.500c0 4.500-8 4.500-8 8.500s8 4 8 8.500"/>')]
cards = ''.join(f'<div class="nx-card" onMouseMove="{{{{ spot }}}}" style="padding: 22px">{ico(p)}<div style="margin-top: 16px; {MONO}; font-size: 13px; letter-spacing: 0.08em; text-transform: uppercase; color: #7F8CA8">Área {i + 1}</div><div style="margin-top: 6px; font-family: Sora, sans-serif; font-weight: 700; font-size: 19px; line-height: 1.25">{n}</div></div>\n' for i, (n, p) in enumerate(areas))
test = f'''<div style="border-top: 1px solid #18233A"><div class="nx-beam" aria-hidden="true"></div><div id="test" style="max-width: 1240px; margin: 0 auto; padding: 96px 32px; display: flex; gap: 56px; flex-wrap: wrap; align-items: center; scroll-margin-top: 70px">
<div class="nx-rv" style="flex: 1 1 420px; min-width: 0">
{lbl('Test Psicotrading')}
{h2('¿Cómo está tu mente de trader?')}
<p style="margin: 20px 0 0; color: #C9D3E6">Haz el Test Psicotrading gratis: 20 preguntas, sin crear cuenta. Te muestra tu nivel en 4 áreas.</p>
<p style="margin: 14px 0 0; color: #A3B0C9; font-size: 15px">En el sistema PEG, la psicología pesa el 70 %. Por eso el primer paso es saber cómo estás hoy.</p>
<a class="nx-btn nx-primary" href="{COM}test" style="margin-top: 28px; padding: 15px 24px">Hacer el test gratis{ARROW}</a>
</div>
<div class="nx-rv" style="flex: 1 1 520px; min-width: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(230px, 100%), 1fr)); gap: 14px">
{cards}</div>
</div></div>

'''
rep('<div style="background: #070C16; border-bottom: 1px solid #18233A"><div class="nx-beam" aria-hidden="true"></div><div id="investigacion"',
    test + '<div style="background: #070C16; border-top: 1px solid #18233A; border-bottom: 1px solid #18233A"><div class="nx-beam" aria-hidden="true"></div><div id="investigacion"')

# ---------- secciones: la Academia en tu celular y cómo entrar al equipo (antes de precios) ----------
caps = ''.join(f'<figure style="margin: 0"><div style="border-radius: 14px; overflow: hidden; border: 1px solid #1B2740; background: #080D18; box-shadow: 0 30px 80px -50px #2F7BFF"><img src="__BASE__assets/academia/{f}.jpg" alt="{alt}" width="1280" height="{h}" loading="lazy" style="display: block; width: 100%; height: auto"></div><figcaption style="margin-top: 12px; font-family: Sora, sans-serif; font-weight: 700; font-size: 18px">{n}<span style="display: block; margin-top: 2px; font-family: Inter, system-ui, sans-serif; font-weight: 400; font-size: 14px; color: #A3B0C9">{d}</span></figcaption></figure>\n'
               for f, h, n, d, alt in [
                   ('bitacora', 596, 'Bitácora', 'Tu racha y el resultado de cada día', 'Pantalla de la bitácora de la Academia: calendario del mes, días de racha y resultado del mes'),
                   ('feed-nrz', 628, 'Feed Social NRZ', 'Entradas compartidas por el equipo', 'Pantalla del Feed Social NRZ de la Academia: compartir entrada, racha y premios del mes'),
                   ('chat', 602, 'Chat del equipo', 'Anuncios del mentor y chat general', 'Pantalla del chat de la Academia, con los nombres de los miembros difuminados'),
                   ('programas', 665, 'Programas', 'Programas Premium y programa de afiliados', 'Pantalla de Programas de la Academia: Mentoría y seguimiento, NRZ, Libro y programa de afiliados')])
pasos = [('Regístrate gratis', 'Crea tu cuenta en la Academia y haz el curso gratuito.'),
         ('Presenta el examen de admisión', 'El examen no tiene costo.'),
         ('Tu mentor te da acceso', 'Tu mentor revisa tu solicitud y te da acceso.')]
pasos_html = ''.join(f'<div class="nx-card" onMouseMove="{{{{ spot }}}}" style="padding: 26px 24px"><div style="font-family: Sora, sans-serif; font-weight: 700; font-size: 44px; line-height: 1; color: #2F7BFF">{i + 1}</div><div style="margin-top: 18px; font-family: Sora, sans-serif; font-weight: 700; font-size: 20px; line-height: 1.25">{a}</div><p style="margin: 8px 0 0; color: #A3B0C9; font-size: 15px">{b}</p></div>\n' for i, (a, b) in enumerate(pasos))
antes = f'''<div id="academia" style="max-width: 1240px; margin: 0 auto; padding: 96px 32px; scroll-margin-top: 70px">
<div class="nx-rv" style="display: flex; gap: 32px; flex-wrap: wrap; align-items: flex-end; justify-content: space-between">
<div style="max-width: 640px">{lbl('La Academia')}{h2('La Academia en tu celular.')}</div>
<p style="margin: 0; color: #A3B0C9; font-size: 15px; max-width: 380px">Se instala como app en el celular o en el computador, gratis.</p>
</div>
<div class="nx-rv" style="margin-top: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 28px 22px">
{caps}</div>
</div>

<div style="border-top: 1px solid #18233A; background: #070C16"><div class="nx-beam" aria-hidden="true"></div><div id="equipo" style="max-width: 1240px; margin: 0 auto; padding: 96px 32px; scroll-margin-top: 70px">
<div class="nx-rv" style="display: flex; gap: 32px; flex-wrap: wrap; align-items: flex-end; justify-content: space-between">
<div style="max-width: 640px">{lbl('Cómo entrar al equipo')}{h2('Tres pasos para entrar al equipo.')}</div>
<p style="margin: 0; color: #C9D3E6; font-size: 16px; max-width: 380px">No es una compra automática: es un equipo con admisión.</p>
</div>
<div class="nx-rv" style="margin-top: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr)); gap: 14px">
{pasos_html}</div>
<div class="nx-rv" style="margin-top: 28px; display: flex; gap: 14px; flex-wrap: wrap; align-items: center"><a class="nx-btn nx-primary" href="{COM}" style="padding: 15px 24px">Crear mi cuenta gratis{ARROW}</a><a class="nx-btn nx-ghost" href="#precios" style="padding: 15px 24px">Ver precios</a></div>
</div></div>

'''
PRE = '<div id="precios" style="max-width: 1240px; margin: 0 auto; padding: 96px 32px; scroll-margin-top: 70px">'
rep(PRE, antes + '<div style="border-top: 1px solid #18233A">' + PRE)

# ---------- precios: resumen para celular ----------
PROD = '<div class="nx-rv" style="margin-top: 44px">\n<h3 style="margin: 0; font-family: Sora, sans-serif; font-size: 26px; letter-spacing: -0.01em">Productos</h3>'
resumen = f'''<div class="nx-resumen" style="margin-top: 28px"><div style="padding: 20px; border: 1px solid #1B2740; border-radius: 14px; background: #080D18">
<p style="margin: 0; color: #C9D3E6"><b style="color: #2FD98F">Gratis:</b> curso, investigación, examen de admisión, registro de perfil y bitácora, y afiliación.</p>
<p style="margin: 10px 0 0; color: #C9D3E6">Comunidad y mentoría: 199 USD al mes. Plantilla NRZ: 49 USD. Libro y sistema de ejercicios: 25 USD.</p>
<p style="margin: 10px 0 0; color: #C9D3E6">Networked Complete en campaña de lanzamiento: hasta 60 % de descuento.</p>
<button type="button" class="nx-pill" aria-expanded="{{{{ planesOpen }}}}" onClick="{{{{ togglePlanes }}}}" style="margin-top: 16px; min-height: 48px; width: 100%; border-radius: 10px; font-size: 16px; font-weight: 600; color: #EEF3FC">{{{{ planesTxt }}}}</button>
</div></div>
<div class="nx-more" data-open="{{{{ planesOpen }}}}">
'''
rep(PROD, resumen + PROD)
rep('no se suma a otros descuentos.</p>\n</div>', 'no se suma a otros descuentos.</p>\n</div>\n</div></div>')

# ---------- precios: programa de afiliados (antes de la calculadora) ----------
fila = lambda a, b: f'<div style="display: flex; justify-content: space-between; gap: 16px; padding: 12px 0; border-bottom: 1px solid #18233A"><span>{a}</span><span style="font-family: Sora, sans-serif; font-weight: 700; white-space: nowrap">{b}</span></div>'
afil = f'''<div class="nx-rv" style="margin-top: 56px"><div class="nx-panel"><div style="padding: 28px 26px; display: flex; gap: 28px 56px; flex-wrap: wrap">
<div style="flex: 1 1 380px; min-width: 0">
<div style="{MONO}; font-size: 13px; letter-spacing: 0.08em; text-transform: uppercase; color: #E6EAF2">Programa de afiliados</div>
<h3 style="margin: 8px 0 0; font-family: Sora, sans-serif; font-size: 24px; line-height: 1.25">Afiliarte no tiene costo.</h3>
<p style="margin: 14px 0 0; color: #C9D3E6">Cuentas de fondeo y Brokers aliados son sin costo: te registras con los enlaces oficiales del equipo, cumples el mínimo de cada empresa y tu mentor te habilita.</p>
<a class="nx-btn nx-ghost" href="#investigacion" style="margin-top: 22px; padding: 14px 22px">Ver empresas con enlace de afiliado</a>
</div>
<div style="flex: 1 1 420px; min-width: 0">
<div style="{MONO}; font-size: 13px; letter-spacing: 0.08em; text-transform: uppercase; color: #7FB0FF">Beneficios por ser Afiliado del Equipo</div>
<p style="margin: 10px 0 12px; color: #A3B0C9; font-size: 15px">Descuentos en los programas Premium. En Networked Complete, según la duración del plan:</p>
<div style="border-top: 1px solid #18233A; font-size: 15px">
{fila('Empresa de fondeo afiliada', 'del 18 % al 50 %')}
{fila('Broker afiliado', 'del 22 % al 55 %')}
{fila('Broker + empresa de fondeo', 'del 25 % al 60 %')}
{fila('Plantilla NRZ, afiliados elegibles', 'hasta 50 %')}
</div>
</div>
</div></div></div>
'''
rep('Ver los combos</a></div></div>\n<div class="nx-rv" style="margin-top: 56px"><div class="nx-panel">',
    'Ver los combos</a></div></div>\n' + afil + '<div class="nx-rv" style="margin-top: 22px"><div class="nx-panel">')

# ---------- precios: claridad ----------
rep('<span style="color: #7F8CA8">Precios en USD</span></div>',
    '<span style="color: #7F8CA8">Precios en USD</span></div>\n<p style="margin: 12px 0 0; color: #C9D3E6; font-size: 15px">Tu descuento depende de dos cosas: tu afiliación y la duración del plan. El porcentaje que ves ya es el descuento total.</p>')
rep('<p style="margin: 8px 0 0; color: #FFC24B; font-size: 14px">Vigencia de la campaña y condiciones de renovación: [por definir]</p>',
    '<p style="margin: 8px 0 0; color: #A3B0C9; font-size: 14px">Campaña de lanzamiento vigente hasta el 28 de febrero de 2027. Al renovar, conservas tu precio de lanzamiento.</p>')
REGALO = '<span style="display: block; margin-top: 6px; color: #E8CF9A; font-weight: 600">El libro va de regalo</span>'
rep('flex: 1">Plantilla NRZ + libro y sistema de ejercicios</div>', 'flex: 1">Plantilla NRZ + libro y sistema de ejercicios' + REGALO + '</div>')
rep('flex: 1">Comunidad mensual + libro y sistema de ejercicios</div>', 'flex: 1">Comunidad mensual + libro y sistema de ejercicios' + REGALO + '</div>')
rep('199 USD al mes · <a href="#precios"', 'Solo comunidad y mentoría: 199 USD al mes · <a href="#precios"')
rep('<a class="nx-btn nx-primary" href="https://comunidad.networkedasociados.com/" style="padding: 14px 22px">Únete al equipo<svg',
    '<a class="nx-btn nx-primary" href="#equipo" style="padding: 14px 22px">Únete al equipo<svg')
rep('<a class="nx-btn nx-ghost" href="#investigacion" style="padding: 14px 22px">Ver empresas con enlace de afiliado</a>\n</div>\n</div>',
    f'<a class="nx-btn nx-ghost" href="{WA}" target="_blank" rel="noopener" style="padding: 14px 22px">{CHAT}Hablar con John</a>\n</div>\n</div>')

# ---------- retos públicos y preguntas frecuentes (antes del fundador) ----------
FUND = '<div style="border-top: 1px solid #18233A"><div class="nx-beam" aria-hidden="true"></div><div id="fundador"'
extra = f'''<div style="max-width: 1240px; margin: 0 auto; padding: 0 32px 96px"><div class="nx-rv"><div style="display: flex; gap: 14px 24px; flex-wrap: wrap; align-items: center; justify-content: space-between; padding: 22px 24px; border: 1px solid #1B2740; border-radius: 14px; background: #080D18"><div style="flex: 1 1 380px; min-width: 0"><div style="font-family: Sora, sans-serif; font-weight: 700; font-size: 20px">Retos públicos del equipo</div><p style="margin: 6px 0 0; color: #A3B0C9; font-size: 15px">Los retos del equipo son públicos. Puedes verlos en la Academia.</p></div><a class="nx-btn nx-ghost" href="{COM}retos" style="padding: 14px 22px">Ver los retos públicos</a></div></div></div>

<div style="border-top: 1px solid #18233A; background: #070C16"><div class="nx-beam" aria-hidden="true"></div><div id="preguntas" style="max-width: 920px; margin: 0 auto; padding: 96px 32px; scroll-margin-top: 70px">
<div class="nx-rv">{lbl('Preguntas frecuentes')}{h2('Preguntas frecuentes')}</div>
<div class="nx-rv" style="margin-top: 32px; border-top: 1px solid #18233A">
<sc-for list="{{{{ faqs }}}}" as="q" hint-placeholder-count="7"><div style="border-bottom: 1px solid #18233A"><button type="button" class="nx-row nx-faq" aria-expanded="{{{{ q.open }}}}" onClick="{{{{ q.toggle }}}}" style="display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 20px 6px; min-height: 64px"><span style="font-weight: 600; font-size: 18px">{{{{ q.p }}}}</span><svg class="nx-chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none; color: #7F8CA8"><path d="M9 6l6 6-6 6"/></svg></button><sc-if value="{{{{ q.open }}}}" hint-placeholder-val="{{{{ false }}}}"><div class="nx-swap" style="padding: 0 6px 22px"><p style="margin: 0; max-width: 760px; color: {{{{ q.color }}}}">{{{{ q.r }}}}</p></div></sc-if></div></sc-for>
</div>
</div></div>

'''
rep(FUND, extra + FUND)

# ---------- fundador: redes y video ----------
rep('<span class="nx-chrome">Trabajando en ti para crecer juntos.</span></p>',
    '''<span class="nx-chrome">Trabajando en ti para crecer juntos.</span></p>
<div style="margin-top: 22px; display: flex; gap: 10px; flex-wrap: wrap"><sc-for list="{{ redes }}" as="r" hint-placeholder-count="4"><a href="{{ r.url }}" target="_blank" rel="noopener" style="min-height: 44px; display: inline-flex; align-items: center; padding: 0 16px; border: 1px solid #223150; border-radius: 999px; color: #EEF3FC; text-decoration: none; font-size: 15px; font-weight: 500">{{ r.n }}</a></sc-for></div>
<sc-if value="{{ hayVideo }}" hint-placeholder-val="{{ false }}"><div style="margin-top: 28px; max-width: 560px; aspect-ratio: 16 / 9; border-radius: 14px; overflow: hidden; border: 1px solid #1B2740"><iframe src="{{ videoSrc }}" title="Video de presentación de John Hansen" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen style="width: 100%; height: 100%; border: 0; display: block"></iframe></div></sc-if>''')

# ---------- pie: enlaces legales y botón flotante de WhatsApp ----------
rep('esto no condiciona las evaluaciones.</span>',
    'esto no condiciona las evaluaciones.</span>\n<span style="flex: 1 1 100%; display: flex; gap: 6px 28px; flex-wrap: wrap"><a href="__BASE__legal/privacidad.html" style="padding: 10px 0">Política de privacidad</a><a href="__BASE__legal/condiciones.html" style="padding: 10px 0">Términos y condiciones</a><a href="__BASE__legal/reembolsos.html" style="padding: 10px 0">Política de reembolsos</a></span>')
PIE = '<div style="border-top: 1px solid #18233A; background: #03060B">'
rep(PIE, f'<a class="nx-wa" href="{WA}" target="_blank" rel="noopener" aria-label="Hablar con John por WhatsApp">{CHAT}<span>WhatsApp</span></a>\n' + PIE)
rep('padding: 40px 32px; display: flex; gap: 24px 40px;', 'padding: 40px 32px 96px; display: flex; gap: 24px 40px;')

# ---------- numeración de secciones ----------
n = [0]


def num(m):
    n[0] += 1
    return f'<span style="color: #7F8CA8">{n[0]:02d} /</span>'


t = re.sub(r'<span style="color: #7F8CA8">\d\d /</span>', num, t)
open(OUT, 'w', encoding='utf-8').write(t)
print('patched', n[0], 'secciones')
