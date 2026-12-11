#!/usr/bin/env python3
"""Convierte la fuente de la página (formato del lienzo, ya con las mejoras del sitio)
en la plantilla HTML independiente que usa build.py."""
import re, sys

SRC, LOGIC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
t = open(SRC, encoding='utf-8').read()

css = re.search(r'<helmet>.*?<style>\n(.*?)</style>\s*</helmet>', t, re.S).group(1)
body = t[t.index('</helmet>') + len('</helmet>'):t.index('</x-dc>')].strip()


def rep(old, new, count=1):
    global body
    n = body.count(old)
    assert n >= 1 and (count is None or n == count), (old[:70], n)
    body = body.replace(old, new)


rep('onClick="{{', 'data-on-click="{{', None)
rep('onMouseMove="{{', 'data-on-mousemove="{{', None)
rep('onMouseLeave="{{', 'data-on-mouseleave="{{', None)
rep(' key="{{', ' data-key="{{', None)
rep(' ref="{{', ' data-ref="{{', None)
body = re.sub(r' hint-placeholder-(val|count)="[^"]*"', '', body)

rep('/_blob/8245dfb979f798a7836133794f15ecf6', '__BASE__assets/emblema.png', 2)
rep('/_blob/ee08942f4b88d6720feacffe1e65d227', '__BASE__assets/john.jpg', 1)

rep('<div style="position: relative; width: 15%; height: 10px;', '<div style="position: relative; width: {{ pubPct }}; height: 10px;')
rep('3 lecciones publicadas · las demás en desarrollo', '{{ pubTxt }}')
rep('<span style="color: #2FD98F; font-size: 14px; white-space: nowrap">Disponible · {{ l.dur }}</span>',
    '<a href="{{ l.video }}" style="color: #2FD98F; font-size: 14px; font-weight: 600; white-space: nowrap; text-underline-offset: 3px">Ver lección · {{ l.dur }}</a>')
rep('<a href="#investigacion" style="font-weight: 600; color: #7FB0FF; text-decoration: none; white-space: nowrap; padding: 10px 0">Ver el análisis completo</a>',
    '<a href="{{ r.url }}" style="font-weight: 600; color: #7FB0FF; text-decoration: none; white-space: nowrap; padding: 10px 0">Ver el análisis completo</a>')

_blk = '<div class="nx-swap" style="display: flex; flex-direction: column; gap: 10px; margin-top: 18px">'
assert body.count(_blk) == 2
body = body.replace(_blk, _blk.replace('<div ', '<div data-key="aud-v" '), 1)
body = body.replace(_blk, _blk.replace('<div ', '<div data-key="aud-e" '), 1)

assert '/_blob/' not in body and 'hint-' not in body
logic = open(LOGIC, encoding='utf-8').read()

page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
__ROBOTS____CANONICAL__<meta property="og:type" content="website">
<meta property="og:site_name" content="Networked Asociados">
<meta property="og:locale" content="es_CO">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESC__">
<meta property="og:url" content="__OGURL__">
<meta property="og:image" content="__OGIMG__">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Logo de Networked Asociados con la frase: El trading va más allá de operar">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="__TITLE__">
<meta name="twitter:description" content="__DESC__">
<meta name="twitter:image" content="__OGIMG__">
<meta name="theme-color" content="#04070D">
<link rel="icon" href="__BASE__assets/logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
{css}</style>
</head>
<body>
<div id="nx-app"></div>
<noscript><div style="max-width: 720px; margin: 0 auto; padding: 48px 24px; color: #EEF3FC; font-family: system-ui, sans-serif"><h1>Networked Asociados</h1><p>Esta página necesita JavaScript para mostrarse. Mientras tanto puedes visitar <a href="__BASE__brokers/">los análisis de brokers</a> y <a href="__BASE__fondeo/">las empresas de fondeo</a>.</p></div></noscript>
<template id="nx-tpl">
{body}
</template>
<script>
var NX_EMPRESAS = __EMPRESAS_JSON__;
var NX_CURSO = __CURSO_JSON__;
var NX_CFG = __CFG_JSON__;
</script>
<script>
{logic}</script>
__ANALYTICS__</body>
</html>
'''
open(OUT, 'w', encoding='utf-8').write(page)
print('ok', len(page), 'bytes')
