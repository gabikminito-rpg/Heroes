from vt import *
def viste(k='I',j=0):
    f=V('mary',k,j,(0,8,0,0));d=8;f.yy=f.yy-d;b=B4(f.H,f.W,4);bx=f.box
    halo=f.on&(f.yy<33);oro=f.col(20,52,.33,1,.45)&~halo;cara=bx(66,74,116,134);piel=f.col(8,42,.10,.5,.72)&~halo;osc=f.col(15,40,.45,1,.4)&(f.yy<130)&~bx(76,112,104,136)
    pc=(piel|f.col(0,45,.1,.6,.7))&(cara|bx(40,86,52,114)|bx(76,130,96,140))&(f.yy>70)&~(oro&(f.s>.40)&(f.yy<86))
    pelo=((oro&(f.yy<128))|osc|(piel&(f.yy<70)))&~pc
    bl=f.on&(f.s<.24)&(f.v>.6)&~halo&~pelo&~pc
    Z=zonas(f,dict(halo=halo&(f.L>.25),piel=pc,pelo=pelo,tr=oro&(f.yy>=126)&bx(60,120,110,180),al=bl&((f.xx<57)|(f.xx>111))&(f.yy>78)&(f.yy<156),br=piel&(f.yy>143)&((f.xx<62)|(f.xx>106)),pi=piel&(f.yy>176),zap=bl&(f.yy>=180),ves=bl&bx(57,126,111,178)),mn=8)
    R1=ramp(f.L,[(.3,'#3a2458'),(.52,'#7a62b0'),(.66,'#b4a4e0'),(.78,'#dcd2fa'),(.92,'#ffffff')]);R2=ramp(f.L,[(.3,'#4a0f4a'),(.52,'#a02a90'),(.66,'#e050b8'),(.78,'#ff8ad8'),(.92,'#ffd0f0')])
    f.pin(Z['pelo'],grad((f.yy-82)/50,R1,R2,b))
    f.pin(Z['halo'],[(.2,'#3a1048'),(.6,'#b0207a'),(.72,'#ff4aa8'),(.85,'#ffb84a'),(.95,'#fff0b0')])
    f.pin(Z['al'],[(.3,'#1a0f28'),(.72,'#c0308c'),(.80,'#8a2a90'),(.90,'#43285e'),(.96,'#2c1c44'),(1,'#33204e')])
    f.pin(Z['ves'],[(.3,'#120a1c'),(.76,'#5a2a7a'),(.84,'#3a2256'),(.95,'#2a1a40'),(1,'#342050')]);f.pin(Z['zap'],[(.3,'#120a1c'),(.8,'#4a2468'),(.96,'#2a1a40'),(1,'#3a2456')])
    f.pin(Z['tr'],[(.3,'#6a2a10'),(.55,'#d07828'),(.72,'#ffc04a'),(.9,'#fff0b0')]);f.pin(Z['br']|Z['pi'],[(.4,'#1a0f28'),(.7,'#3a2056'),(.85,'#4c2c70'),(.95,'#6a4094')])
    f.pin(Z['lin'],[(0,'#140a1e'),(.2,'#1e1230')])
    o=f.fin();W,H=f.W,f.H;n=lambda:P(W,H,4)
    c=n()   # corona del eclipse
    for x,y,cl in((80,8,'#ff4aa8'),(80,4,'#ffb84a'),(80,0,'#fff0b0'),(60,12,'#ff4aa8'),(56,8,'#ffb84a'),(100,12,'#ff4aa8'),(104,8,'#ffb84a'),(48,28,'#ff4aa8'),(44,28,'#ffb84a'),(108,28,'#ff4aa8'),(112,28,'#ff4aa8'),(116,28,'#ffb84a'),(68,8,'#b0207a'),(92,8,'#b0207a')):c.px(x,y,cl)
    o=detras(o,c.sale(W,H))
    c=n().bm(["y...y...y","o.y.o.y.o",".oo.k.oo.","...ooo..."],64,48,dict(y='#fff0b0',o='#ffb84a',k='#ff4aa8'));pega(o,c.sale(W,H))
    c=n().bm([".pp..","plpd.","pdpdg",".ddg.",".g..."],36,84,dict(l='#ffb0dc',p='#e0409c',d='#8a1a6a',g='#6a4094')).ori('#140a1e');pega(o,c.sale(W,H))
    c=n().bm(["okmo",".mm.","..q."],76,144,dict(k='#ffd0f0',m='#ff4aa8',o='#ffc04a',q='#ff4aa8'));pega(o,c.sale(W,H))
    c=n().bm(["m.m.m.m.m.m"],64,184,dict(m='#ff4aa8'));pega(o,c.sale(W,H))
    return o
if __name__=='__main__':
    from ver import par;par('mary',viste())
