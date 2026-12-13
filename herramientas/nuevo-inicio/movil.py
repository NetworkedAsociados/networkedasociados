"""Ajustes para celular: pagina.src.html -> pagina.movil.html (se aplica después de patch.py)."""
import re, sys
SRC, OUT = sys.argv[1], sys.argv[2]
t = open(SRC, encoding='utf-8').read()

def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- ganchos de clase ---
rep('<div class="nx-in" style="display: flex; gap: 14px; flex-wrap: wrap; margin-top: 36px; animation-delay: 0.24s">',
    '<div class="nx-in nx-cta" style="display: flex; gap: 14px; flex-wrap: wrap; margin-top: 36px; animation-delay: 0.24s">')
rep('<div class="nx-in" style="margin-top: 52px; display: grid;', '<div class="nx-in nx-stats" style="margin-top: 52px; display: grid;')
rep('<div style="max-width: 1240px; margin: 0 auto; padding: 72px 32px 0; display: grid;', '<div class="nx-pilares" style="max-width: 1240px; margin: 0 auto; padding: 72px 32px 0; display: grid;')
rep('<div style="display: grid; grid-template-columns: 1.7fr 1.2fr 1.9fr 190px 24px; gap: 16px; padding: 14px 22px;', '<div class="nx-thead" style="display: grid; grid-template-columns: 1.7fr 1.2fr 1.9fr 190px 24px; gap: 16px; padding: 14px 22px;')
rep('<div class="nx-rv" style="margin-top: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 28px 22px">',
    '<p class="nx-solo-cel" style="margin: 22px 0 0; color: #A3B0C9; font-size: 14px">Desliza para ver las 4 pantallas. Toca una para ampliarla.</p>\n<div class="nx-rv nx-shots" style="margin-top: 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 28px 22px">')
rep('<div class="nx-rv" style="margin-top: 28px; display: flex; gap: 14px; flex-wrap: wrap; align-items: center"><a class="nx-btn nx-primary" href="https://comunidad.networkedasociados.com/" style="padding: 15px 24px">Crear mi cuenta',
    '<div class="nx-rv nx-cta" style="margin-top: 28px; display: flex; gap: 14px; flex-wrap: wrap; align-items: center"><a class="nx-btn nx-primary" href="https://comunidad.networkedasociados.com/" style="padding: 15px 24px">Crear mi cuenta')
rep('<div style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 24px">\n<a class="nx-btn nx-primary" href="#equipo"',
    '<div class="nx-cta" style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 24px">\n<a class="nx-btn nx-primary" href="#equipo"')
rep('<div style="max-width: 1240px; margin: 0 auto; padding: 0 32px 96px">', '<div class="nx-retos" style="max-width: 1240px; margin: 0 auto; padding: 0 32px 96px">')
rep('<div style="max-width: 1240px; margin: 0 auto; padding: 40px 32px 96px;', '<div class="nx-pie" style="max-width: 1240px; margin: 0 auto; padding: 40px 32px 96px;')
rep('<div style="padding: 26px 26px 28px">', '<div class="nx-pad" style="padding: 26px 26px 28px">')
rep('class="nx-swap" style="padding: 28px 26px 30px;', 'class="nx-swap nx-pad" style="padding: 28px 26px 30px;')
rep('<div style="padding: 28px 26px; display: flex; gap: 28px 56px; flex-wrap: wrap">', '<div class="nx-pad" style="padding: 28px 26px; display: flex; gap: 28px 56px; flex-wrap: wrap">')

# --- capturas de la Academia: tocar para ampliar ---
t, n = re.subn(r'(<img src="(__BASE__assets/academia/[a-z-]+\.jpg)"[^>]*>)',
               r'<a href="\2" target="_blank" rel="noopener" aria-label="Ampliar la imagen" style="display: block">\1</a>', t)
