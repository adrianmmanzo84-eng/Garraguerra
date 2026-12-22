from PIL import Image
import numpy as np
from scipy import ndimage as ndi
import sys
def comps(path,dil,text_area=2500,text_dark=75,minarea=3000):
    im=Image.open(path).convert('RGBA');a=np.array(im);al=a[:,:,3]>20
    # quitar texto: componentes chicos y oscuros
    lab,n=ndi.label(ndi.binary_dilation(al,iterations=3))
    for i,sl in enumerate(ndi.find_objects(lab),1):
        m=(lab[sl]==i)&al[sl]
        if m.sum()<text_area:
            rgb=a[sl][:,:,:3][m].mean()
            if rgb<text_dark: al[sl][m]=False; a[sl][:,:,3][m]=0
    d=ndi.binary_dilation(al,iterations=dil);lab,n=ndi.label(d)
    out=[]
    for i,sl in enumerate(ndi.find_objects(lab),1):
        ar=(al[sl]&(lab[sl]==i)).sum()
        if ar<minarea:continue
        out.append((sl[1].start,sl[0].start,sl[1].stop,sl[0].stop,ar,i))
    return im,a,lab,out
if __name__=='__main__':
    f=sys.argv[1];dil=int(sys.argv[2])
    im,a,lab,out=comps('/mnt/user-data/uploads/Garra/%s.png'%f,dil)
    for k,o in enumerate(sorted(out,key=lambda o:(o[1]//300,o[0]))):print(k,o[:5])
