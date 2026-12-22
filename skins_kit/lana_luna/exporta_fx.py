"""exporta los efectos: ../../a/px_lana_luna_*.webp"""
import fx,os
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__));SAL=os.path.join(AQ,'..','..','a','')
for k in 'asu':
    fn,n=fx.F[k];F=[fn(f) for f in range(n)];z=2 if k=='a' else 1;c=9 if k=='a' else 10;w,h=F[0].size;S=Image.new('RGBA',(w*z*c,h*z*-(-n//c)));[S.paste(f.resize((w*z,h*z),0),(i%c*w*z,i//c*h*z)) for i,f in enumerate(F)];S.save(SAL+f'px_lana_luna_{k}.webp',lossless=True,method=6)
