exec(open('kit.py').read());size(160,160)
D=[('Cometa',lambda im,f:cometa(im,112,80,22,f,P('vacio'),'luz')),
('Bola oscura',lambda im,f:cometa(im,116,80,22,f,P('fuego'),'oscuro',False,4,.8)),
('Trueno',lambda im,f:rayo(im,(80,4),(80,140),f%20,P('rayo'))),
('Impacto',lambda im,f:impacto(im,80,80,36,f%26,P('sangre'),2)),
('Corona',lambda im,f:corona(im,80,104,58,f%26,P('luz'))),
('Burbujas',lambda im,f:burbujas(im,80,92,44,f%28,P('fuego'),3)),
('Dominio',lambda im,f:dominio(im,80,92,68,f,P('hielo'))),
('Vortice',lambda im,f:vortice(im,80,80,60,f,P('vacio'))),
('Tajo rayo',lambda im,f:tajo_rayo(im,('arc',72,84,58,-2.7,1.2,.9),f%24,22,P('hielo'),34,3)),
('Pincel',lambda im,f:[pincel(im,80,80,60-z*14,z*1.9,z*1.9+3.6,(f%26)-z*4,18,P(('agua','rosa','hielo')[z]),22,6,(1,.5,1)[z],z+3) for z in range(3)]),
('Fuego espiral',lambda im,f:vortice(im,80,80,60,f,P('fuego'),1,1,4,False,3)),
('Volcan',None)]
def volcan(im,f):
    f=f%34;p=P('fuego')
    if f>=2:
        q=random.Random(5);k=(f-2)/32
        for i in range(24):
            t=f-2-i*.32;h=i/24
            if t<0:continue
            g=eo(t/6);x=80+q.uniform(-1,1)*(14+30*h**1.4)*g;y=122-(12+82*h)*g-8*k;r=(13+10*h)*g*q.uniform(.8,1.2);hh=cl((k-.45)/.5);m=cir(x,y,r)
            if hh>0:m&=~cir(x+r*.2,y+r*.25,r*hh**.7*1.04)
            c=(p[1],p[0],p[5],(48,38,46)) if h<.3 and k<.5 else (p[0],(84,40,44),(58,44,52),(40,32,42)) if k<.4 else ((92,76,86),(74,60,70),(56,46,56),(40,32,42));im[grow(m)&~m]=c[3];im[m]=c[2];im[m&cir(x-r*.18,y-r*.2,r*.74)]=c[1];im[m&cir(x-r*.32,y-r*.38,r*.36)]=c[0]
        for z in range(4):t=(f-6-z*4);arco(im,(48+z*20,96-z*12),(66+z*16,40+z*8),t,[p[0],(230,20,40),(255,60,60),WH,p[4],p[5]],11,1.8,z,7) if 0<=t<7 else None
    burbujas(im,80,118,30,f,p,8,26,9)
D[-1]=('Volcan',volcan)
if __name__=='__main__':
    ALL={}
    for n,fn in D:
        fr=[]
        for f in range(52):im=new();fn(im,f);fr.append(im)
        ALL[n]=np.stack(fr)
    np.savez_compressed('demo.npz',**ALL)
    R=[]
    for n,A in ALL.items():
        G=resplandor([A[f] for f in(1,3,5,8,11,14,18,22)]);o=[]
        for g in G:b=np.zeros((160,160,3));b[:]=(46,44,60);a=g[...,3:]/255;o.append((b*(1-a)+g[...,:3]*a).astype(np.uint8))
        R.append(np.hstack(o))
    for z in range(2):Image.fromarray(np.vstack(R[z*6:z*6+6])).save(f'k{z}.png')
