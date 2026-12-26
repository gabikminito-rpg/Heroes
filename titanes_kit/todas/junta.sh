#!/bin/sh
# arma index.html y revisa que el codigo se pueda leer
cd /home/claude/heroes/titanes_kit/todas && python3 integra.py "$@" && node -e "
const s=require('fs').readFileSync('/home/claude/heroes/index.html','utf8');const i=s.indexOf('<script>')+8,j=s.lastIndexOf('</script>');require('fs').writeFileSync('/tmp/v/g.js',s.slice(i,j))" && node --check /tmp/v/g.js && echo CODIGO OK
