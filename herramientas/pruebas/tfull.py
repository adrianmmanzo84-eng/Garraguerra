from playwright.sync_api import sync_playwright
import sys,random,time
N=int(sys.argv[1]);tag=sys.argv[2] if len(sys.argv)>2 else 'f'
VAL={'cuartel':9,'paracaidistas':8,'arsenal':6,'mando':6,'suministros':5,'taller':5,'evento':3,'emboscada':2,'salida':4,'minas':-8}
def fr(pg,key):
    for f in pg.frames:
        if key in f.url: return f
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':540,'height':960})
    errs=[];pg.on('pageerror',lambda e:errs.append('MAIN '+str(e)));pg.on('response',lambda r:errs.append('404 '+r.url) if r.status>=400 else None)
    pg.route('**/matter.min.js',lambda r:r.fulfill(path='/home/claude/garra/node_modules/matter-js/build/matter.min.js',content_type='application/javascript'))
    pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(2500);pg.evaluate("window.__fast=true")
    for f in pg.frames:
        f.on('pageerror',lambda e:errs.append(str(e))) if hasattr(f,'on') else None
    pg.on('console',lambda m:errs.append('CONSOLE '+m.text) if m.type=='error' else None)
    res=[];shots=0;t0=time.time()
    for g in range(N):
        pg.evaluate("window.__t.clickFirst()")
        steps=0;lastsub=None
        while steps<20000 and time.time()-t0<float(sys.argv[3] if len(sys.argv)>3 else 900):
            steps+=1
            on=pg.evaluate("[...document.querySelectorAll('iframe.sub.on')].map(i=>i.id)")
            if on:
                key='garra/' if on[0]=='fg' else 'asalto/'
                if on[0]=='fa' and lastsub!='fa': print(' ASALTO squad',pg.evaluate("(()=>{const S=window.__t.S;const c={};S.squad.forEach(s=>c[s.ty+s.r]=(c[s.ty+s.r]||0)+1);return [S.lap,window.__t.power(S.lap==3),JSON.stringify(c),JSON.stringify(S.up),S.veh]})()"))
                lastsub=on[0]
                f=fr(pg,key)
                if on[0]=='fg':
                    r=f.evaluate("""()=>{const g=window.__g,c=g.claw;
                      if(g.ovon()){const t=g.ovq('[data-act=embdone]');return t?'done|'+t.replace(/\\n/g,' '):'ov'}
                      if(c.st==='aim'){g.drop(g.AX[0]+Math.random()*(g.AX[1]-g.AX[0]));return 'drop'}
                      return c.st}""")
                    if r.startswith('done'):print(' garra:',r[5:90])
                    if shots<3 and r=='back' and random.random()<.5: pg.screenshot(path=f'/home/claude/arte/prev2/{tag}_garra{shots}.png');shots+=1
                else:
                    r=f.evaluate("""()=>{const a=window.__a;if(a.state==='battle'&&a.B&&a.B.t<2)a.setSpeed(2);
                      if(a.ovon()){const t=a.ovq('[data-act=embwin],[data-act=emblose]');return t?'done|'+t.replace(/\\n/g,' '):'ov'}
                      return a.state}""")
                    if r.startswith('done'):print(' asalto:',r[5:110])
                pg.wait_for_timeout(120);continue
            if not on: lastsub=None
            if pg.evaluate("!!document.querySelector('#ov .ms')"):
                pg.evaluate("(()=>{const m=window.__mines;if(m.over){document.querySelector('#ov button.ok:not([data-mode])')&&document.querySelector('#ov button.ok:not([data-mode])').click();return}const c=m.cells();const i=c.findIndex(x=>!x.m&&!x.o);if(i>=0)m.dig(i)})()");pg.wait_for_timeout(20);continue
            if pg.evaluate("!!document.querySelector('#chc')"):
                pg.evaluate("(()=>{const c=window.__chute;const it=c&&c.items().filter(i=>!i.bomb).sort((a,b)=>b.y-a.y)[0];if(it)c.set(it.x+(it.dx||0))})()");pg.wait_for_timeout(40);continue
            if pg.evaluate("window.__t.overlay()"):
                txt=pg.evaluate("document.querySelector('#ov').innerText")
                if 'Nueva operación' in txt:
                    S=pg.evaluate("[window.__t.S.lap,window.__t.S.medals,window.__t.S.squad.length,window.__t.S.coins,window.__t.S.stats.turns]")
                    res.append(S+[('cumplida' in txt)]);print('FIN',S,'cumplida' in txt,round(time.time()-t0));break
                if 'Anuncio' in txt and 'Espacio' in txt: pg.wait_for_timeout(60);continue
                pg.evaluate("window.__t.clickFirst()");pg.wait_for_timeout(15);continue
            st=pg.evaluate("window.__t.S&&window.__t.S.st")
            if st=='roll': pg.evaluate("window.__t.roll()")
            elif st=='pick':
                pg.wait_for_timeout(20)
                d=pg.evaluate("window.__t.S.dice.map(v=>window.__t.destInfo(v))")
                sc=[VAL[x['t']]+(6 if 'Cuartel' in x['via'] else 0)+(6 if x['t']=='cuartel' else 0) for x in d];pg.evaluate(f"window.__t.choose({sc.index(max(sc))})")
            pg.wait_for_timeout(25)
    print('resultados',res,'errores',errs[:6]);b.close()
