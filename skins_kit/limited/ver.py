from vt import *
def par(id,o,z=6,k='I',j=0,nom=None):
    a=np.array(cel(id,k,j));h=max(a.shape[0],o.shape[0]);w=a.shape[1];W=o.shape[1];bx=[]
    q=Image.new('RGB',((w+W)*z,h*z),(92,150,110))
    A_=Image.fromarray(a).resize((w*z,a.shape[0]*z),0);O=Image.fromarray(o).resize((W*z,o.shape[0]*z),0);q.paste(A_,(0,(h-a.shape[0])*z),A_);q.paste(O,(w*z,(h-o.shape[0])*z),O)
    ma=np.array(q)!=np.array((92,150,110));c=np.where(ma.any(2).any(0))[0];r=np.where(ma.any(2).any(1))[0];q=q.crop((max(0,c[0]-20),max(0,r[0]-20),c[-1]+20,r[-1]+20));q.save(f'/tmp/sk/p_{nom or id}.png');print(q.size)
