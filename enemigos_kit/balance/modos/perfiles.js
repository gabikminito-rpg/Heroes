// Perfiles por etapa con TODO lo que da fuerza (basados en enemigos_kit/balance/todo.py y medir.py). el: 0 a 15
const L=(tm,l,c,er,el,rl,lab,own,tower,hc,tomo,stage)=>({tm,l,c,er,el,rl,lab,own,tower,hc,tomo,stage});
const P={
 'c03 SR':L(['kiko','rin','nori'],28,4,2,2,1,1,16,10,1,0,30),
 'c06 UR':L(['susanoa','rin','merengue'],36,0,2,3,1,3,26,30,1,0,60),
 'c10 LR':L(['lubu','susanoa','merengue'],42,0,3,4,2,5,32,60,1,0,100),
 'c10 LIM':L(['rider','susanoa','merengue'],42,0,3,4,2,5,32,60,1,0,100),
 'c15 LR':L(['lubu','centella','merengue'],45,0,3,5,2,6,38,90,1,1,150),
 'c15 LIM':L(['brigid','lubu','merengue'],45,0,3,5,2,6,38,90,1,1,150),
 'c20 LR':L(['centella','lubu','solenne'],47,0,3,7,2,7,44,120,1,1,200),
 'c20 LIM':L(['brigid','centella','solenne'],47,0,3,7,2,7,44,120,1,1,200),
 'c30 LR':L(['centella','lubu','solenne'],51,1,3,10,2,8,54,180,8,2,300),
 'c30 LIM':L(['garra','brigid','solenne'],51,1,3,10,2,8,54,180,8,2,300),
 'c40 LR':L(['centella','lubu','solenne'],54,2,3,15,2,10,60,240,11,3,400),
 'c40 LIM':L(['garra','brigid','solenne'],54,2,3,15,2,10,60,240,11,3,400),
 'c50 LR':L(['centella','lubu','solenne'],57,2,3,15,2,10,64,290,11,4,500),
 'c50 LIM':L(['rider','garra','solenne'],57,1,3,15,2,10,64,290,11,4,500),
 'c60 LR':L(['centella','lubu','solenne'],60,3,3,15,3,10,68,310,31,5,600),
 'c60 LIM':L(['rider','garra','lana'],60,2,3,15,3,10,68,310,31,5,600),
 'tope':L(['rider','garra','lana'],65,5,4,15,3,10,75,310,31,5,600),
 'maximo':L(['rider','mary','lana'],70,10,4,15,3,10,83,310,31,5,600),
};
// estrellas y nivel de habilidades por capítulo (lo que juntan los 10 jugadores de prueba)
const EH={c03:[3,1],c06:[3,2],c10:[3,3],c15:[3,4],c20:[3,5],c30:[3,5],c40:[4,6],c50:[4,7],c60:[5,8],top:[5,8],max:[6,10]};
for(const k in P){const q=EH[k.slice(0,3)];P[k].e=q[0];P[k].h=q[1]}
module.exports=P;
