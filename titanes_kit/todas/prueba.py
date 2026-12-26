import sys; from g_sr import *; import mov
def tira(id,st,out,n=10,lz=(660,470,250,310)):
    Uq,S,X,Y=mov.sec(st); L=[int(i*(mov.E[st]['n']-1)/(n-1)) for i in range(n)]; I=[]
    for h in mov.E[st]['h']:
        if h not in L: L.append(h)
    L=sorted(L)[:16]
    for t in L:
        if S[t]<0: I.append(Image.new('RGBA',(10,10))); continue
        a=corta(titan(id,lz=lz,**Uq[S[t]])).transpose(0); o=Image.new('RGBA',a.size); o.paste(a,(X[t],Y[t])); I.append(o)
    B=[i.getbbox() for i in I if i.getbbox()]; x0=min(b[0] for b in B); x1=max(b[2] for b in B); y0=min(b[1] for b in B); y1=max(b[3] for b in B)
    w=x1-x0+4; o=Image.new('RGB',(w*8,(y1-y0+4)*(-(-len(I)//8))),(70,78,104))
    for k,i in enumerate(I):
        if i.size[0]>10: c=i.crop((x0,y0,x1,y1)); o.paste(c,(k%8*w,k//8*(y1-y0+4)),c)
    o.save(out); print(o.size,L)
if __name__=='__main__': tira(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else '/tmp/v/t.png')
