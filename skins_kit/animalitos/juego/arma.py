"""junta medidas de cuadros y efectos y copia las laminas a a/"""
import json,glob,os,shutil,sys
AN,FX,R=sys.argv[1:4];M={};E={};AQ=os.path.dirname(os.path.abspath(__file__))+'/'
for f in glob.glob(AN+'/*_?.json'):i,k=os.path.basename(f)[:-5].split('_');M.setdefault(i,{})[k]=json.load(open(f))
for f in glob.glob(FX+'/px_*_animal_*.json'):_,i,_a,z=os.path.basename(f)[:-5].split('_');E.setdefault(i,{})[z]=json.load(open(f))
for i in M:E.setdefault(i,{})
json.dump(M,open(AQ+'medidas.json','w'),separators=(',',':'));json.dump(E,open(AQ+'efectos.json','w'),separators=(',',':'))
n=b=0
for f in glob.glob(AN+'/an_*.webp')+glob.glob(FX+'/px_*_animal*.webp'):shutil.copy(f,R+'a/');n+=1;b+=os.path.getsize(f)
print(n,'archivos',round(b/1e6,1),'MB')