assert n == 4, n
# --- imágenes: carga diferida de la foto y del logo del pie ---
t, n = re.subn(r'(<img (?![^>]*loading=)[^>]*alt="(?!Logo de Networked Asociados" style="width: 50px)[^"]*"[^>]*)>', r'\1 loading="lazy" decoding="async">', t)
print('img lazy añadidos:', n)

# --- auditoría dic 2026: mensaje central, ecosistema conectado y enlaces del pie ---
rep('animation-delay: 0.16s">Aprende, investiga,',
    'animation-delay: 0.16s"><strong style="display: block; margin-bottom: 10px; color: #EEF3FC; font-weight: 600">No necesitas otra estrategia. Necesitas convertirte en un mejor trader.</strong>Aprende, investiga,')
rep('<div class="nx-pilares" style="max-width: 1240px; margin: 0 auto; padding: 72px 32px 0; display: grid;',
    '<div class="nx-eco" style="max-width: 1240px; margin: 0 auto; padding: 72px 32px 0"><div class="nx-rv" style="max-width: 760px">'
    '<div style="font-family: \'JetBrains Mono\', monospace; font-size: 13px; letter-spacing: 0.14em; color: #7FB0FF">EL ECOSISTEMA NETWORKED</div>'
    '<h2 style="margin: 14px 0 0; font-family: Sora, sans-serif; font-size: clamp(28px, 2.8vw, 38px); line-height: 1.12; letter-spacing: -0.02em">Un solo proceso, no productos sueltos.</h2>'
    '<p style="margin: 14px 0 0; color: #A3B0C9; font-size: 17px">Cada herramienta prepara la siguiente: aprendes gratis, investigas dónde operar, mides tu evolución con el método PEG y, si lo decides, te postulas al equipo. Puedes empezar sin comprar nada.</p></div></div>\n'
    '<div class="nx-pilares" style="max-width: 1240px; margin: 0 auto; padding: 32px 32px 0; display: grid;')
LNK = '<a href="%s" style="display: inline-block; margin-top: 14px; padding: 6px 0; font-weight: 600; font-size: 14px; color: #7FB0FF; text-decoration: none">%s →</a>'
for h3, href, txt in (('Aprender', '#curso', 'Ir al curso'), ('Investigar', '#investigacion', 'Ver la investigación'), ('Evolucionar', '#peg', 'Conocer el método PEG'), ('Conectar', '#equipo', 'Cómo entrar al equipo')):
    t, n = re.subn(r'(>%s</h3><p[^>]*>[^<]*</p>)' % h3, lambda m: m.group(1) + LNK % (href, txt), t); assert n == 1, (h3, n)
EXP = ''.join('<a href="__BASE__%s" style="padding: 10px 0">%s</a>' % x for x in (('brokers/', 'Brokers'), ('fondeo/', 'Empresas de fondeo'), ('zona-de-peligro/', 'Zona de peligro'), ('libro/', 'Libro'), ('aplicaciones/', 'Aplicaciones'), ('contenido/', 'Contenido'), ('legal/afiliados.html', 'Aviso de afiliados')))
rep('<span style="flex: 1 1 100%; display: flex; gap: 6px 28px; flex-wrap: wrap"><a href="__BASE__legal/privacidad.html"',
    '<nav aria-label="Secciones del sitio" style="flex: 1 1 100%; display: flex; gap: 6px 28px; flex-wrap: wrap; font-weight: 600; color: #C9D3E6">' + EXP + '</nav>\n'
    '<span style="flex: 1 1 100%; display: flex; gap: 6px 28px; flex-wrap: wrap"><a href="__BASE__legal/privacidad.html"')

