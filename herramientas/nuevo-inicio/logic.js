(function () {
'use strict';
/* ---------- motor de plantillas (propio, sin dependencias) ---------- */
var tpl = document.getElementById('nx-tpl').content;
var root = document.getElementById('nx-app');
var HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;
var WHOLE = /^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/;
function look(path, sc) {
  path = path.trim();
  if (path === 'true') { return true; }
  if (path === 'false') { return false; }
  var p = path.split('.'), v = sc;
  for (var i = 0; i < p.length; i++) { if (v == null) { return undefined; } v = v[p[i]]; }
  return v;
}
function dispatch(e) { var h = this.__h && this.__h[e.type]; if (h) { h(e); } }
function wire(el) {
  var done = el.__t || (el.__t = {});
  for (var k in el.__h) { if (!done[k]) { done[k] = 1; el.addEventListener(k, dispatch); } }
}
function kids(node, sc, out) { for (var c = node.firstChild; c; c = c.nextSibling) { build(c, sc, out); } }
function build(node, sc, out) {
  if (node.nodeType === 3) {
    var t = node.nodeValue;
    if (t.indexOf('{{') < 0) { out.appendChild(document.createTextNode(t)); return; }
    var last = 0, m; HOLE.lastIndex = 0;
    while ((m = HOLE.exec(t))) {
      if (m.index > last) { out.appendChild(document.createTextNode(t.slice(last, m.index))); }
      var s = document.createElement('span'), v = look(m[1], sc);
      s.textContent = v == null ? '' : String(v);
      out.appendChild(s); last = HOLE.lastIndex;
    }
    if (last < t.length) { out.appendChild(document.createTextNode(t.slice(last))); }
    return;
  }
  if (node.nodeType !== 1) { return; }
  var tag = node.localName, w;
  if (tag === 'sc-if') { w = WHOLE.exec(node.getAttribute('value') || ''); if (w && look(w[1], sc)) { kids(node, sc, out); } return; }
  if (tag === 'sc-for') {
    w = WHOLE.exec(node.getAttribute('list') || '');
    var list = (w && look(w[1], sc)) || [], as = node.getAttribute('as');
    for (var i = 0; i < list.length; i++) { var s2 = Object.create(sc); s2[as] = list[i]; s2.$index = i; kids(node, s2, out); }
    return;
  }
  var el = document.importNode(node, false), at = node.attributes;
  for (var j = 0; j < at.length; j++) {
    var n = at[j].name, val = at[j].value;
    if (val.indexOf('{{') < 0) { continue; }
    w = WHOLE.exec(val);
    if (n.indexOf('data-on-') === 0) { el.removeAttribute(n); if (w) { (el.__h || (el.__h = {}))[n.slice(8)] = look(w[1], sc); } continue; }
    if (n === 'data-ref') { el.setAttribute(n, w ? w[1] : ''); continue; }
    var r = w ? look(w[1], sc) : val.replace(HOLE, function (_, p) { var x = look(p, sc); return x == null ? '' : x; });
    el.setAttribute(n, r == null ? '' : String(r));
  }
  if (el.__h) { wire(el); }
  kids(node, sc, el);
  out.appendChild(el);
}
function sync(a, b) {
  var bc = Array.prototype.slice.call(b.childNodes), k;
  for (k = 0; k < bc.length; k++) { if (a.childNodes[k]) { morph(a.childNodes[k], bc[k]); } else { a.appendChild(bc[k]); } }
  while (a.childNodes.length > bc.length) { a.removeChild(a.lastChild); }
}
function morph(a, b) {
  if (a.nodeType !== b.nodeType || a.nodeName !== b.nodeName || (a.nodeType === 1 && a.getAttribute('data-key') !== b.getAttribute('data-key'))) { a.parentNode.replaceChild(b, a); return; }
  if (a.nodeType === 3) { if (a.nodeValue !== b.nodeValue) { a.nodeValue = b.nodeValue; } return; }
  if (a.nodeType !== 1 || a.localName === 'canvas') { return; }
  var i, n, aa = a.attributes, ba = b.attributes;
  for (i = aa.length - 1; i >= 0; i--) { n = aa[i].name; if (!b.hasAttribute(n)) { a.removeAttribute(n); } }
  for (i = 0; i < ba.length; i++) { n = ba[i].name; if (a.getAttribute(n) !== ba[i].value) { a.setAttribute(n, ba[i].value); } }
  a.__h = b.__h || null;
  if (a.__h) { wire(a); }
  sync(a, b);
}
var state = { aud: 'visita', mod: 0, filtro: 'todas', abierta: 'weltrade', afi: 3, plan: 3, peg: 0, k: 1, menu: false, planes: false, faq: -1 };
function render() {
  var tmp = document.createElement('div');
  kids(tpl, renderVals(), tmp);
  sync(root, tmp);
}
function setState(o) { for (var k in o) { state[k] = o[k]; } render(); }

/* ---------- datos ---------- */
var CURSO_T = [
{ t: 'Introducción a los índices sintéticos', l: [['0', 'Introducción: cómo funciona el curso'], ['1.1', '¿Qué son los índices sintéticos y cómo funcionan?'], ['1.2', 'Diferencias entre índices sintéticos y otros instrumentos financieros'], ['1.3', 'Ventajas y desventajas de operar con índices sintéticos']] },
{ t: 'Creación de una cuenta y configuración de la plataforma', l: [['2.1', 'Guía paso a paso para crear una cuenta en la plataforma de trading'], ['2.2', 'Configuración de MetaTrader 5 (MT5) para operar índices sintéticos']] },
{ t: 'Análisis técnico aplicado a los índices sintéticos', l: [['3.1', 'Conceptos básicos de análisis técnico'], ['3.2', 'Identificación de patrones y tendencias en gráficos'], ['3.3', 'Uso de indicadores técnicos relevantes']] },
{ t: 'Gestión de riesgos en el trading de índices sintéticos', l: [['4.1', 'Importancia de la gestión de riesgos y cómo establecer stop-loss y take-profit'], ['4.2', 'Cálculo del tamaño de la posición y apalancamiento adecuado']] },
{ t: 'Psicología del trading', l: [['5.1', 'Cómo manejar las emociones y estrategias para mantener la disciplina']] },
{ t: 'Mi estrategia personal de trading', l: [['6.1', 'Mi estrategia en detalle: criterios de entrada y salida'], ['6.2', 'Ejemplos prácticos y estudios de caso']] },
{ t: 'Backtesting y optimización de la estrategia', l: [['7.1', 'Cómo realizar backtesting en datos históricos'], ['7.2', 'Ajustes y optimización para mejorar resultados']] },
{ t: 'Operaciones en vivo', l: [['8.1', 'Demostración de operaciones en tiempo real aplicando la estrategia'], ['8.2', 'Análisis postoperación para evaluar el desempeño']] },
{ t: 'Errores comunes y cómo evitarlos', l: [['9.1', 'Errores frecuentes y consejos para prevenirlos']] },
{ t: 'Conclusiones y próximos pasos', l: [['10.1', 'Resumen de lo aprendido y recomendaciones para continuar como trader'], ['10.2', 'Beneficios de unirte a los grupos privados VIP']] }
];
var CUR = window.NX_CURSO || {}, EMP = window.NX_EMPRESAS || [], CFG = window.NX_CFG || {};
var publicadas = 0, k0;
for (k0 in CUR) { if (CUR[k0] && CUR[k0].video) { publicadas++; } }
var COMUNIDAD = 'https://comunidad.networkedasociados.com/';

/* ---------- red de nodos y contadores ---------- */
var net = { ptr: null, vis: true, raf: 0, reduce: false };
function startNet(c) {
  if (!c || !c.getContext) { return; }
  var ctx = c.getContext('2d');
  var N = [], P = [], W = 0, H = 0, D = 1, frame = 0, small = false, skip = false, R = 150, RP = 210, TAU = 6.2832;
  function seed() {
    var n = Math.max(26, Math.min(84, Math.round(W * H / 15000)));
    N = []; P = [];
    for (var i = 0; i < n; i++) { N.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - 0.5) * 0.36, vy: (Math.random() - 0.5) * 0.36, hub: Math.random() < 0.14 }); }
  }
  function draw() {
    var ptr = net.ptr, i, j, a, b, dx, dy, d2, d;
    ctx.setTransform(D, 0, 0, D, 0, 0);
    ctx.clearRect(0, 0, W, H);
    ctx.lineWidth = 1;
    for (i = 0; i < N.length; i++) {
      a = N[i];
      for (j = i + 1; j < N.length; j++) {
        b = N[j]; dx = a.x - b.x; dy = a.y - b.y; d2 = dx * dx + dy * dy;
        if (d2 < R * R) { d = Math.sqrt(d2); ctx.strokeStyle = 'rgba(92,200,255,' + (0.36 * (1 - d / R)).toFixed(3) + ')'; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); }
      }
      if (ptr) {
        dx = a.x - ptr.x; dy = a.y - ptr.y; d2 = dx * dx + dy * dy;
        if (d2 < RP * RP) { d = Math.sqrt(d2); ctx.strokeStyle = 'rgba(213,220,234,' + (0.6 * (1 - d / RP)).toFixed(3) + ')'; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(ptr.x, ptr.y); ctx.stroke(); }
      }
    }
    for (i = 0; i < N.length; i++) {
      a = N[i];
      if (a.hub) { ctx.fillStyle = 'rgba(47,123,255,0.24)'; ctx.beginPath(); ctx.arc(a.x, a.y, 8, 0, TAU); ctx.fill(); }
      ctx.fillStyle = a.hub ? '#D5DCEA' : 'rgba(127,176,255,0.9)';
      ctx.beginPath(); ctx.arc(a.x, a.y, a.hub ? 2.6 : 1.4, 0, TAU); ctx.fill();
    }
    for (i = 0; i < P.length; i++) {
      a = N[P[i].a]; b = N[P[i].b];
      if (!a || !b) { continue; }
      var x = a.x + (b.x - a.x) * P[i].t, y = a.y + (b.y - a.y) * P[i].t;
      ctx.fillStyle = 'rgba(92,200,255,0.35)'; ctx.beginPath(); ctx.arc(x, y, 5, 0, TAU); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,0.95)'; ctx.beginPath(); ctx.arc(x, y, 1.8, 0, TAU); ctx.fill();
    }
  }
  function size() {
    var w = c.clientWidth, h = c.clientHeight;
    if (!w || !h) { return; }
    if (Math.abs(w - W) < 2 && Math.abs(h - H) < 2) { return; }
    small = w < 700;
    D = Math.min(window.devicePixelRatio || 1, small ? 1.5 : 2);
    W = w; H = h;
    c.width = Math.round(W * D); c.height = Math.round(H * D);
    seed(); draw();
  }
  function tick() {
    net.raf = requestAnimationFrame(tick);
    if (!net.vis || document.hidden || !W) { return; }
    if (small) { skip = !skip; if (skip) { return; } }
    frame++;
    var ptr = net.ptr, i, a, dx, dy, d2;
    for (i = 0; i < N.length; i++) {
      a = N[i];
      if (ptr) { dx = ptr.x - a.x; dy = ptr.y - a.y; d2 = dx * dx + dy * dy; if (d2 < RP * RP && d2 > 1600) { a.x += dx * 0.004; a.y += dy * 0.004; } }
      a.x += a.vx; a.y += a.vy;
      if (a.x < -20) { a.x = W + 20; } else if (a.x > W + 20) { a.x = -20; }
      if (a.y < -20) { a.y = H + 20; } else if (a.y > H + 20) { a.y = -20; }
    }
    if (frame % 24 === 0 && N.length > 2 && P.length < 10) {
      var ai = Math.floor(Math.random() * N.length), best = -1, bd = R * R;
      for (i = 0; i < N.length; i++) {
        if (i === ai) { continue; }
        dx = N[i].x - N[ai].x; dy = N[i].y - N[ai].y; d2 = dx * dx + dy * dy;
        if (d2 < bd && d2 > 2500) { bd = d2; best = i; }
      }
      if (best >= 0) { P.push({ a: ai, b: best, t: 0 }); }
    }
    for (i = P.length - 1; i >= 0; i--) { P[i].t += 0.022; if (P[i].t >= 1) { P.splice(i, 1); } }
    draw();
  }
  size();
  if (window.ResizeObserver) { new ResizeObserver(size).observe(c); } else { window.addEventListener('resize', size); }
  if (window.IntersectionObserver) { new IntersectionObserver(function (es) { net.vis = es[0].isIntersecting; }).observe(c); }
  if (!net.reduce) { net.raf = requestAnimationFrame(tick); }
}

