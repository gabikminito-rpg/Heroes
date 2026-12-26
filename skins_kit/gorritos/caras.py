from PIL import Image,ImageDraw
import numpy as np,cv2,glob,json
R='/home/claude/gabikminito-rpg/heroes/a/'
ID='claude dakota solenne hiedra aramis sakura pixie patina lupa hoplita merengue cosmo morgana nova mei carmin miel melodia ancla chilena ola tala bigotes zumbi estoque aurelia roxy lumina cronia tomo vesper estela faro dojo disco cromo arcana flecha reloja paleta coral circa brasa flora confeti girasol curita hogaza anzuelo moka clic aguja chispa mariposa'.split()
o=Image.new('RGB',(9*220,6*250),(150,190,160));d=ImageDraw.Draw(o);J={}
for n,i in enumerate(ID):
    im=Image.open(R+f'nl_{i}_i.webp').convert('RGBA');a=np.array(im)[...,3]>100;c=a.any(0)
    # ancho del primer cuadro: corte por huecos anchos, minimo 90
    x=int(np.flatnonzero(c)[0]);e=x;gap=0
    for q in range(x,min(len(c),x+400)):
        if c[q]:e=q;gap=0
        else:gap+=1
        if gap>5 and e-x>85:break
    m=im.crop((x,0,e+1,im.height));m=m.crop(m.getbbox());b=np.array(m);L=b[...,:3].max(-1);k=((L<58)&(b[...,3]>200)).astype(np.uint8)
    # ojos: dos rectangulos oscuros parejos
    best=None;s=np.zeros((21,60));
    nn,l,st,ce=cv2.connectedComponentsWithStats(k,connectivity=4);B=[(st[q],ce[q]) for q in range(1,nn) if 5<=st[q][2]<=15 and 9<=st[q][3]<=24 and st[q][4]>.6*st[q][2]*st[q][3] and 40<ce[q][1]<110]
    for p in B:
        for r in B:
            dx=r[1][0]-p[1][0];dy=abs(r[1][1]-p[1][1])
            if 18<dx<42 and dy<5:
                v=dy+abs(dx-30)*.4+abs(p[0][4]-r[0][4])*.05
                if best is None or v<best[0]:best=(v,(p[1][0]+r[1][0])/2,(p[1][1]+r[1][1])/2)
    J[i]=(best and [round(best[1]),round(best[2])],m.size);m.save(f'/tmp/m_{i}.png')
    g=(n%9*220,n//9*250);o.paste(m.crop((0,0,215,235)),(g[0]+4,g[1]+14),m.crop((0,0,215,235)));d.text((g[0]+3,g[1]+1),f'{i} {m.size} {J[i][0]}',fill='black')
    if best:X,Y=g[0]+4+best[1],g[1]+14+best[2];d.ellipse((X-3,Y-3,X+3,Y+3),fill='red')
o.save('/home/claude/t54.png');json.dump(J,open('/tmp/ojos.json','w'));print([i for i in ID if not J[i][0]])
