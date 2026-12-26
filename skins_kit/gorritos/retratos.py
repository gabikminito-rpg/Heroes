"""retratos go_<id>_p.webp, hoja de la Sastreria a/sas_frutas.webp, peluches y fondos de ficha a/fh_<id>_fruta.webp. Despues de saca.py"""
from viste import *
import random
A_=RAIZ+'a/';PEL=pickle.load(open(DAT+'peluche.pkl','rb'));sys.path.insert(0,AQ+'juego');from textos import FR as TF,MO as TM
COL=sys.argv[1] if len(sys.argv)>1 else 'fruta';TX=TM if COL=='monstruo' else TF;ORJ='orden_m.json' if COL=='monstruo' else 'orden.json'
ORD=[i for r in('SR','SSR','UR','LR','LIM') for i in json.load(open(DAT+ORJ)).get(r,[])]
sas=Image.new('RGBA',(1800,756));P0={}
B4=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5]
def mezcla(a,b,k):return tuple(int(round(x*(1-k)+y*k)) for x,y in zip(a,b))
for n,i in enumerate(ORD):
    det=[];a=viste(i,'I',0,det);f=det[0]
    a[...,:3]=np.clip((a[...,:3].astype(np.int16)+3)//6*6,0,255);im=Image.fromarray(a);b=im.getbbox();c=im.crop(b);x=(200-c.width)//2;q=Image.new('RGBA',(200,252));q.paste(c,(x,251-c.height));sas.paste(q,(n%9*200,n//9*252))
    if c.width>200 or c.height>251:print('grande',i,c.size)
    ys=np.where((f.gor[...,3]>0).any(1))[0];top=ys[0];w=max(148,min(168,f.ey+48-top));y1=f.ey+48;p=im.crop((f.ex-w//2,y1-w,f.ex-w//2+w,y1));z=np.array(p);z[z[...,3]<60]=0;Image.fromarray(z).save(A_+f'go_{i}_p.webp',lossless=True)
    # fondo de ficha: cielo de dulceria con sus frutas
    rnd=random.Random(i);R=[hx(q) for q in TODOS[i][3]];ac=hx(TX[i][2]);lu=mezcla(R[3],(255,255,255),.45);me=mezcla(ac,(255,255,255),.42);W,H=90,140;g=np.zeros((H,W,3),np.uint8)
    for y in range(H):
        for x in range(W):
            u=y/88 if y<88 else 1;t=u*3+(B4[(y%4)*4+x%4]/16-.5)*.9;k=min(3,max(0,int(t)));g[y,x]=mezcla(lu,me,k/3)
            if y<96 and ((x+y)//13)%2==0:g[y,x]=mezcla(tuple(g[y,x]),(255,255,255),.22)
    yy,xx=np.mgrid[0:H,0:W]
    for cx,cy,rx,ry,c_ in((14,104,40,16,mezcla(ac,R[1],.25)),(78,106,44,20,mezcla(ac,R[1],.4)),(45,142,80,36,mezcla(ac,R[1],.12))):
        m=((xx-cx)/rx)**2+((yy-cy)/ry)**2<1;g[m]=c_;e=m&~np.roll(m,1,0);g[e]=mezcla(c_,(255,255,255),.45);d=m&((xx*7+yy*13)%41==0);g[d]=mezcla(c_,(255,255,255),.35)
    G_=Image.fromarray(np.repeat(np.repeat(g,2,0),2,1)).convert('RGBA');sp=Image.fromarray(PEL[i]['ch'][1]);sp1=Image.fromarray(PEL[i]['ch'][0])
    for k,(px,py) in enumerate(((22,36),(150,24),(92,58),(30,112),(156,100))):px+=rnd.randint(-8,8);py+=rnd.randint(-7,7);s_=(sp,sp1)[k%2];G_.alpha_composite(s_,(max(0,min(180-s_.width,px-s_.width//2)),max(0,py-s_.height//2)))
    G2=Image.fromarray(PEL[i]['gr'][1]);G_.alpha_composite(G2,(180-G2.width-6,214-G2.height));G_.alpha_composite(sp,(10,220-sp.height))
    G_.convert('RGB').save(A_+f'fh_{i}_{COL}.webp',lossless=True)
sas.save(A_+('sas_monstruos.webp' if COL=='monstruo' else 'sas_frutas.webp'),lossless=True,quality=90,method=6)
