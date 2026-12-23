exec(open('/tmp/fx4/base5.py').read())
LMP=[(0,-1.12),(.16,-.70),(.40,-.80),(.32,-.42),(.80,-.52),(.72,-.24),(1.04,.02),(.66,.14),(.74,.42),(.24,.34),(.10,.46),(.06,1.05),(-.06,1.05),(-.10,.46),(-.24,.34),(-.74,.42),(-.66,.14),(-1.04,.02),(-.72,-.24),(-.80,-.52),(-.32,-.42),(-.40,-.80),(-.16,-.70)]
def arce(im,x,y,s,a,p=MAPL,fl=1):
    """hoja de maple"""
    if s<3:im[cir(x,y,max(1,s*.7))]=p[2 if s<2 else 3];return
    m=pm(tr(LMP,a,s,x,y,fl));im[grow(m)]=p[0];im[m]=p[2];im[m&~sft(m,max(1,int(s*.09)),max(1,int(s*.12)))]=p[3]
    if s>6:
        q=np.zeros((H,W),bool)
        for b in((0,.40),(0,-.9)),((0,.2),(.66,-.36)),((0,.2),(-.66,-.36)),((0,.3),(.72,.02)),((0,.3),(-.72,.02)):q|=path(tr(list(b),a,s,x,y,fl),max(.5,s*.035))
        im[q&m]=p[4];im[path(tr([(0,.42),(0,1.05)],a,s,x,y,fl),max(.6,s*.05))]=p[1]
PALS=[MAPL,OTO,[(80,36,10),(176,92,16),(240,170,40),(255,216,96),(255,246,190),WH],[(60,10,20),(120,20,34),(176,34,44),(226,72,60),(255,160,120),WH]]
def hojas(im,x,y,j,T,n,R,sd=0,g=20,s0=8,vi=0):
    q=random.Random(sd);k=j/T
    if not 0<=k<1:return
    for i in range(n):
        a=q.uniform(0,TAU);d=R*q.uniform(.3,1)*eo(k*1.5);xx=x+cos(a)*d+5*sin(j*.3+i)+vi*k;yy=y+sin(a)*d*.72+g*k*k;s=s0*q.uniform(.55,1.1)*(1-k)**.45
        if k<q.uniform(.65,1):arce(im,xx,yy,s,a+j*.18*(1 if i%2 else -1),PALS[i%4],max(.3,abs(cos(j*.22+i))))
def calab(im,x,y,s,luz=0,cara=1,p=None,tallo=1):
    """calabaza; luz 0..1 = que tan prendida"""
    p=p or [(84,28,8),(170,64,14),(232,112,28),(255,160,52),(255,214,124),WH]
    if s<2:return
    if tallo:q=path(tr([(0,-.7),(.05,-1.0),(.22,-1.18)],0,s,x,y),.13*s,.08*s);im[grow(q)]=ESPI[0];im[q]=ESPI[3]
    M=np.zeros((H,W),bool)
    for dx,w in((-.66,.42),(.66,.42),(-.36,.5),(.36,.5),(0,.46)):
        m=ell(x+dx*s,y,w*s,.80*s);M|=m;im[grow(m)]=p[0];im[m]=p[2];im[m&~sft(m,max(1,int(s*.10)),max(1,int(s*.10)))]=p[3];im[m&~sft(m,-max(1,int(s*.10)),-max(1,int(s*.08)))]=p[1]
    if cara:
        C_=(255,246,170) if luz>.5 else (255,206,90) if luz>.1 else p[0]
        for P_ in([(-.52,-.06),(-.14,-.06),(-.36,-.42)],[(.14,-.06),(.52,-.06),(.36,-.42)],[(-.06,.12),(.06,.12),(0,-.02)],[(-.62,.18),(-.40,.26),(-.30,.18),(-.14,.30),(0,.20),(.14,.30),(.30,.18),(.40,.26),(.62,.18),(.40,.52),(.22,.58),(.12,.46),(-.10,.60),(-.24,.48),(-.40,.52)]):
            m=pm(tr(P_,0,s,x,y));im[grow(m)&M]=p[0];im[m]=C_
        if luz>.5:
            r=np.hypot(X-x,(Y-y));im[(r<s*(1.5+.08*sin(luz*9)))&(im==np.array(G)).all(2)&(BAY<.22*luz)]=p[3]
