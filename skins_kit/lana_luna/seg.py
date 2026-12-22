from base import *
import cv2
def hsv(a):
    q=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32);return q[...,0]*2,q[...,1]/255,q[...,2]/255
def cc(m,mn=6):
    n,l,st,c=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);return l,[(i,*st[i],*c[i]) for i in range(1,n) if st[i][4]>=mn]   # i,x,y,w,h,area,cx,cy
def dil(m,r):return cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
def ero(m,r):return cv2.erode(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
def clases(k,i):
    a=fr(k,i);h,s,v=hsv(a);al=a[...,3]>90;M={}
    M['ol']=al&(v<.27)
    M['az']=al&(h>196)&(h<245)&(s>.17)&(v>.3)
    M['te']=al&(h>=145)&(h<=196)&(s>.12)&(v>.3)
    M['br']=al&((h<44)|(h>345))&(s>.42)&(v>.2)&(v<.80)
    M['pi']=al&((h<44)|(h>345))&(s>.10)&(v>=.72)&~M['br']&~((s<.16)&(v>.96)&(h>40))
    M['bl']=al&(v>.55)&(s<=.17)&~M['pi']&~M['te']
    return a,M
if __name__=='__main__':
    C=dict(ol=(0,0,0),az=(40,90,230),te=(0,220,200),br=(150,70,20),pi=(255,170,140),bl=(235,235,235))
    def v(k,i):
        a,M=clases(k,i);o=np.zeros_like(a);o[a[...,3]>90]=(255,0,255,255)
        for n,c in C.items():o[M[n]]=(*c,255)
        return o
    hoja('a',[0,4,8,14,20,26],3,3,fn=v,out=TMP+'c1.png',crop=(0,0,222,188))