/* ---------- valores de la plantilla ---------- */
function renderVals() {
  var s = state;
  var set = function (o) { return function () { setState(o); }; };
  var two = function (n) { return n < 10 ? '0' + n : '' + n; };
  var mods = CURSO_T.map(function (m, i) { return { num: two(i + 1), on: s.mod === i, aria: 'Módulo ' + (i + 1) + ': ' + m.t, pick: set({ mod: i }) }; });
  var cm = CURSO_T[s.mod] || CURSO_T[0];
  var modSel = {
    num: two(s.mod + 1), pos: 'Módulo ' + two(s.mod + 1) + ' de 10', titulo: cm.t,
    lecciones: cm.l.map(function (l) { var d = CUR[l[0]] || {}; return { n: l[0], titulo: l[1], dur: d.duracion || '', video: d.video ? COMUNIDAD : '', disp: !!d.video, pend: !d.video }; })
  };
  var pasa = function (e, f) { return f === 'todas' || (f === 'peligro' ? !!e.p : e.tipo === f); };
  var cuenta = function (f) { return EMP.filter(function (e) { return pasa(e, f); }).length; };
  var filtros = [['todas', 'Todas'], ['broker', 'Brokers'], ['fondeo', 'Empresas de fondeo'], ['peligro', 'Zona de peligro']].map(function (f) {
    return { label: f[1], count: cuenta(f[0]), on: s.filtro === f[0], pick: set({ filtro: f[0], abierta: '' }) };
  });
  var filas = EMP.filter(function (e) { return pasa(e, s.filtro); }).map(function (e) {
    return {
      nombre: e.n, tipo: e.tipo === 'broker' ? 'Broker' : 'Empresa de fondeo', estado: e.e, nota: e.c.toFixed(1), pct: (e.c / 5 * 100) + '%',
      color: e.c >= 4 ? '#2FD98F' : (e.c >= 3 ? '#FFC24B' : '#FF6B7E'), resumen: e.r, url: e.url,
      open: s.abierta === e.id, toggle: set({ abierta: s.abierta === e.id ? '' : e.id })
    };
  });
  var spot = function (e) {
    var el = e.currentTarget, r = el.getBoundingClientRect();
    if (!r.width || !r.height) { return; }
    el.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100).toFixed(1) + '%');
    el.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100).toFixed(1) + '%');
  };
  var mon = function (c) {
    c = Math.round(c);
    var e = String(Math.floor(c / 100)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
    var d = c % 100;
    return d ? e + ',' + (d < 10 ? '0' + d : '' + d) : e;
  };
  var planData = [
    { id: 'mensual', n: 'Mensual', m: 1, reg: 27300, pct: [15, 18, 22, 25] },
    { id: 'trimestral', n: 'Trimestral', m: 3, reg: 67100, pct: [25, 30, 35, 40] },
    { id: 'semestral', n: 'Semestral', m: 6, reg: 126800, pct: [35, 40, 45, 50] },
    { id: 'anual', n: 'Anual', m: 12, reg: 246200, pct: [45, 50, 55, 60] }
  ];
  var afiData = [['Sin afiliación', 'sin afiliación'], ['Empresa de fondeo afiliada', 'empresa de fondeo afiliada'], ['Broker afiliado', 'broker afiliado'], ['Broker + empresa de fondeo', 'broker y empresa de fondeo']];
  var ai = afiData[s.afi] ? s.afi : 0, pi = planData[s.plan] ? s.plan : 0;
  var calc = function (p, a) { var pct = p.pct[a], fin = p.reg * (100 - pct) / 100; return { pct: pct, fin: fin, aho: p.reg - fin, eq: Math.round(fin / p.m) }; };
  var afis = afiData.map(function (a, i) { return { label: a[0], pct: '−' + planData[pi].pct[i] + '%', on: ai === i, pick: set({ afi: i }) }; });
  var planes = planData.map(function (p, i) {
    var c = calc(p, ai);
    return {
      nombre: p.n, on: pi === i, pick: set({ plan: i }), conTag: i === planData.length - 1,
      pct: '−' + c.pct + '%', bar: c.pct + '%', final: mon(c.fin), regular: mon(p.reg), ahorro: mon(c.aho), eq: mon(c.eq),
      pago: p.m > 1 ? 'Equivalente mensual · un pago por ' + p.m + ' meses' : 'Plan de 1 mes · sin pago anticipado'
    };
  });
  var sp = planData[pi], sc = calc(sp, ai);
  var sel = {
    id: sp.id + '-' + ai,
    titulo: 'Networked Complete ' + sp.n.toLowerCase() + ' · ' + afiData[ai][1],
    final: mon(sc.fin), regular: mon(sp.reg), chip: '−' + sc.pct + '%', pctTxt: sc.pct + '%', ahorro: mon(sc.aho), eq: mon(sc.eq),
    dur: sp.m > 1 ? sp.m + ' meses' : '1 mes',
    comVal: mon(19900 * sp.m),
    comDesc: 'Acompañamiento, mentoría y sesiones en directo durante ' + (sp.m > 1 ? sp.m + ' meses' : '1 mes'),
    eqLabel: sp.m > 1 ? 'Equivalente mensual' : 'Pago mensual',
    pagoTxt: sp.m > 1 ? 'Se paga en un solo pago anticipado por ' + sp.m + ' meses. El valor al mes es una referencia, no una cuota mensual.' : 'Pago correspondiente a 1 mes de Networked Complete.',
    eleg: ai ? 'El beneficio de afiliación está disponible únicamente para usuarios registrados mediante los enlaces oficiales de Networked que mantengan una cuenta o producto activo elegible y cumplan las condiciones de verificación.' : 'Este precio no requiere afiliación. Con afiliación elegible, el descuento de este plan llega hasta el ' + sp.pct[3] + '%.'
  };
  var pegData = [['Psicología', '70%', '#2F7BFF'], ['Ejecución', '15%', '#5CC8FF'], ['Gestión del riesgo', '15%', '#D5DCEA']];
  var pegItems = pegData.map(function (g, i) { return { label: g[0], pct: g[1], color: g[2], on: s.peg === i, pick: set({ peg: i }) }; });
  var arc = function (i) { return { w: s.peg === i ? '26px' : '16px', o: s.peg === i ? 1 : 0.5 }; };
  var PEND = 'Respuesta pendiente: la escribo cuando me la confirmes.';
  var faqData = [
    ['¿Necesito experiencia?', 'No. El curso gratuito empieza desde cero y avanza paso a paso.'],
    ['¿Cuánto capital necesito para empezar?', 'Recomendamos operar con 200 USD. El mínimo es de 100 USD. Opera solo con dinero que puedas permitirte perder.'],
    ['¿Es un grupo de señales?', 'No. Es un equipo con acompañamiento, mentoría, sesiones en directo y herramientas de trabajo.'],
    ['¿Cómo funciona el examen de admisión?', 'Primero te registras gratis en la Academia y haces el curso gratuito. Luego presentas el examen de admisión, que no tiene costo. Tu mentor revisa tu solicitud y te da acceso.'],
    ['¿Cómo funciona el descuento de afiliado?', 'Te registras con los enlaces oficiales de Networked, mantienes una cuenta o producto activo elegible y cumples las condiciones de verificación. El descuento depende de tu afiliación y de la duración del plan. El porcentaje que ves en la calculadora ya es el descuento total.'],
    ['¿Puedo cancelar?', 'Sí, si hay una justa causa y dentro de un máximo de 10 días. El valor a devolver se prorratea y se cobra una multa por uso de la plataforma, que depende del plan y del tiempo de uso. Los detalles están en la Política de reembolsos.'],
    ['¿Qué son los índices sintéticos?', 'Son instrumentos que simulan el movimiento de un mercado mediante un algoritmo. No dependen de noticias ni de un activo real, y se pueden operar todos los días. Como todo instrumento de trading, tienen riesgo de pérdida.']
  ];
  if (!window.__nxFaqLd) {
    window.__nxFaqLd = true;
    try {
      var ld = document.createElement('script'); ld.type = 'application/ld+json';
      ld.text = JSON.stringify({ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: faqData.filter(function (f) { return f[1]; }).map(function (f) { return { '@type': 'Question', name: f[0], acceptedAnswer: { '@type': 'Answer', text: f[1] } }; }) });
      document.head.appendChild(ld);
    } catch (e) {}
  }
  var faqs = faqData.map(function (f, i) { return { p: f[0], r: f[1] || PEND, color: f[1] ? '#C9D3E6' : '#FFC24B', open: s.faq === i, toggle: set({ faq: s.faq === i ? -1 : i }) }; });
  var redes = (CFG.redes || []).map(function (r) { return { n: r[0], url: r[1] }; });
  var k = typeof s.k === 'number' ? s.k : 1;
  return {
    net: 'net',
    heroMove: function (e) {
      var el = e.currentTarget, r = el.getBoundingClientRect();
      if (!r.width || !r.height) { return; }
      net.ptr = { x: (e.clientX - r.left) * (el.offsetWidth / r.width), y: (e.clientY - r.top) * (el.offsetHeight / r.height) };
    },
    heroLeave: function () { net.ptr = null; },
    spot: spot,
    menuOpen: !!s.menu, toggleMenu: set({ menu: !s.menu }), closeMenu: function (e) { if (s.menu && e.target.closest && e.target.closest('a')) { setState({ menu: false }); } },
    planesOpen: !!s.planes, togglePlanes: set({ planes: !s.planes }), planesTxt: s.planes ? 'Ocultar los planes' : 'Ver todos los planes',
    faqs: faqs, redes: redes,
    hayVideo: !!CFG.video, sinVideo: !CFG.video, videoSrc: CFG.video ? 'https://www.youtube-nocookie.com/embed/' + CFG.video : '',
    audV: s.aud === 'visita', audE: s.aud === 'equipo',
    pickV: set({ aud: 'visita' }), pickE: set({ aud: 'equipo' }),
    n1: Math.round(11 * k), n2: Math.round(7 * k), n3: Math.round(EMP.length * k),
    pubPct: Math.min(100, Math.round(publicadas / 20 * 100)) + '%',
    pubTxt: publicadas === 1 ? '1 lección publicada · las demás en desarrollo' : publicadas + ' lecciones publicadas · las demás en desarrollo',
    mods: mods, modSel: modSel,
    filtros: filtros, filas: filas,
    verPeligro: set({ filtro: 'peligro', abierta: '' }),
    afis: afis, planes: planes, sel: sel,
    pegItems: pegItems, pegSel: { label: pegData[s.peg][0], pct: pegData[s.peg][1] },
    pegA: arc(0), pegB: arc(1), pegC: arc(2)
  };
}

/* ---------- arranque ---------- */
try { net.reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (err) { net.reduce = false; }
render();
if (!net.reduce && document.visibilityState === 'visible') {
  setState({ k: 0 });
  var t0 = null, cnt = 0;
  var step = function (ts) {
    if (t0 === null) { t0 = ts; }
    var p = Math.min(1, (ts - t0) / 1500);
    var k = Math.round((1 - Math.pow(1 - p, 3)) * 24) / 24;
    if (k !== state.k) { setState({ k: k }); }
    if (p < 1) { cnt = requestAnimationFrame(step); }
  };
  cnt = requestAnimationFrame(step);
  setTimeout(function () { cancelAnimationFrame(cnt); if (state.k !== 1) { setState({ k: 1 }); } }, 2200);
}
startNet(root.querySelector('[data-ref="net"]'));
})();
