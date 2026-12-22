# Fondos de las fichas de heroína (hechos por código)
- `fk.py` motor (lienzo 180x280, pisos, cielos, letras) · `cosas.py` objetos · `r1..r6.py` una escena por heroína.
- `python3 ver.py pip,sora 6` → vista en `/tmp/v.png` (escena sola y con la ficha encima).
- `python3 exporta.py` → `a/fh_<id>.webp`. `SUBE` recorre la escena en las heroínas de dibujo bajito.
- `mov.js` particulas y animacion (se incrusta en `index.html` con `mov.json` en `FHA`); `a/fm_<id>.webp` = lo que se mueve de cada escena.
- En `index.html`: `fhSrc`, `FHN` (Mary y Rider conservan su fondo) y el estilo `#mbox.fhb`.
