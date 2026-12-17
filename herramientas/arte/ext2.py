import cv2,numpy as np,json,os,sys
from PIL import Image
U='/mnt/user-data/uploads/Garra/'
SRC={'snow':'Gemini_Generated_Image_76w60676w60676w6 (1).png','jungle':'Gemini_Generated_Image_76w60676w60676w6.png','moon':'Gemini_Generated_Image_7ml7tu7ml7tu7ml7 (1).png','city':'Gemini_Generated_Image_7ml7tu7ml7tu7ml7.png'}
# filas (y0,y1) en px completos; x 49..2671
R={'snow':{'sky':(45,300),'far':(345,590),'mid':(640,870),'ground':(915,1140),'deco':(1190,1520)},
   'jungle':{'sky':(55,700),'far':(330,860),'mid':None,'ground':(1005,1135),'deco':(1190,1520)},
   'moon':{'sky':(45,380),'far':(405,610),'mid':(650,880),'ground':(915,1140),'deco':(1190,1520)},
   'city':{'sky':(45,370),'far':(405,650),'mid':(690,1040),'ground':(1060,1215),'deco':(1220,1520)}}
def matte(a,tol=22):
    h,w=a.shape[:2]
    bgr=cv2.cvtColor(a,cv2.COLOR_RGB2BGR)
    mask=np.zeros((h+2,w+2),np.uint8)
    for x in range(0,w,6):
        for y in (0,h-1):
            if mask[y+1,x+1]==0:cv2.floodFill(bgr.copy(),mask,(x,y),0,(tol,)*3,(tol,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4)
    for y in range(0,h,6):
        for x in (0,w-1):
            if mask[y+1,x+1]==0:cv2.floodFill(bgr.copy(),mask,(x,y),0,(tol,)*3,(tol,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4)
    bg=mask[1:-1,1:-1]>0
    al=np.where(bg,0,255).astype(np.uint8)
    al=cv2.morphologyEx(al,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    al=cv2.erode(al,np.ones((2,2),np.uint8))
    al=cv2.GaussianBlur(al,(3,3),0)
    return np.dstack([a,al])
if __name__=='__main__':
    z=sys.argv[1];part=sys.argv[2]
    im=np.array(Image.open(U+SRC[z]).convert('RGB'))
    y0,y1=R[z][part];c=im[y0:y1,60:2660]
    out=matte(c) if part in('mid','deco') else np.dstack([c,np.full(c.shape[:2],255,np.uint8)])
    Image.fromarray(out).save(f'/tmp/t_{z}_{part}.png')
