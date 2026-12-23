from vt import *
PL=(16,4,6,4)
R2_=["...ddd...","..dpppd..",".dplllpd.","dplpdplpd","dplddpppd","dpplllppd",".dpppppd.","..ddddd.."]
def viste(k='I',j=0):
    f=V('brigid',k,j,PL);f.xx=f.xx-PL[0];f.yy=f.yy-PL[1];b=B4(f.H,f.W);bx=f.box;W,H=f.W,f.H;D=lambda:P(W,H,2);X,Y=PL[:2];q=lambda L:[(x+X,y+Y) for x,y in L]
    piel=f.col(0,48,.06,.42,.8)&bx(38,40,118,102)&(f.xx>34)
    mono=f.on&bx(8,100,34,126)&(f.v<.55)&(f.v>.12)&(f.h>200)
    hoja_=f.on&((np.abs((f.yy-148)-(f.xx-52)*.262)<5.0)&(f.xx>66)&(f.xx<142)&(f.yy>144)&(f.yy<176))&(f.v>.45);puno=f.on&(bx(28,136,46,164)|bx(46,146,61,162))&(f.v>.3)
    care=f.on&(((f.xx-116)/17.)**2+((f.yy-134)/23.)**2<1)&(f.v>.12);malla=care&(((f.xx-116)/11.5)**2+((f.yy-133)/17.)**2<1)
    traje=f.on&(f.s<.14)&(f.v>.45)&(f.yy>98)&(f.xx>30)&~hoja_&~puno&~care;bota=traje&(f.yy>=170);gu=traje&bx(36,128,62,150)
    pelo=f.on&(f.v>.35)&((f.yy<100)|(f.xx<44)&(f.yy<136))&~piel&~mono&~traje
    Z=zonas(f,dict(piel=piel,mono=mono,hoja=hoja_,puno=puno,malla=malla,care=care&~malla,bota=bota,gu=gu,traje=traje&~bota&~gu,pelo=pelo),lin=(f.v<.14)&(f.al>60)&~malla,mn=4)
    R1=ramp(f.L,[(.35,'#7a3a30'),(.52,'#c07a54'),(.66,'#eab47a'),(.78,'#fcdca0'),(.88,'#fff2cc'),(1,'#ffffff')]);R2=ramp(f.L,[(.35,'#6a0e2a'),(.52,'#b02848'),(.66,'#ee5a78'),(.78,'#ff94a4'),(.88,'#ffc8cc'),(1,'#ffffff')]);u=np.maximum((f.yy-72)/42,(f.xx<44)*(f.yy-66)/44);f.pin(Z['pelo'],grad(u,R1,R2,b))
    f.pin(Z['traje'],[(.4,'#3a0616'),(.65,'#7a0c24'),(.80,'#a81430'),(.90,'#cc2038'),(.97,'#e43448'),(1,'#f04a58')]);f.pin(Z['bota'],[(.4,'#120c18'),(.7,'#2a2030'),(.9,'#40324a'),(1,'#5a4866')]);f.pin(Z['gu'],[(.4,'#120c18'),(.7,'#2a2030'),(.9,'#40324a'),(1,'#5a4866')])
    f.pin(Z['puno'],[(.3,'#7a3a08'),(.5,'#c87a18'),(.7,'#ffc02e'),(.9,'#ffe88a'),(1,'#fffbe0')]);f.pin(Z['care'],[(.3,'#7a3a08'),(.6,'#d08a1c'),(.8,'#ffc83a'),(1,'#fff0a0')]);f.pin(Z['malla'],[(0,'#1c0812'),(.3,'#3a0e20'),(.6,'#6a1a34'),(1,'#a03050')]);f.pin(Z['hoja'],[(.4,'#b0607a'),(.7,'#ffb8c8'),(.9,'#fff0f4'),(1,'#ffffff')]);f.pin(Z['mono'],[(.1,'#120c18'),(.4,'#40324a')]);f.pin(Z['lin'],[(0,'#16080e'),(.16,'#260e18')])
    o=f.fin()
    # media capa negra con forro rosa, atrás
    c=D().p(q([(56,104),(40,112),(28,130),(16,150),(6,176),(18,170),(26,182),(38,172),(48,182),(58,170),(66,150),(70,110)]),'#241a2e').som('#3c2e4a',q([(50,108),(36,122),(24,146),(14,168),(30,160),(44,130),(54,112)])).som('#8a1430',q([(52,150),(44,176),(48,182),(58,172),(66,150)])).ln(q([(6,175),(18,169),(26,181),(38,171),(48,181),(58,169)]),'#ffc83a').ori('#120810');o=detras(o,c.sale(W,H))
    # alamares dorados del pecho, cinto, charretera
    c=D()
    for y,x0,x1 in((110,70,92),(118,69,94),(126,70,94)):c.ln(q([(x0,y),(x1,y)]),'#ffc83a');c.px(81+X,y+Y,'#fff6c0');c.px(x0+X,y+2+Y,'#c87a18');c.px(x1+X,y+2+Y,'#c87a18')
    c.p(q([(66,134),(98,134),(97,139),(67,139)]),'#241a2e').bm(["ggg","gkg","ggg"],78+X,133+Y,dict(g='#ffc83a',k='#7a0c24'));pega(o,c.sale(W,H),dil(Z['traje'],1)&~Z['malla']&~Z['care']&~Z['piel']&~Z['pelo'])
    c=D().bm([".gyyg..","gyggyg.","g.g.g.g"],50+X,110+Y,dict(g='#d08a1c',y='#ffe88a')).ori('#16080e');pega(o,c.sale(W,H),~Z['pelo']&(f.on))
    # vueltas doradas de botas y guante
    c=D().ln(q([(54,170),(70,170)]),'#ffc83a').ln(q([(82,170),(100,170)]),'#ffc83a').ln(q([(54,172),(70,172)]),'#c87a18').ln(q([(82,172),(100,172)]),'#c87a18').ln(q([(42,130),(58,132)]),'#ffc83a');pega(o,c.sale(W,H),Z['bota']|Z['traje']|Z['gu'])
    # rosa en el escudo de la careta, en el pelo y en la trenza
    cs=dict(d='#7a0c24',p='#e0304c',l='#ff8a9a',g='#3f8a4a')
    c=D().bm(["..ddd..",".dplpd.","dplpppd","dpdllpd","dppddpd",".dpppd.","..ddd.."],110+X-1,126+Y,cs);pega(o,c.sale(W,H))
    c=D().p(q([(102,40),(94,35),(93,42)]),'#3f8a4a').p(q([(118,40),(127,42),(124,48)]),'#3f8a4a').p(q([(103,45),(97,51),(105,51)]),'#2c6a38').bm(R2_,101+X,30+Y,cs).ori('#16080e');pega(o,c.sale(W,H))
    c=D().bm([".ddd.","dplpd","dlppd","dpdpd",".ddd."],16+X,106+Y,cs).ori('#16080e');pega(o,c.sale(W,H))
    return o
if __name__=='__main__':
    from ver import par;par('brigid',viste())
