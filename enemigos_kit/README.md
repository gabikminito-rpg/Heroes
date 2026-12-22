# Enemigos y jefes dibujados por código (capítulos 7 a 20)
- `motor.py`: motor de los enemigos (idle, caminar y ataque; contorno, patas, partículas). `motorg.py`: el mismo, con lienzo grande para jefes.
- `c07.py` … `c20.py`: los 40 enemigos por capítulo. `jefes.py` y `jefes2.py`: los 14 jefes.
- Ver: `python3 ver.py salida.png c07` · jefes: `python3 verj.py i` o `python3 verj.py a 0 7`.
- Exportar todo a `../a/sl_<nombre>_<i|w|a>.webp` y `meta.json`: `python3 exporta.py` (correr dentro de esta carpeta).
- `entradas.py`: entrada (60 cuadros) y ulti (45 cuadros, golpe en el 25) de cada jefe. Exportar: `python3 exporta_jefes.py` → `../a/b_<jefe>_<in|idle|a1|ult>.webp` y `jefes.json`.
- En `index.html`: `CHNM`/`CHNB` (medidas), `CHD` (qué sale en cada capítulo), `BGT` (tinte de los fondos), `DGS.b_*` (jefes: título, frase, ulti, medidas).

## Para agregar capítulos (21 en adelante) sin tocar los anteriores
1. Fondo: otra entrada en `BGN` (y su tinte en `BGT`, mismo orden) y el nombre en `REG`.
2. Enemigos: medidas con `Object.assign(SLM,…)` y `Object.assign(SLB,…)`, y qué sale en `CHD[21]={k:[…],m:'…',e:'…'}` (sin `e` = mezcla).
3. Jefe: `DGS.b_nombre={…}`, `DGST[210]='b_nombre'`; élites de mezcla en `DGEL`. Nombre en `BOSSN`.
4. Mapa: subir `MAPN`.
