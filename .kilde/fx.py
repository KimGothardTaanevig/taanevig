import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
def curve(a):
    x=a/255.0
    x=x**1.12                      # litt mørkere mellomtoner
    s=0.5-0.5*np.cos(np.pi*x)      # S-kurve
    x=0.55*x+0.45*s
    return np.clip(x*255,0,255)
def fx(im):
    rgb=im.mode!='L'
    im=im.convert('RGB') if rgb else im
    im=im.filter(ImageFilter.UnsharpMask(radius=40,percent=22,threshold=0))  # klarhet
    a=np.asarray(im,float)
    if rgb:
        L=a.mean(2,keepdims=True); nL=curve(L); a=np.clip(a*(nL/(L+1e-3)),0,255)
    else: a=curve(a)
    out=Image.fromarray(a.astype(np.uint8),'RGB' if rgb else 'L')
    if rgb: out=ImageEnhance.Color(out).enhance(1.12)
    return out.filter(ImageFilter.UnsharpMask(radius=1.2,percent=60,threshold=2))
def fx2(im):
    g=np.asarray(im.convert('L'),float); sd=g.std()
    k=float(np.clip((78-sd)/28,0.35,1.0))
    out=fx(im)
    base=im.convert(out.mode)
    return Image.blend(base,out,k),k
