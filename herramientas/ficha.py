from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
F='/home/claude/op/fonts/';R='/tmp/ficha/raw/';O='/tmp/ficha/Ficha Play - Claws of War/';A='/home/claude/op/assets/'
t=TTFont(F+'black-ops-one-latin-400-normal.woff2');t.flavor=None;t.save('/tmp/ficha/bo.ttf')
def font(s):return ImageFont.truetype('/tmp/ficha/bo.ttf',s)
sand=Image.open(A+'sc_sand.png').convert('RGB')
def base():
    im=Image.new('RGB',(1080,1920),'#26301a');d=ImageDraw.Draw(im)
    for y in range(1920):
        k=y/1920;d.line([(0,y),(1080,y)],fill=(int(74-46*k),int(92-54*k),int(46-26*k)))
    for x in range(-60,1140,80):d.polygon([(x,0),(x+40,0),(x+16,24),(x-24,24)],fill='#ffc531')
    return im
def cap(im,l,y=52):
    d=ImageDraw.Draw(im);s=84
    while max(d.textlength(q,font=font(s)) for q in l)>1000:s-=2
    for i,q in enumerate(l):d.text((540,y+i*(s+14)+s/2),q,font=font(s),fill='#ffc531' if i==0 else '#fff',anchor='mm',stroke_width=7,stroke_fill='#1b1a12')
def put(im,src,x,y,w,h,r=26):
    src=src.resize((w,h),Image.LANCZOS);m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255);m=m.resize((w,h),Image.LANCZOS)
    b=Image.new('L',im.size,0);ImageDraw.Draw(b).rounded_rectangle((x-8,y-8,x+w+7,y+h+7),r+8,fill=255);im.paste('#1b1a12',(0,0),b);im.paste(src,(x,y),m)
def phone(n,src,l):
    im=base();cap(im,l);s=Image.open(R+src).convert('RGB');w=960;h=1600;s=s.crop((0,0,1080,1730)) if n[0]=='3' else s;w=int(h*s.width/s.height);put(im,s,(1080-w)//2,290,w,h);im.save(O+n)
def boss():
    im=base();cap(im,['Vencé al jefe','Aplanadora']);y=290
    for f in('jefe1','fuerte1'):
        s=Image.open(R+f+'.png').convert('RGB').crop((560,108,1912,925));put(im,s,40,y,1000,604);y+=640
    lg=Image.open(A+'ui_logo.png').convert('RGBA');lg=lg.resize((470,298),Image.LANCZOS);im.paste(lg,(305,1590),lg);im.save(O+'1 Jefe.png')
def zonas():
    im=base();cap(im,['5 zonas','de combate']);y=290
    for f in('snow0','jungle0','moon0','city0'):
        s=Image.open(R+f+'.png').convert('RGB').crop((0,110,1920,800));put(im,s,40,y,1000,359);y+=395
    im.save(O+'5 Zonas.png')
boss();phone('2 Garra.png','garra0.png',['Reclutá soldados','con la garra']);phone('3 Tablero.png','tablero.png',['Tirá los dados','y elegí tu camino']);phone('4 Formacion.png','formacion.png',['Armá tu','formación']);zonas();phone('6 Armeria.png','armeria.png',['Mejorá cada unidad','en la Armería']);phone('7 Generales.png','menu.png',['Elegí','tu general'])
# gráfico de funciones
src=Image.open('/mnt/user-data/uploads/Garra/Claws.png').convert('RGBA')
bn=src.crop((63+14,800+14,63+1293-14,800+649-14)).convert('RGB');w,h=bn.size;nh=int(w*500/1024);bn=bn.crop((0,(h-nh)//2,w,(h-nh)//2+nh)).resize((1024,500),Image.LANCZOS)
lg=src.crop((155,58,155+1108,58+697));lw=400;lg=lg.resize((lw,int(697*lw/1108)),Image.LANCZOS);x,y=385,6
sh=Image.new('RGBA',(1024,500),(0,0,0,0));sh.paste((0,0,0,150),(x+4,y+8),lg.split()[3]);bn=bn.convert('RGBA');bn.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)));bn.alpha_composite(lg,(x,y));bn.convert('RGB').save(O+'Grafico de funciones 1024x500.png')
# ícono: fondo lleno para que Play lo recorte
ic=Image.open(A+'icon_512.png').convert('RGBA');bg=Image.new('RGBA',(512,512),(82,86,58,255));bg.alpha_composite(ic);bg.save(O+'Icono 512x512.png')
import os
for f in sorted(os.listdir(O)):
    i=Image.open(O+f);print(f,i.size,i.mode,os.path.getsize(O+f)//1024,'KB')
L=[Image.open(O+f).convert('RGB').resize((270,480)) for f in sorted(os.listdir(O)) if f[0].isdigit()];s=Image.new('RGB',(7*276,480+400),'#888')
for i,q in enumerate(L):s.paste(q,(i*276,0))
s.paste(Image.open(O+'Grafico de funciones 1024x500.png').resize((800,390)),(0,486));s.paste(Image.open(O+'Icono 512x512.png').convert('RGB').resize((380,380)),(820,490));s.save('/tmp/ficha/todo.png')
