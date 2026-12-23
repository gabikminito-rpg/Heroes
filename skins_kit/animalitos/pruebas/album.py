from PIL import Image,ImageDraw,ImageFont
import glob,json
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)];B=next((f for k in('Fredoka','Baloo','Poppins-Bold','DejaVuSans-Bold','LiberationSans-Bold') for f in F if k in f),F[0]);f1=ImageFont.truetype(B,40)
N=dict(mary='Mary · Abejita',rider='Rider · Murciélaga',lana='Lana · Lobita feroz',brisa='Brisa · Pingüina',astra='Astra · Ajolota',garra='Freya · Osita polar',ovillo='Aurora · Gatita',brigid='Bridget · Narval',centella='Centella · Guepardo',lienza='Lienza · Pulpita',atena='Atena · Erizo',lubu='Lubu · Potrilla',kagura='Kagura · Panda',thordis='Thordis · Cabrita',zenobia='Zenobia · Vaquita',cipria='Cipria · Flamenquita',apolonia='Apolonia · Leoncita',adama='Adama · Monita',susanoa='Susanoa · Viborita',sora='Sora · Tiburoncita',rin='Rin · Zorrita',yuzu='Yuzu · Capibara',tama='Tama · Koala',mika='Mika · Ranita',pip='Pip · Mapache',nori='Nori · Conejita',kiko='Kiko · Shiba')
L=list(N)
for a in range(3):
    o=Image.new('RGB',(3*790+10,3*650+10),(24,16,30))
    for k,i in enumerate(L[a*9:a*9+9]):
        im=Image.open(f'p_{i}.png').convert('RGB').crop((0,190,780,830));x,y=10+k%3*790,10+k//3*650;o.paste(im,(x,y));d=ImageDraw.Draw(o);d.text((x+14,y+586),N[i],font=f1,fill='#fff3d2',stroke_width=6,stroke_fill='#170f0a')
    o.save(f'Animalitos en pelea {a+1}.png');print(o.size)
