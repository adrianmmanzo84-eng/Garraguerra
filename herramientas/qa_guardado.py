from playwright.sync_api import sync_playwright
errs=[]
SIG="(()=>{const S=__t.S;return JSON.stringify([S.gen,S.zone,S.lap,S.pos,S.coins,S.squad.map(s=>s.ty+s.r+'#'+s.id),S.tiles.map(t=>t.lv),S.up,S.veh,S.vehs,S.airs,S.perks,S.patrol.pos,S.patrol.up,S.fg,S.fv,S.st,S.dice,S.adReroll,S.adRevive,S.mines,S.hpm,S.freeFort,S.stats,__t.power(),__t.fieldSquadMsg?1:0])})()"
def btn(pg,t): return pg.evaluate("t=>{const b=[...document.querySelectorAll('#ov button')].find(b=>b.innerText.includes(t));if(!b)return false;b.click();return true}",t)
with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':412,'height':732});cx.add_init_script("window.__fast=true;localStorage.getItem('gg.tut')||localStorage.setItem('gg.tut','true')")
    def op():
        pg=cx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.goto('http://localhost:8130/index.html');pg.wait_for_function("window.__t&&__t.overlay()");return pg
    pg=op();print('sin partida: hay Continuar?',pg.evaluate("document.querySelector('#ov').innerText.includes('Continuar')"))
    btn(pg,'Tuercas');pg.evaluate("""()=>{const S=__t.S;S.lap=3;S.pos=6;S.coins=137;for(const t of ['franco','franco','bazuca','sargento','medico'])S.squad.push({ty:t,r:2});S.vehs=['arti'];S.airs=['napalm'];S.perks=['garra','recluta'];S.mandoDice=1;S.mines=[1,10];S.tiles[2].lv=3;S.patrol.up={a:3,b:1,g:2};S.adReroll=false;S.up.INF=.4;
      __t.openForm(null)}""");pg.evaluate("document.querySelector('.ft[data-from=g]').dispatchEvent(new PointerEvent('pointerdown',{clientX:5,clientY:5,bubbles:true}));dispatchEvent(new PointerEvent('pointerup',{clientX:5,clientY:5}))");pg.evaluate("document.querySelector('[data-res]').click()");btn(pg,'Listo')
    pg.wait_for_timeout(1200);a=pg.evaluate(SIG);pg.close()
    pg=op();pg.screenshot(path='/tmp/qa/cont.png');print('aparece:',pg.evaluate("[...document.querySelectorAll('#ov button')].map(b=>b.innerText.replace(/\\n/g,' | '))[0]"))
    btn(pg,'Suerte');print('aviso al empezar otra:',pg.evaluate("document.querySelector('#ov h1').innerText"));pg.screenshot(path='/tmp/qa/conf.png');btn(pg,'Continuar');c=pg.evaluate(SIG);print('TURNO igual:',a==c);
    if a!=c: print(a,'\n',c)
    # dados tirados: no se pueden cambiar cerrando
    pg.evaluate("__t.roll()");pg.wait_for_timeout(1200);a=pg.evaluate(SIG);pg.close();pg=op();btn(pg,'Continuar');print('DADOS iguales:',a==pg.evaluate(SIG))
    # cierre en medio de garra / combate / tarjeta
    pg.evaluate("()=>{const S=__t.S;S.st='pick';S.pos=1;S.dice=[1,1];S.rollT=2;__t.saveOp();__t.choose(0)}");pg.wait_for_timeout(900);btn(pg,'garra');pg.wait_for_timeout(1200);print('en garra',pg.evaluate("document.querySelector('#fg').classList.contains('on')"));pg.close();pg=op();btn(pg,'Continuar');print('cierre en garra → vuelve a',pg.evaluate("[__t.S.st,__t.S.pos,__t.S.dice]"));
    pg.evaluate("__t.choose(0)");pg.wait_for_timeout(900);print('sigue jugable, tarjeta:',pg.evaluate("document.querySelector('#ov').innerText.slice(0,40)"))
    pg.close();pg=op();btn(pg,'Continuar')
    # fin de operación borra la partida
    pg.evaluate("__t.finish(false)");pg.wait_for_timeout(1200);pg.close();pg=op();print('tras terminar hay Continuar?',pg.evaluate("document.querySelector('#ov').innerText.includes('Continuar')"))
    # datos dañados / de otra versión
    for bad in ('{"v":1,"S":{}}','{"v":1,"S":{"gen":"x"}}','{"v":9}','"hola"','{roto','[]','{"v":1,"S":{"gen":"suerte","zone":"desert","lap":1,"pos":0,"coins":5,"squad":[{"ty":"nadie","r":1}],"tiles":[]}}'):
        pg.evaluate("v=>localStorage.setItem('gg.op',v)",bad);pg.close();pg=op();assert not pg.evaluate("document.querySelector('#ov').innerText.includes('Continuar')"),bad
    print('datos dañados: ignorados')
    # empezar otra reemplaza
    btn(pg,'Dinamita');pg.wait_for_timeout(1000);pg.close();pg=op();btn(pg,'Suerte');btn(pg,'Empezar otra');pg.wait_for_timeout(1000);print('reemplaza:',pg.evaluate("__t.savedOp().gen"))
    print('ERRORES',errs)
