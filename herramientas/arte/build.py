import numpy as np,cv2,os
from PIL import Image
from ext2 import *
O='/home/claude/op/asalto/assets/'
R['city']['mid']=(690,1015)
MAP={'snow':{'cactus':0,'rocks':1,'sandbags':2,'barrels':3,'tent':4,'wire':5,'hedgehog':6,'sign':7},
'jungle':{'cactus':2,'rocks':1,'barrels':3,'sandbags':4,'wire':5,'hedgehog':6,'tent':0,'sign':7},
'moon':{'cactus':1,'rocks':0,'barrels':2,'sandbags':4,'wire':7,'hedgehog':6,'tent':0,'sign':3},
'city':{'cactus':3,'rocks':0,'barrels':4,'sandbags':5,'wire':2,'hedgehog':6,'tent':1,'sign':7}}
def clean(rgba,minpx=120):
    al=rgba[...,3];n,lab,st,_=cv2.connectedComponentsWithStats((al>128).astype(np.uint8),8)
    keep=np.zeros_like(al,bool)
    for i in range(1,n):
        if st[i,4]>=minpx:keep|=lab==i
    rgba=rgba.copy();rgba[...,3]=np.where(keep,al,0);return rgba
def mirror_h(a):return np.concatenate([a,a[:,::-1]],1)
def crop(z,part,x0=60,x1=2660):
    im=np.array(Image.open(U+SRC[z]).convert('RGB'));y0,y1=R[z][part];return im[y0:y1,x0:x1]
def save(a,name,h=None,w=None):
    im=Image.fromarray(a)
    if h:im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
    if w:im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+name,optimize=False)
for z in SRC:
    p=lambda n:f'z_{z}_{n}.png'
    sky=crop(z,'sky')
    if z=='jungle':sky=crop(z,'sky')
    sx={'snow':800,'jungle':1300,'moon':1650,'city':1300}[z];hh=sky.shape[0];ww=int(hh*3.0);x0=int(min(max(sx-ww/2,0),sky.shape[1]-ww));sky=sky[:,x0:x0+ww]
    save(np.dstack([sky,np.full(sky.shape[:2],255,np.uint8)]),p('sky'),w=1000)
    far=crop(z,'far');far=np.dstack([far,np.full(far.shape[:2],255,np.uint8)])
    save(mirror_h(far),p('far'),h=200)
    if R[z]['mid']:
        mid=clean(matte(crop(z,'mid')),400);mid=mirror_h(mid);save(mid,p('dunes'),h=150)
    else:save(np.zeros((4,4,4),np.uint8),p('dunes'))
    G=crop(z,'ground');hh=G.shape[0];best=(0,0)
    for x0 in range(0,G.shape[1]-hh,40):
        v=G[:,x0:x0+hh].astype(float).std()
        if v>best[0]:best=(v,x0)
    g=G[:,best[1]:best[1]+hh]
    g=cv2.resize(g,(256,256),interpolation=cv2.INTER_AREA);t=np.concatenate([np.concatenate([g,g[:,::-1]],1),np.concatenate([g[::-1],g[::-1,::-1]],1)],0)
    save(np.dstack([t,np.full(t.shape[:2],255,np.uint8)]),p('sand'))
    d=clean(matte(crop(z,'deco')),300);al=(d[...,3]>128).astype(np.uint8)
    cw=al.shape[1]/8;proj=np.convolve(al.sum(0).astype(float),np.ones(15)/15,'same');bs=[0]
    for j in range(1,8):
        c0=int(j*cw);lo=max(c0-90,bs[-1]+60);hi=c0+90;bs.append(lo+int(np.argmin(proj[lo:hi])))
    bs.append(al.shape[1])
    for nm,i in MAP[z].items():
        c=d[:,bs[i]:bs[i+1]].copy()
        n_,lab,st,_=cv2.connectedComponentsWithStats((c[...,3]>128).astype(np.uint8),8)
        big=max(range(1,n_),key=lambda q:st[q,4]);keep=np.zeros(lab.shape,bool)
        x0,y0,w0,h0=st[big][:4]
        for q in range(1,n_):
            if st[q,4]>600 or q==big:keep|=lab==q
        c[...,3]=np.where(keep,c[...,3],0)
        ys,xs=np.where(c[...,3]>40);c=c[ys.min():ys.max()+1,xs.min():xs.max()+1];save(c,p(nm),h=min(150,c.shape[0]))
print(sorted(f for f in os.listdir(O) if f.startswith('z_')))
