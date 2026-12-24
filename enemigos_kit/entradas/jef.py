# mide cuanto del cuerpo de cada jefe queda fuera de la pantalla en su entrada y en reposo
from twb import *
import sys,json
J="""window.__M=(()=>{const C={};const al=(im,sx,sy,w,h)=>{const k=im.src+sx+','+sy;if(C[k])return C[k];const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.__o=1;D.call(g,im,sx,sy,w,h,0,0,w,h);const d=g.getImageData(0,0,w,h).data,L=[],R=[];const col=new Uint32Array(w),row=new Uint32Array(h);for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(d[(y*w+x)*4+3]>120){col[x]++;row[y]++}let bt=0,bl=0,br=0;const a=(x,y)=>d[(y*w+x)*4+3]>40;const ty=[],lx=[];for(let x=0;x<w;x++)if(a(x,0)||a(x,1))ty.push(x);for(let y=0;y<h;y++){if(a(0,y)||a(1,y))bl++;if(a(w-1,y)||a(w-2,y))br++}return C[k]={col,row,w,h,ty,bl,br}};
const D=CanvasRenderingContext2D.prototype.drawImage;let on=null;
CanvasRenderingContext2D.prototype.drawImage=function(im,...a){if(on&&this===__t.ev('ctx')&&a.length===8&&im.src&&on.t.some(q=>im.src.includes('/a/'+q+'_'))){const m=this.getTransform(),dp=__t.ev('dpr'),W=__t.ev('W'),FH=__t.ev('FH'),A=al(im,a[0],a[1],a[2],a[3]);if(this.globalAlpha>.3){let T=0,l=0,r=0,tp=0,x0=1e9,x1=-1e9;for(let x=0;x<A.w;x++)if(A.col[x]){const X=(m.a*(a[4]+(x+.5)/A.w*a[6])+m.e)/dp;T+=A.col[x];if(X<0)l+=A.col[x];if(X>W)r+=A.col[x];x0=Math.min(x0,X);x1=Math.max(x1,X)}let y0=1e9;for(let y=0;y<A.h;y++)if(A.row[y]){const Y=(m.d*(a[5]+(y+.5)/A.h*a[7])+m.f)/dp;if(Y<0)tp+=A.row[y];y0=Math.min(y0,Y)}on.r.push([on.k,+(l/T).toFixed(3),+(r/T).toFixed(3),+(tp/T).toFixed(3),Math.round(x0),Math.round(x1),Math.round(y0),+m.a.toFixed(2),((m.d*a[5]+m.f)/dp>4?A.ty.length*a[6]/A.w:0)|0,((m.a*a[4]+m.e)/dp>4?A.bl*a[7]/A.h:0)|0,((m.a*(a[4]+a[6])+m.e)/dp<W-4?A.br*a[7]/A.h:0)|0,a[0]/a[2]+a[1]/a[3]*6])}}return D.call(this,im,...a)};
return{go(t){on={t,r:[],k:''}},k(x){on.k=x},r(){return on.r}}})()"""
def corre(sts,wh=(360,717),fotos=None,ts=None):
    out={}
    with sync_playwright() as p:
        b,pg,er,bad=abre(p);E=lambda j:pg.evaluate("(j)=>__t.ev(j)",j);pg.set_viewport_size({'width':wh[0],'height':wh[1]})
        ini(pg,20,('rider','mary','dakota'),60,2);E("s.d7=1;s.calPop=today();TIPS.forEach(q=>s.tut.tp[q.k]=1);buildSkills();hp=maxHp()");pg.evaluate(J)
        E("window.__up=update;update=()=>{};stoNeed=()=>false")
        for st in sts:
            k=E(f"s.stage={st};s.dif=0;hold=null;LOB.on=false;mode='farm';stGo();JSON.stringify([DGST[{st}],DGS[DGST[{st}]].p,DGS[DGST[{st}]].name])");k=json.loads(k)
            pg.wait_for_timeout(150)
            for _ in range(80):
                E("window.__up(.02)")
                if E("!!(foes[0]&&foes[0].dg&&foes[0].rt>0)"):break
                pg.wait_for_timeout(60)
            E(f"__M.go(['{k[1]}'])")
            D=json.loads(E("JSON.stringify([DGX.dur.in,DGX.tt,DGX.cin||DGX.dur.in])"));im=[]
            t=0
            while t<D[0]+1:
                E(f"window.__up(.1);__M.k(+foes[0].rt.toFixed(2)+(foes[0].dgs==='in'?0:100));draw()");t+=.1
                if fotos and any(abs(t-(x if x<50 else D[1]+x-100 if x<150 else D[0]+.6))<.051 for x in fotos):import base64;im.append(Image.open(io.BytesIO(base64.b64decode(E("draw();ctx.canvas.toDataURL('image/jpeg',.8)").split(',')[1]))).convert('RGB'))
            out[st]=(k,D,json.loads(E("JSON.stringify(__M.r())")),im);E("fighting=false;foes=[];DCT=null")
        print('errores',er[:3],list(bad)[:3]);b.close()
    return out
def res(o):
    for st,(k,D,R,_) in o.items():
        R=[r for r in R if r[0]!=''];w=[r for r in R if .9<=r[0]<100];z=[r for r in R if r[0]>=100]
        f=lambda L,i:max([r[i] for r in L] or [0])
        cu=lambda i:(lambda b:[r[0] for r in R if r[0]<100 and r[i]>b+14])(f(z,i))
        g=lambda L:(f'{len(L)}cuadros {min(L)}-{max(L)}s') if L else '-'
        print(st,k[2],'| fuera izq %.0f der %.0f arr %.0f%%'%(100*f(w,1),100*f(w,2),100*f(w,3)),'z',f(w,7)/2,'| cortes arriba',g(cu(8)),'izq',g(cu(9)),'der',g(cu(10)))
if __name__=='__main__':
    a,b=map(int,sys.argv[1:3]);res(corre(range(a*10,b*10+1,10)))