# --- basico: hoja de maple gigante que gira
def at_a(im,f,S):
    cx,cy=80,44
    if f<16:
        for i in range(11):
            k=(f*.08+i/11)%1;x=cx-10-66*k;y=cy+(-14,10,-6,16,3,-17,8,-10,14,-3,12)[i]*(.4+.8*k)*(1 if i%2 else 1)
            if i%3==2:im[star(round(x),round(y),7*(1-k)+1.5)]=ORA[4]
            else:arce(im,x,y,7.5*(1-.55*k),f*.4+i*1.3,PALS[i%4],max(.35,abs(cos(f*.3+i))))
        for z in range(2):   # viento
            m=path([(cx-6-q*3.4,cy+(9 if z else -9)*(1-q/22)+4*sin(q*.42-f*.8+z*2)) for q in range(19)],2.6,.5);im[grow(m)]=OTO[1];im[m]=OTO[4]
        arce(im,cx,cy,24,f*.52,MAPL);im[star(cx+4,cy-3,12+5*(f%2))]=WH;return
    e=f-16;hit(im,cx,cy,e,[OTO[1],MAPL[2],OTO[3],OTO[4],ORA[4],WH],1.05);hojas(im,cx,cy,e,10,16,44,3,10,10);polvo(im,cx,cy,e,10,9,40,[ORA[3],ORA[4],OTO[3]],2,6)
# --- habilidad: la calabaza crece de la raiz y se cierra (18)
def reja_(im,x,y,s,ab,luz):
    """jaula de calabaza: gajos huecos que dejan ver adentro"""
    p=[(84,28,8),(170,64,14),(232,112,28),(255,160,52),(255,214,124),WH]
    for sd,dx in((-1,.92),(1,.92),(-1,.50),(1,.50),(1,0)):
        P_=[(x+sd*s*(dx+ab*.55*(1-u)*1.0)*sin(pi*(.10+.84*u)),y+s*(-.86+1.72*u)*(1 if 1 else 1)-ab*s*.25*(1-u)) for u in np.linspace(0,1,17)];w=(4.6 if dx>.8 else 3.9)*s/42
        m=path(P_,w,w*.9);im[grow(m)]=p[0];im[m]=p[2];im[m&~sft(m,1,1)]=p[3];im[path(P_,w*.28)]=p[4]
