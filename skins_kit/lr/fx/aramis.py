exec(open('/tmp/fx4/base5.py').read())
# --- basico: estocada que deja una rosa clavada
def at_a(im,f,S):
    punta(im,(-6,56),(112,43),f,12,PRS,15,3)
    e=f-2
    if 0<=e<14:
        g=eo((e+1)/4)*(1-cl((e-8)/5))
        if g>.1:
            for i in range(3):leaf(im,92+cos(2.2+i*1.6)*15*g,43+sin(2.2+i*1.6)*15*g,7*g,2.2+i*1.6+pi/2,ESPI)
            rosa_(im,92,43,19*g,f*.05,RSN,g,RSA)
        petalos(im,92,43,e,13,12,40,RSA,4,20,5.5);polvo(im,92,43,e,9,8,36,[ORA[3],RSA[3],WH],2,8)
    if f==1:im[star(96,43,34)]=WH
# --- habilidad: estocada + tajo circular (cuadros 3 y 10)
def at_s(im,f,S):
    k=eo((f-7)/12)*(1-cl((f-24)/6))   # aro de espinas que queda
    if k>.05:
        P_=[(100+46*cos(a),76+40*sin(a)) for a in np.linspace(-2.6,-2.6+TAU*.98,60)];espina(im,P_,2.1*k,ESPI,eo((f-7)/9),6)
        for i in range(4):
            a=-2.6+(i+.5)*TAU/4;q=eo((f-11-i)/4)*k
            if q>.2:rosa_(im,100+46*cos(a),76+40*sin(a),8.5*q,i,RSN if i%2 else RSA,q,RSA)
    punta(im,(6,104),(128,66),f,12,PRS,17,5)
    hit(im,100,74,f-3,[RSA[1],RSA[2],RSA[3],RSA[4],RSA[4],WH],.95)
    j=f-6
    if 0<=j<24:riel(im,min(29,round(j*1.35)),.42,0,'ROSA',136,76)
    hit(im,100,74,f-10,[RSA[1],RSA[2],ORA[3],RSA[4],RSA[4],WH],1.35);petalos(im,100,72,f-10,20,18,62,RSA,8,30,6.5);polvo(im,100,72,f-10,12,10,50,[ORA[3],RSA[3],WH],5,8)
# --- ultimate: jardin de espinas, una rosa por golpe y al final la gran rosa negra
PT=[(60,64),(166,60),(112,36),(66,114),(160,112),(112,82)];HT=[15,20,25,30,35,40]
def cam(a,b,cu,n=26):
    mx,my=(a[0]+b[0])/2-(b[1]-a[1])*cu,(a[1]+b[1])/2+(b[0]-a[0])*cu
    return [((1-t)**2*a[0]+2*t*(1-t)*mx+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*my+t*t*b[1]) for t in np.linspace(0,1,n)]
def at_u(im,f,S):
    g=1-cl((f-58)/8)
    if g>.05:
        for i,x0 in enumerate((26,70,154,198)):   # zarzas que salen del suelo
            k=eo((f-1-i*2)/14);P_=[(x0+(10+8*(i%2))*sin(t*4.2+i)*(1-t*.3)*(1 if i<2 else -1)+(34*t if i<2 else -34*t),156-(116+10*(i%2))*t*k) for t in np.linspace(0,1,46)];espina(im,P_,2.7*g,ESPI,1,6)
        for i in range(5):
            k=eo((f-HT[i]-1)/6)
            if k>0:espina(im,cam(PT[i],PT[i+1],.2*(-1)**i),2.1*g,ESPI,k,6)
    for i,((x,y),h) in enumerate(zip(PT,HT)):
        j=f-h;d=(-1)**i
        if j>=0:
            q=eo((j+1)/5)*(1-cl((f-46-i)/5))
            if q>.08:
                for z in range(3):b=z*TAU/3+i;leaf(im,x+cos(b)*15*q,y+sin(b)*15*q,8*q,b+pi/2,ESPI)
                rosa_(im,x,y,(17 if i<5 else 19)*q*(1+.16*(1-cl(j/5))),i+j*.02,RSA if i%2 else RSN,q,RSA)
        punta(im,(x-86*d,y+44-12*(i%3)),(x+34*d,y-16+6*(i%3)),j+1,13,PRS,18,i)
        hit(im,x,y,j,[RSA[1],RSA[2],ORA[3],RSA[4],RSA[4],WH],1.25);petalos(im,x,y,j,16,10,46,RSA,i,26,6)
    j=f-46   # la gran rosa
    if -6<=j<14:
        q=eo((j+6)/7)*(1+.10*sin(pi*cl(j/4)))*(1-cl((j-9)/5));rosa_(im,112,82,52*q,-.2+j*.03,RSN,cl((j+7)/8),RSA)
        if j<0:aro(im,112,82,96-14*(j+6),96-14*(j+6),2,RSA[3],RSA[0])
    if j>=3:
        e=j-3
        if e<1:im[star(112,82,120)]=WH
        hit(im,112,82,e,[RSA[1],RSA[2],ORA[3],RSA[4],RSA[4],WH],2.6,.8,11);petalos(im,112,78,e,26,54,128,RSA,31,46,9);polvo(im,112,82,e,20,26,104,[ORA[3],RSA[3],ORA[4],WH],7,16)
        if e<13:aro(im,112,82,20+92*eo(e/9),16+74*eo(e/9),max(1.4,7*(1-e/13)),RSA[3],RSA[0])
    piso(im,158)
if __name__=='__main__':
    k=sys.argv[1];d=dict(a=(128,88,18,at_a,1,4,10),s=(180,144,34,at_s,1,7,10),u=(224,160,76,at_u,1,9,10))[k];fr=salva('px_aramis_rosa_'+k,*d);Q=dict(a=[0,1,2,3,5,7,10,13],s=[2,4,7,9,10,12,14,17,20,24,28,31],u=[6,14,16,21,26,31,36,41,45,48,49,51,54,58,63,69])[k];ver(fr,Q,4,dict(a=3,s=2,u=2)[k],f'/tmp/fx4/v_{k}.png')
