from PIL import Image
import numpy as np, json
from scipy import ndimage as ndi
from cut import comps
OUT='/home/claude/arte/metalos/out';import os;os.makedirs(OUT,exist_ok=True)
def sheet(f,dil):
    im,a,lab,out=comps('/mnt/user-data/uploads/Garra/%s.png'%f,dil)
    return Image.fromarray(a),lab,out
def crop_region(img,lab,out,box):
    x0,y0,x1,y1=box;ids=[o[5] for o in out if x0<=(o[0]+o[2])/2<=x1 and y0<=(o[1]+o[3])/2<=y1]
    m=np.isin(lab,ids);arr=np.array(img);arr[:,:,3]=np.where(m,arr[:,:,3],0)
    al=arr[:,:,3]>8;ys,xs=np.where(al);return Image.fromarray(arr).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def cx(im):
    a=np.array(im)[:,:,3].astype(float);xs=np.arange(a.shape[1]);return (a.sum(0)*xs).sum()/a.sum()
def common(frames,H,align='cx'):
    anchors=[cx(f) if align=='cx' else 0 for f in frames]
    L=max(anchors);R=max(f.width-an for f,an in zip(frames,anchors));Wc=int(L+R);Hc=max(f.height for f in frames)
    outs=[]
    for f,an in zip(frames,anchors):
        c=Image.new('RGBA',(Wc,Hc),(0,0,0,0));c.alpha_composite(f,(int(round(L-an)),Hc-f.height));outs.append(c)
    s=H/Hc;outs=[o.resize((max(1,round(Wc*s)),H),Image.LANCZOS) for o in outs];return outs,L/Wc
def save(im,name):
    im.save(f'{OUT}/{name}.png');return im
meta={}
# --- soldado (A.png + B.png dead)
A,labA,oA=sheet('A',14);ordA=sorted(oA,key=lambda o:o[0])
fa=[crop_region(A,labA,oA,(o[0],o[1],o[2],o[3])) for o in ordA]
fr,anc=common(fa,330);save(fr[0],'rsoldier_a');save(fr[1],'rsoldier_b');meta['rsoldier_a']=meta['rsoldier_b']=anc
B,labB,oB=sheet('B',14);ordB=sorted(oB,key=lambda o:(o[1]//300,o[0]))
rect=lambda o:(o[0],o[1],o[2],o[3])
dead_s=crop_region(B,labB,oB,rect(ordB[0]));
hv=[crop_region(B,labB,oB,rect(o)) for o in ordB[1:4]];dead_h=crop_region(B,labB,oB,rect(ordB[4]))
fr,anc=common(hv,330);save(fr[0],'rheavy_a');save(fr[1],'rheavy_w');save(fr[2],'rheavy_b');meta.update(rheavy_a=anc,rheavy_w=anc,rheavy_b=anc)
def fit(im,w,name):
    s=w/im.width;save(im.resize((w,max(1,round(im.height*s))),Image.LANCZOS),name)
fit(dead_s,360,'rsoldier_dead');fit(dead_h,480,'rheavy_dead')
# --- C
C,labC,oC=sheet('C',14)
reg={'art_a':(200,20,650,560),'art_b':(1060,20,1520,560),'art_d':(1900,250,2600,515),'boss1':(30,560,850,1100),'boss2':(914,487,1786,1166),'boss3':(1790,515,2690,1170),'bossd':(100,1115,1010,1470),'launch':(1318,1169,1659,1463),'skull':(2100,1215,2292,1453)}
P={k:crop_region(C,labC,oC,b) for k,b in reg.items()}
fr,anc=common([P['art_a'],P['art_b']],330);save(fr[0],'rarty_a');save(fr[1],'rarty_b');meta['rarty_a']=meta['rarty_b']=anc
fit(P['art_d'],400,'rarty_dead')
# jefe: alinear por borde izquierdo (taladro) y base
bs=[P['boss1'],P['boss2'],P['boss3']];Wc=max(b.width for b in bs);Hc=max(b.height for b in bs);outs=[]
for b in bs:
    c=Image.new('RGBA',(Wc,Hc),(0,0,0,0));c.alpha_composite(b,(0,Hc-b.height));outs.append(c)
s=900/Wc
for n,o in zip(['boss2_a','boss2_b','boss2_c'],outs):save(o.resize((900,round(Hc*s)),Image.LANCZOS),n)
fit(P['bossd'],800,'boss2_dead');fit(P['launch'],200,'boss2_launch');fit(P['skull'],96,'boss2_skull')
# --- D
D,labD,oD=sheet('D',14)
dreg={'emblem':(73,171,506,605),'emblem_flat':(527,210,885,566),'beam':(947,254,1534,529),'part_gear':(1575,202,1730,358),'part_screw':(1733,201,1854,349),'part_spring':(1850,198,1981,354),'part_plate':(1978,205,2108,378),'part_plate2':(1572,387,1779,572),'part_piston':(1750,335,1984,592),'part_spark':(1918,373,2136,582),'head':(2202,147,2602,608),
 'dron_a':(64,886,472,1149),'dron_b':(474,917,856,1198),'dron_dead':(234,1129,643,1385),'elite_a':(880,843,1326,1382),'elite_b':(1340,875,1675,1378),'elite_dead':(1623,1132,2124,1388),'general':(2212,837,2588,1359)}
Q={k:crop_region(D,labD,oD,b) for k,b in dreg.items()}
fit(Q['emblem'],256,'metalo_emblem');fit(Q['emblem_flat'],256,'metalo_emblem_flat');fit(Q['beam'],600,'robot_beam')
for k in ['part_gear','part_screw','part_spring','part_plate','part_plate2','part_piston','part_spark']:fit(Q[k],64,k)
fit(Q['head'],256,'metalo_head');fit(Q['general'],360,'metalo_general')
fr,anc=common([Q['elite_a'],Q['elite_b']],360);save(fr[0],'relite_a');save(fr[1],'relite_b');meta['relite_a']=meta['relite_b']=anc;fit(Q['elite_dead'],420,'relite_dead')
fr,anc=common([Q['dron_a'],Q['dron_b']],240);save(fr[0],'rdron_a');save(fr[1],'rdron_b');meta['rdron_a']=meta['rdron_b']=anc;fit(Q['dron_dead'],300,'rdron_dead')
json.dump(meta,open(OUT+'/meta.json','w'),indent=1);print(meta)
