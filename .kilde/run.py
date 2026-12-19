import json,base64,io,sys,glob
sys.path.insert(0,'/tmp/k'); from fx import fx2
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def do(path):
    d=json.load(open(path)); n=0
    def proc(v):
        im=Image.open(io.BytesIO(base64.b64decode(v.split(',',1)[1])))
        o,k=fx2(im); b=io.BytesIO(); o.save(b,'JPEG',quality=88,optimize=True,progressive=False)
        return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    def walk(x):
        nonlocal n
        if isinstance(x,dict): return {k:walk(v) for k,v in x.items()}
        if isinstance(x,list): return [walk(v) for v in x]
        if isinstance(x,str) and x.startswith('data:image'): n+=1; return proc(x)
        return x
    d=walk(d); json.dump(d,open(path,'w'),separators=(',',':')); return path,n
fs=sorted(glob.glob('l/*.json')+glob.glob('t/*.json'))+['covers.json']
with ProcessPoolExecutor() as ex:
    tot=sum(n for _,n in ex.map(do,fs))
print('bilder',tot)
