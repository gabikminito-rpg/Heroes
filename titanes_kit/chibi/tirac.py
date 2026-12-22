import sys,importlib; sys.path[:0]=['/home/claude/titan','/home/claude/titan/chibi']
from rigc import *; from ver import junta
h=sys.argv[1]; from animc import anims; AN=anims(h); L=[]
for q in sys.argv[2:]:
    a,fr=q.split(':'); L+=[corta(chibi(h,**AN[a][0](int(i)))) for i in fr.split(',')]
xs=[l.getbbox() for l in L]; b=(min(x[0] for x in xs),min(x[1] for x in xs),max(x[2] for x in xs),max(x[3] for x in xs)); junta([l.crop(b) for l in L],z=1,cols=6)
