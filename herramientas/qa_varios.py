from playwright.sync_api import sync_playwright
import time
errs=[]
def watch(pg):
    pg.on('pageerror',lambda e:errs.append('JS '+str(e)[:250]));pg.on('response',lambda r:errs.append('404 '+r.url) if r.status>=400 else None);pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' else None)
with sync_playwright() as p:
    b=p.chromium.launch()
    # GARRA
    pg=b.new_page(viewport={'width':412,'height':732});watch(pg);pg.goto('http://localhost:8130/garra/index.html?embed=1');pg.wait_for_timeout(1500)
    pg.evaluate("window.__done=null;addEventListener('message',e=>{if(e.data&&e.data.type==='garraDone')window.__done=e.data})")
    for v,un in((1,['recluta','granadero','medico','ametrallador']),(4,['recluta','granadero','medico','ametrallador','franco','zapador','bazuca','comando','sargento'])):
        pg.evaluate("m=>postMessage(m,'*')",dict(type='garra',tries=4,visit=v,unl=un));t0=time.time();ad=0;out=0
        while time.time()-t0<130:
            pg.wait_for_timeout(100)
            s=pg.evaluate("""()=>{const g=__g,c=g.claw;if(g.ovon())return 'ov';if(c.st==='aim'){g.drop(g.AX[0]+Math.random()*(g.AX[1]-g.AX[0]))}if(c.st==='drop'&&c.halt)g.stop();
              const o=g.objs();window.__out=(window.__out||0)+o.filter(b=>!Number.isFinite(b.position.x)||b.position.x<0||b.position.x>720||b.position.y>960||b.position.y<120).length;return c.st}""")
            if s=='ov':
                if ad==0: ad=1;pg.evaluate("window.ClawsAds={showRewarded:(a,f)=>f()};document.querySelector('[data-act=ad]').click()");assert pg.evaluate("!!document.querySelector('.adfail')&&!!document.querySelector('[data-act=ad]')");pg.evaluate("window.ClawsAds={showRewarded:(a,f)=>a()};document.querySelector('[data-act=ad]').click()");continue
                assert not pg.evaluate("!!document.querySelector('[data-act=ad]')");pg.evaluate("document.querySelector('[data-act=embdone]').click()");pg.wait_for_timeout(80);break
        print('GARRA visita',v,pg.evaluate("window.__done"),'bolas fuera de la vitrina',pg.evaluate("__out"),'intentos',pg.evaluate("__g.game.v.tries"),round(time.time()-t0),'s')
    pg.close()
    # RENDIMIENTO emboscada 3 con CPU ×4 más lenta
    pg=b.new_page(viewport={'width':915,'height':412},device_scale_factor=2);watch(pg);pg.goto('http://localhost:8130/asalto/index.html?embed=1');pg.wait_for_timeout(2000)
    pg.evaluate("m=>postMessage(m,'*')",dict(type='asalto',arm={},zone='jungle',amb=3,vehs=['jeep'],airs=['bomb'],squad=[{'ty':t,'r':3,'i':i} for i,t in enumerate(['recluta','ametrallador','franco','medico','bazuca','sargento','granadero','comando']*2)][:14],lim=14,buff=1.2,emul=5.5,wmul=10,imul=.28,canRevive=False,hpm=3))
    for k in range(8):
        pg.wait_for_timeout(3500);r=pg.evaluate("""()=>new Promise(res=>{let n=0,t0=performance.now();const f=()=>{n++;performance.now()-t0<1500?requestAnimationFrame(f):res([Math.round(n/1.5),__a.B.e.length,+__a.B.t.toFixed(1),__a.B.over])};requestAnimationFrame(f)})""");print(' FPS,enemigos,t,fin',r)
    pg.screenshot(path='/tmp/qa/e3.png');pg.close()
    # SIN CONEXIÓN
    cx=b.new_context(viewport={'width':412,'height':915});pg=cx.new_page();pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(3500);pg.reload();pg.wait_for_timeout(4500)
    cx.set_offline(True);off=[];pg.on('requestfailed',lambda r:off.append(r.url));pg.on('pageerror',lambda e:off.append(str(e)));pg.reload();pg.wait_for_timeout(5000)
    print('SIN CONEXION menú',pg.evaluate("__t.overlay()"),'iframes',[f.url[-25:] for f in pg.frames],'garra',pg.frames[1].evaluate("!!window.__g"),'asalto',pg.frames[2].evaluate("!!window.__a"),'fuente',pg.evaluate("document.fonts.check('700 20px \"Baloo 2\"')"),'faltan',len(off),off[:4]);cx.close()
    print('ERRORES',list(dict.fromkeys(errs))[:10])
