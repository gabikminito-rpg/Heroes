import sys
from PIL import Image
sys.path.insert(0,'.')
import importlib
m=importlib.import_module(sys.argv[1]);ns=[int(x) for x in sys.argv[2].split(',')];z=2
v=Image.new('RGB',(len(ns)*(240*z+6),427*z))
for i,n in enumerate(ns):
    f=getattr(m,f'f{n}')();im=Image.fromarray(f.a);v.paste(im.resize((240*z,427*z),0),(i*(240*z+6),0))
v.save(sys.argv[3])
