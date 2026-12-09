import sys, numpy as np
from PIL import Image, ImageFilter
def grade(src,dst,seed=1):
    im=Image.open(src).convert('RGB'); a=np.array(im).astype(float)/255
    Lm=a.mean(2); mm=(Lm>50/255)&(Lm<200/255); RB=(a[...,0][mm].mean()-a[...,2][mm].mean())*255
    k=float(np.clip((36-RB)/14,0,1)); sat=1.06 if RB<45 else 0.96
    med=np.median(a.mean(2)); g=np.clip(np.log(0.47)/np.log(max(med,0.05)),0.72,1.08)
    a=np.clip(a,0,1)**g
    def curve(x):
        s=x+0.18*np.sin(np.pi*(x-0.5))*(x*(1-x))*2.2
        return 0.03+s*(0.95-0.03)
    a=curve(a)
    L=a.mean(2,keepdims=True)
    mid=np.clip(4*L*(1-L),0,1)
    hi=np.clip((L-0.72)/0.2,0,1)
    blue=np.clip((a[...,2:3]-a[...,0:1])/0.12,0,1)      # protect blue sky
    warm=np.array([1.06,1.025,0.90])
    a=a*(1+(warm-1)*k*mid*(1-hi)*(1-blue))
    neu=a.mean(2,keepdims=True)*np.array([1.01,1.0,0.975])
    a=a*(1-hi*(1-blue))+neu*hi*(1-blue)
    gm=a.mean(2,keepdims=True); a=gm+(a-gm)*sat
    rng=np.random.default_rng(seed); n=rng.normal(0,0.018,a.shape[:2])
    n=np.array(Image.fromarray(((n+0.5)*255).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.5))).astype(float)[...,None]/255-0.5
    a=a+n*0.9
    Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(dst,quality=86,optimize=True,progressive=True)
    return round(RB,1),k,round(g,2)
if __name__=="__main__": print(grade(sys.argv[1],sys.argv[2]))
