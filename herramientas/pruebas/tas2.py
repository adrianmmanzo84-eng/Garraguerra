from playwright.sync_api import sync_playwright
import sys,json,time,re,os
def sq(d):
    out=[]
    for k,n in d.items():
        out+= [{'ty':k[:-1],'r':int(k[-1])}]*n
    return out
SQ={1:sq({"recluta2":1,"granadero1":1,"recluta1":1,"medico1":1}) if os.environ.get("S4") else sq({"recluta2":1,"granadero1":1,"ametrallador1":1,"medico1":1,"franco1":1}),
2:sq({"recluta2":1,"granadero2":1,"ametrallador1":2,"medico1":1,"franco1":1,"zapador1":1,"recluta1":1}),
3:sq({"recluta2":1,"granadero2":1,"ametrallador2":1,"medico1":2,"franco1":1,"zapador1":1,"bazuca1":1,"comando1":1})}
fort=int(sys.argv[1]);reps=int(sys.argv[2]);rival=[int(x) for x in sys.argv[3].split(',')];veh=sys.argv[4] if len(sys.argv)>4 and sys.argv[4]!='-' else None;buff=float(sys.argv[5]) if len(sys.argv)>5 else 1.1
import os
EM=[float(x) for x in os.environ.get('EM','1.5,2,2.6').split(',')];WM=[float(x) for x in os.environ.get('WM','1.3,1.6,1.9').split(',')];IM_=[float(x) for x in os.environ.get('IM','.85,.75,.65').split(',')];GR=[int(x) for x in os.environ.get('GR','3,6,8').split(',')]
a,b_,g=rival;e=1+.03*a;w=1+.04*b_
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':540,'height':960})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8130/asalto/index.html?embed=1');pg.wait_for_timeout(1500)
    f=fort;wins=0;ts=[];al=[]
    for r in range(reps):
        pg.evaluate("(m)=>postMessage(m,'*')",{'type':'asalto',**({'amb':f} if os.environ.get('AMB') else {'fort':f-1}),'squad':SQ[f],'veh':veh,'buff':buff,'emul':EM[f-1]*e,'wmul':WM[f-1]*w,'imul':IM_[f-1],'garr':GR[f-1]+g//2,'canRevive':False})
        pg.wait_for_timeout(300);t0=time.time();last=0
        while not pg.evaluate("window.__a.ovon()") and time.time()-t0<100:
            pg.evaluate("window.__a.setSpeed(3)")
            bt=pg.evaluate("window.__a.B&&window.__a.B.t||0")
            if bt-last>=9: pg.evaluate("window.__a.strike()");last=bt
            pg.wait_for_timeout(250)
        txt=pg.evaluate("window.__a.ovq('[data-act=embwin],[data-act=emblose]')") or ''
        if '¡Fuerte' in txt or 'rechazada' in txt:wins+=1
        m=re.search(r'Tiempo: (\d+) s · Soldados en pie: (\d+) de (\d+)',txt)
        if m:ts.append(int(m.group(1)));al.append(int(m.group(2)))
    print('fuerte',f,'rival',rival,'veh',veh,'gana',wins,'/',reps,'t',ts,'en pie',al,errs)
