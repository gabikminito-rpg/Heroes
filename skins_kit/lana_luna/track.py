from seg import *
import pickle
def partes(k,i):
    a,M=clases(k,i);Hh,W=a.shape[:2];R={}
    # moño: azules arriba a la izquierda
    hair=M['bl']|M['ol'];l,c=cc(M['bl'],40);big=max(c,key=lambda q:q[5]);R['pelo']=big[1:5]
    top=big[2];lft=big[1]
    l,c=cc(M['az'],10);bow=[q for q in c if q[7]<top+46 and q[6]<lft+52];
    R['bow']=(sum(q[6]*q[5] for q in bow)/sum(q[5] for q in bow),sum(q[7]*q[5] for q in bow)/sum(q[5] for q in bow),sum(q[5] for q in bow)) if bow else None
    # cara
    l,c=cc(M['pi']&~M['br'],60);c=[q for q in c if q[7]<big[2]+130];f=max(c,key=lambda q:q[5]) if c else None
    R['cara']=(f[1],f[2],f[1]+f[3],f[2]+f[4],f[5]) if f else None
    # vestido: azul de abajo
    l,c=cc(M['az'],40);v=[q for q in c if q[7]>top+75];R['ves']=(min(q[1] for q in v),min(q[2] for q in v),max(q[1]+q[3] for q in v),max(q[2]+q[4] for q in v)) if v else None
    # oveja: blanco abajo a la derecha
    l,c=cc(M['bl'],60);bot=max(q[2]+q[4] for q in c);cxv=(R['ves'][0]+R['ves'][2])/2 if v else 90
    o=[q for q in c if q[6]>cxv+30 and q[7]>R['ves'][3]-34 and q[5]>60 and q[4]<60];R['ov']=(min(q[1] for q in o),min(q[2] for q in o),max(q[1]+q[3] for q in o),max(q[2]+q[4] for q in o)) if o else None
    # cayado
    l,c=cc(M['br'],14);R['br']=[(q[1],q[2],q[3],q[4],q[5],round(q[6]),round(q[7])) for q in c]
    return R
if __name__=='__main__':
    T={(k,i):partes(k,i) for k in 'iasu' for i in range(H[k][3])};pickle.dump(T,open(TMP+'T.pkl','wb'))
    for k in 'iasu':
        print('==',k)
        for i in range(0,H[k][3],2 if k!='i' else 4):
            r=T[k,i];f=lambda t:'-' if t is None else ','.join(str(round(x)) for x in t);print(i,'bow',f(r['bow']),'| cara',f(r['cara']),'| ves',f(r['ves']),'| ov',f(r['ov']),'| br',' '.join(f"{q[0]},{q[1]},{q[2]}x{q[3]}" for q in r['br']))