def at_s(im,f,S):
    cx,by=72,126;g=1-cl((f-46)/7);k=eo((f+1)/13);s=45*k*g;y=by-s*.80
    cracks(im,cx,by+6,min(f,14),OTO[3],OTO,7) if f<44 else 0
    for i in range(4):   # raices con hojas
        d=-1 if i%2 else 1;L=(52-12*(i//2))*eo((f-i)/10)*g;P_=[(cx+d*(8+L*u),by+4-9*sin(u*pi)*(1 if i<2 else 1.7)+3*sin(u*6+i)) for u in np.linspace(0,1,13)]
        if L>6:
            m=path(P_,3.2*g,1);im[grow(m)]=WOOD[0];im[m]=WOOD[2];im[m&~sft(m,0,1)]=WOOD[4]
            for z in(5,9,12):arce(im,P_[z][0],P_[z][1]-4,8*g*eo((f-6-z*.5)/4),d*.6+z,PALS[(z+i)%4])
    if s>4:
        ab=(1-eo((f-12)/6)) if f<18 else 0;tb=1.6*sin(f*1.9) if 19<=f<27 or f%11<3 and f<46 else 0;reja_(im,cx+tb,y,s,ab,1)
        q=path([(cx+tb,y-s*.80),(cx+tb+2,y-s*1.02),(cx+tb+9,y-s*1.16)],4.4*g,2.6*g);im[grow(q)]=ESPI[0];im[q]=ESPI[3]
        for d in(-1,1):arce(im,cx+tb+d*13*g,y-s*.98,11*g*eo((f-8)/5),d*1.1,PALS[d%4])
        if f>=17:   # ojos y boca prendidos entre los gajos
            u=(.75+.25*sin(f*.8))
            for P_ in([(-.50,-.12),(-.14,-.06),(-.38,-.42)],[(.14,-.06),(.50,-.12),(.38,-.42)],[(-.56,.22),(-.36,.32),(-.20,.24),(0,.34),(.20,.24),(.36,.32),(.56,.22),(.30,.52),(0,.58),(-.30,.52)]):
                m=pm(tr(P_,0,s,cx+tb,y));im[grow(grow(m))]=(150,50,10);im[grow(m)]=(255,170,50);im[m]=(255,246,170) if u>.7 else (255,224,120)
    if 4<f<46:
        for i in range(5):u=((f*.03+i/5)%1);arce(im,cx+(-56,48,-30,60,8)[i]+7*sin(u*8+i),14+112*u,7*sin(pi*u)+1.5,u*7+i,PALS[i%4],max(.35,abs(cos(u*12+i))))
    j=f-18;hit(im,cx,86,j,[OTO[1],MAPL[2],OTO[3],OTO[4],ORA[4],WH],1.6);hojas(im,cx,84,j,18,18,68,5,26,10);polvo(im,cx,86,j,14,12,56,[ORA[3],ORA[4],OTO[3]],2,8)
    if 0<=j<12:aro(im,cx,by+4,10+56*eo(j/8),3+10*eo(j/8),max(1.3,5*(1-j/12)),OTO[3],OTO[0])
    piso(im,142)
# --- ultimate: el bosque se pone rojo de golpe
HT=[6,10,14,20,23];T_=[(56,.95),(168,1.0),(112,1.28),(20,.66),(204,.68)]
def arbol(im,x,s,k,f,n,pal):
    if k<=.02:return
    y0=150;sw=2*sin(f*.12+n);H_=80*s*k
    tk=pm([(x-10*s,y0),(x-5*s,y0-H_*.5),(x-6*s+sw,y0-H_*.8),(x+6*s+sw,y0-H_*.8),(x+5*s,y0-H_*.5),(x+11*s,y0)])
    for q in(-1,1):tk|=path([(x+q*4*s,y0-4),(x+q*16*s,y0-2),(x+q*26*s,y0+2)],3.4*s,1);tk|=path([(x,y0-H_*.6),(x+q*14*s*k+sw,y0-H_*.86)],3*s,1.6)
    sh3(im,tk,WOOD,2);c=np.zeros((H,W),bool);v=np.zeros((H,W))
    for dx,dy,r in((0,-1.05,20),(-20,-.86,16),(20,-.86,16),(-11,-1.2,15),(12,-1.2,15),(0,-.76,15)):
        a,b,R=x+dx*s*k+sw*1.4,y0+dy*80*s*k,r*s*k;q=np.hypot(X-a,Y-b);e=R*(1+.09*np.sin(9*np.arctan2(Y-b,X-a)+n));c|=q<e;v=np.where(q<e,np.maximum(v,.95-np.hypot(X-a+.35*R,Y-b+.4*R)/(R+.1)*.6),v)
    im[grow(c)]=pal[0];grad(im,c,np.clip(v,0,.999),pal[1:5],.5)
    q=random.Random(n)
    for z in range(9):
        kk=eo((k-.6)*2.5)
        if kk>.2:arce(im,x+q.uniform(-26,26)*s*k,y0-H_*q.uniform(.72,1.3),6.5*s*kk,q.uniform(-1,1)+.2*sin(f*.2+z),PALS[(n+z)%4])
def at_u(im,f,S):
    out=cl((f-66)/8);cracks(im,112,150,f if f<60 else 0,OTO[3],OTO,8) if f<66 else 0
    for n in(3,4,0,1,2):
        x,s=T_[n];h=HT[n]-3;k=eo((f-h)/8)*(1-out)*(1+.1*sin(pi*cl((f-h)/10)));arbol(im,x,s,k,f,n,[MAPL,OTO,PALS[3],PALS[2],MAPL][n])
    for i,(x,s,h) in enumerate(((84,13,12),(142,15,16),(38,11,19),(188,11,22),(112,20,25))):   # calabazas que se prenden
        k=eo((f-h)/5)*(1-out)*(1+.25*sin(pi*cl((f-h)/6)));l=0 if f<h+7 else .7+.3*sin(f*.6+i)
        if k>.1:calab(im,x,151-s*.7*k,s*k,l)
    for i in range(22):   # torbellino de hojas
        q=random.Random(i+7);u=(f*.022*q.uniform(.8,1.3)+q.random())%1;on=eo((f-4-i*.3)/6)*(1-out)
        if on>.15:a=u*TAU*1.3+i;R=30+92*((i%7)/7);arce(im,112+R*cos(a),82+R*.40*sin(a)+16*sin(u*9+i),(5+3.4*q.random())*on,f*.3+i,PALS[i%4],max(.3,abs(cos(f*.25+i))))
    for i,h in enumerate(HT):
        x,s=T_[i];j=f-h;y=(70,64,52,96,96)[i];hit(im,x,y,j,[OTO[1],MAPL[2],OTO[3],OTO[4],ORA[4],WH],1.5*s);hojas(im,x,y,j,20,13,60*s,i,30,9.5);polvo(im,x,y,j,14,9,50,[ORA[3],ORA[4],OTO[3]],i,8)
        if 0<=j<12:aro(im,x,150,8+44*eo(j/8)*s,2+8*eo(j/8),max(1.2,4*(1-j/12)),OTO[3],OTO[0])
    piso(im,158)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(132,88,26,at_a,2,6,9),s=(144,144,56,at_s,1,7,10),u=(224,160,80,at_u,1,8,10))[k];fr=salva('px_hiedra_otono_'+k,*d);Q=dict(a=[2,8,14,16,17,19,21,24],s=[2,6,10,14,18,20,23,28,36,44,49,53],u=[4,8,11,15,18,21,24,28,34,44,56,68])[k];ver(fr,Q,4,dict(a=3,s=2,u=2)[k],f'/tmp/fx4/v_{k}.png')
