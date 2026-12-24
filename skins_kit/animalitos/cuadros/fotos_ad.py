"""fotos_ad.py : fotos de antes y despues de las 27 (fotos/ad_1.png...). Correr ANTES de pon.py: el 'antes' sale de a/"""
import json
from cuenta import *
from hojas_c import *
N=dict(mary='Mary',rider='Rider',lana='Lana',brisa='Brisa',astra='Astra',garra='Freya',ovillo='Aurora',brigid='Bridget',centella='Centella',lienza='Lienza',atena='Atena',lubu='Lubu',kagura='Kagura',thordis='Thordis',zenobia='Zenobia',cipria='Cipria',apolonia='Apolonia',adama='Adama',susanoa='Susanoa',sora='Sora',rin='Rin',yuzu='Yuzu',tama='Tama',mika='Mika',pip='Pip',nori='Nori',kiko='Kiko')
E_=[('garra','U',31),('centella','U',18),('rider','B',8),('rin','A',10),('lubu','B',14),('sora','A',8),('brigid','S',35),('ovillo','S',38),('astra','S',28),('lienza','U',11),('brisa','U',46),('lana','S',20),('mary','B',6),('kagura','B',12),('atena','A',13),('thordis','B',18),('zenobia','B',16),('cipria','B',12),('apolonia','A',19),('adama','A',9),('susanoa','S',10),('yuzu','S',8),('tama','S',4),('mika','S',8),('pip','A',24),('nori','A',9),('kiko','I',4)]
def par(i,k,j):
    F,q=skin(i,k);a=np.asarray(F[j]);d=json.load(open(f'{SAL}{i}_{k}.json'));b=cuad(np.array(Image.open(SAL+d['f']).convert('RGBA')),d['w'],d['h'],d['c'],d['n'])[j];o=[]
    for z,ax,ay in((a,q['ax'],q['ay']),(b,d['ax'],d['ay'])):   # misma ventana alrededor de los pies
        w=np.zeros((236,206,4),np.uint8);x0,y0=int(round(ax))-103,int(round(ay))-226-(34 if (i,k,j)==('garra','U',31) else 0)
        for y in range(236):
            s=y+y0
            if 0<=s<z.shape[0]:u,v=max(0,x0),min(z.shape[1],x0+206);w[y,u-x0:v-x0]=z[s,u:v]
        al=w[...,3:]/255.;o.append(np.repeat(np.repeat((w[...,:3]*al+np.array((104,132,124))*(1-al)).round().astype(np.uint8),2,0),2,1))
    return o
if __name__=='__main__':
    from PIL import ImageDraw,ImageFont
    fo=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
    for g in range(0,27,7):
        L=E_[g:g+7] if g<21 else E_[21:];c=2;R=-(-len(L)//c);o=Image.new('RGB',(c*836+12,R*516+12),(24,26,34));d=ImageDraw.Draw(o)
        for n,t in enumerate(L):
            a,b=par(*t);x,y=12+n%c*836,12+n//c*516;o.paste(Image.fromarray(a),(x,y+34));o.paste(Image.fromarray(b),(x+412,y+34));d.text((x+2,y+3),N[t[0]],font=fo(24),fill='white');d.text((x+300,y+6),'ANTES',font=fo(20),fill=(255,150,130));d.text((x+690,y+6),'DESPUÉS',font=fo(20),fill=(140,240,160))
        o.save(f'{FOTOS}ad_{g//7+1}.png');print(o.size)