CSS = r'''
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
a,button{-webkit-tap-highlight-color:transparent}
.nx-solo-cel{display:none}
@media (hover:none){.nx-opt:hover,.nx-card:hover,.nx-route:hover,.nx-wa:hover,.nx-btn:hover{transform:none!important}.nx-photo:hover img{transform:none}}
@media (max-width:520px){.nx-wa{padding:0!important;width:56px;height:56px;right:14px;bottom:calc(14px + env(safe-area-inset-bottom,0px))}}
@media (max-width:820px){
#curso .nx-panel a{display:inline-flex;align-items:center;min-height:40px}
#comunidad a[href="#precios"]{display:inline-block;padding:9px 0}
#investigacion .nx-panel>div{overflow-x:visible!important}
#investigacion .nx-panel>div>div{min-width:0!important}
.nx-thead{display:none!important}
#investigacion .nx-row{grid-template-columns:auto minmax(0,1fr) 84px 18px!important;gap:4px 10px!important;padding:13px 14px!important;min-height:0!important}
#investigacion .nx-row>span:nth-child(1){grid-column:1 / span 2;grid-row:1;font-size:17px!important}
#investigacion .nx-row>span:nth-child(2){grid-column:1;grid-row:2;font-size:13.5px}
#investigacion .nx-row>span:nth-child(3){grid-column:2 / -1;grid-row:2;font-size:13.5px!important;align-items:baseline!important;gap:7px!important;line-height:1.35}
#investigacion .nx-row>span:nth-child(4){grid-column:3;grid-row:1;gap:8px!important}
#investigacion .nx-row>span:nth-child(4)>span:last-child{width:auto!important;font-size:18px!important}
#investigacion .nx-row>svg{grid-column:4;grid-row:1}
#investigacion .nx-swap{padding:2px 14px 16px!important}
.nx-more .nx-card a{display:inline-block;padding:10px 0}
}
@media (max-width:640px){
.nx-solo-cel{display:block}
#curso,#test,#investigacion,#peg,#comunidad,#academia,#equipo,#precios,#preguntas,#fundador{padding:52px 20px!important;gap:30px!important}
#inicio>div:last-child{padding:36px 20px 44px!important;gap:32px!important}
#inicio h1{font-size:35px!important}
#inicio h1+p{font-size:17px!important;margin-top:20px!important}
h2{font-size:28px!important}
.nx-cta{flex-direction:column;align-items:stretch!important;gap:10px!important}
.nx-cta .nx-btn{justify-content:center;box-sizing:border-box;width:100%}
#inicio .nx-cta{margin-top:26px!important}
.nx-stats{margin-top:30px!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;column-gap:12px}
.nx-stats>div{padding:18px 0 0!important}
.nx-stats>div>div:first-child{font-size:28px!important}
.nx-stats>div>div:first-child>span:last-child{font-size:13px!important;margin-left:5px!important}
.nx-stats>div>div:last-child{font-size:12.5px!important;line-height:1.35;margin-top:4px!important}
#inicio .nx-route{padding:12px 14px!important;gap:12px}
.nx-eco{padding:44px 20px 0!important}
.nx-eco p{font-size:16px!important}
.nx-pilares{padding:22px 20px 0!important;grid-template-columns:1fr 1fr!important;gap:10px!important}
.nx-pilares .nx-card{padding:16px 14px 18px!important}
.nx-pilares svg{width:24px;height:24px}
.nx-pilares h3{font-size:17px!important;margin:12px 0 6px!important}
.nx-pilares p{font-size:13.5px!important;line-height:1.45}
#curso .nx-panel>div{padding:18px 16px!important}
#curso .nx-panel h3{font-size:21px!important}
#test>.nx-rv:last-child,#comunidad>.nx-rv:last-child{grid-template-columns:1fr 1fr!important;gap:10px!important}
#test .nx-card,#comunidad .nx-card{padding:16px 14px!important}
#test .nx-card .nx-ico{width:42px!important;height:42px!important}
#test .nx-card>div:nth-of-type(1){margin-top:12px!important;font-size:12px!important}
#test .nx-card>div:nth-of-type(2){font-size:16px!important}
#comunidad .nx-card>div:nth-of-type(1){margin-top:12px!important;font-size:15.5px!important;line-height:1.25}
#comunidad .nx-card>div:nth-of-type(2){font-size:13px!important;line-height:1.4}
#peg>.nx-rv:last-child{gap:22px!important}
#peg>.nx-rv:last-child>div:first-child{width:230px!important;height:230px!important}
#peg svg.nx-arcs{width:230px;height:230px}
.nx-shots{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px!important;margin:16px -20px 0!important;padding:0 20px 10px;scrollbar-width:none;-webkit-overflow-scrolling:touch;animation:none!important}
.nx-shots::-webkit-scrollbar{display:none}
.nx-shots>figure{flex:0 0 86%;scroll-snap-align:center}
#equipo .nx-card{display:grid!important;grid-template-columns:40px minmax(0,1fr);column-gap:14px;padding:18px 16px!important}
#equipo .nx-card>div:first-child{font-size:34px!important;grid-row:1 / span 2}
#equipo .nx-card>div:nth-child(2){margin-top:0!important;font-size:18px!important}
#equipo .nx-card>p{grid-column:2;margin-top:4px!important}
.nx-pad{padding:20px 16px 22px!important}
.nx-prod>.nx-card,.nx-incl>.nx-card{display:grid!important;grid-template-columns:44px minmax(0,1fr) auto;column-gap:12px;align-items:center;padding:14px!important}
.nx-prod>.nx-card>.nx-ico,.nx-incl>.nx-card>.nx-ico{width:44px!important;height:44px!important;grid-column:1;grid-row:1 / span 2;align-self:start}
.nx-prod>.nx-card>div:nth-of-type(1),.nx-incl>.nx-card>div:nth-of-type(1){grid-column:2;grid-row:1;margin-top:0!important;font-size:16px!important}
.nx-prod>.nx-card>div:nth-of-type(2),.nx-incl>.nx-card>div:nth-of-type(2){grid-column:2;grid-row:2;margin-top:2px!important;font-size:13px!important;line-height:1.4}
.nx-prod>.nx-card>div:nth-of-type(3),.nx-incl>.nx-card>div:nth-of-type(3){grid-column:3;grid-row:1 / span 2;display:block!important;margin:0!important;padding:0!important;border:0!important;font-size:18px!important;text-align:right;white-space:nowrap}
.nx-prod>.nx-card>div:nth-of-type(3)>span:first-child:not(:last-child){font-size:18px!important}
.nx-prod>.nx-card>div:nth-of-type(3)>span:last-child:not(:first-child){display:block;font-size:12px!important;font-weight:500;margin:4px 0 0!important}
.nx-incl>.nx-card>div:nth-of-type(3)>span:first-child{display:block;font-size:12px!important;margin-bottom:3px}
.nx-incl>.nx-card>div:nth-of-type(3)>span:last-child{font-size:17px!important}
.nx-opt{display:grid!important;grid-template-columns:minmax(0,1fr) auto;column-gap:12px;padding:16px!important}
.nx-opt>span:nth-child(1){grid-column:1;grid-row:1;flex-wrap:wrap}
.nx-opt>span:nth-child(2){grid-column:2;grid-row:1 / span 2;margin-top:0!important;flex-direction:column;flex-wrap:nowrap!important;align-items:flex-end!important;gap:2px!important;align-self:start}
.nx-opt>span:nth-child(2)>span:first-child{font-size:27px!important}
.nx-opt>span:nth-child(2)>span:last-child{font-size:12.5px!important}
.nx-opt>span:nth-child(3){grid-column:1;grid-row:2;min-height:0!important;margin-top:4px!important;font-size:13px!important;line-height:1.4}
.nx-opt>span:nth-child(4){grid-column:1 / -1;margin-top:10px!important}
.nx-opt>span:nth-child(5){grid-column:1 / -1;margin-top:10px!important;padding-top:10px!important}
.nx-retos{padding:0 20px 52px!important}
.nx-pie{padding:32px 20px calc(92px + env(safe-area-inset-bottom,0px))!important}
}
'''
rep('</style>\n</helmet>', CSS + '</style>\n</helmet>')
open(OUT, 'w', encoding='utf-8').write(t)
print('ok', len(t))
