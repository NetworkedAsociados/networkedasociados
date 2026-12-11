# Cómo se genera plantillas/inicio-nuevo.html

Estos archivos no se publican en el sitio. Sirven para volver a generar la página nueva.

1. `pagina.src.html`: la página base (sale de `patch.py` aplicado al diseño original).
2. `movil.py`: ajustes para celular. `python movil.py pagina.src.html pagina.movil.html`
3. `convert.py`: arma la plantilla final. `python convert.py pagina.movil.html logic.js ../../plantillas/inicio-nuevo.html`
4. `python build.py` (en la raíz) crea el sitio en `_site`.

`logic.js` contiene los datos y el comportamiento de la página (calculadora, preguntas, menú).
