/* dónde está la cabeza en un cuadro de animación: el círculo más grande que cabe arriba del dibujo.
   Regresa [x, y, radio] en píxeles del cuadro, o null */
function krHead(im,sx,sy,w,h,ax){const F=Math.max(1,h/90),W=Math.round(w/F),H=Math.round(h/F);let c=krHead.c;if(!c)c=krHead.c=document.createElement('canvas');if(c.width<W||c.height<H){c.width=Math.max(c.width,W);c.height=Math.max(c.height,H)}const x=c.getContext('2d',{willReadFrequently:true});x.clearRect(0,0,c.width,c.height);x.imageSmoothingEnabled=false;x.drawImage(im,sx,sy,w,h,0,0,W,H);let d;try{d=x.getImageData(0,0,W,H).data}catch(e){return null}
  const D=new Float32Array(W*H);let y0=-1,y1=0;for(let j=0;j<H;j++)for(let i=0;i<W;i++){const a=d[(j*W+i)*4+3]>140;D[j*W+i]=a?99:0;if(a){if(y0<0)y0=j;y1=j}}if(y0<0)return null;
  for(let j=0;j<H;j++)for(let i=0;i<W;i++){const q=j*W+i;if(!D[q])continue;D[q]=Math.min(D[q],(i?D[q-1]:0)+1,(j?D[q-W]:0)+1,(i&&j?D[q-W-1]:0)+1.414,(j&&i<W-1?D[q-W+1]:0)+1.414)}
  for(let j=H-1;j>=0;j--)for(let i=W-1;i>=0;i--){const q=j*W+i;if(!D[q])continue;D[q]=Math.min(D[q],(i<W-1?D[q+1]:0)+1,(j<H-1?D[q+W]:0)+1,(i<W-1&&j<H-1?D[q+W+1]:0)+1.414,(j<H-1&&i?D[q+W-1]:0)+1.414)}
  const X=ax!=null?ax/F:W/2,hh=y1-y0;let b=-1,bx=0,by=0,br=0;for(let j=y0;j<y0+hh*.62;j++)for(let i=0;i<W;i++){const v=D[j*W+i];if(v<3)continue;const s=v-Math.abs(i-X)*.09-Math.max(0,(j-y0)/hh-.3)*v*.5;if(s>b){b=s;bx=i;by=j;br=v}}
  return b<0?null:[(bx+.5)*F,(by+.5)*F,br*F]}
