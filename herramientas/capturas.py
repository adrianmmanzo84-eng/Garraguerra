from playwright.sync_api import sync_playwright
import random
O='/tmp/ficha/raw/'
ALL=['recluta','granadero','medico','ametrallador','franco','zapador','bazuca','comando','sargento','desertor'];V=['jeep','tanque','heli','jeepb','pesado','arti','cohetes']
def arm(l): return {k:{'a':l,'w':l,'s':l} for k in ALL+V}
with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':540,'height':960},device_scale_factor=2);cx.add_init_script("localStorage.setItem('gg.tut','true');localStorage.setItem('gg.ops','4');localStorage.setItem('gg.med','145');localStorage.setItem('gg.hq',JSON.stringify({res:1,bot:2,ent:1}));localStorage.setItem('gg.arm',JSON.stringify({recluta:{a:2,w:2,s:1},medico:{a:1,w:0,s:2},bazuca:{a:3,w:3,s:2},franco:{a:1,w:3,s:1},tanque:{a:2,w:2,s:1},jeep:{a:1,w:1,s:0}}))")
    pg=cx.new_page();pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(3500)
    pg.evaluate("document.querySelector('.card').scrollTop=0;document.activeElement.blur()");pg.screenshot(path=O+'menu.png')
    pg.evaluate("__t.begin('dinamita');const S=__t.S;S.zone='desert';for(const t of ['bazuca','franco','medico','comando','ametrallador'])S.squad.push({ty:t,r:2});S.lap=2;S.pos=1;S.coins=85;S.vehs=['tanque'];S.patrol.pos=9;S.patrol.up={a:2,b:1,g:1};S.dice=[1,4];S.rollT=2;S.st='pick'");pg.wait_for_timeout(4500);pg.screenshot(path=O+'tablero.png')
    pg.evaluate("__t.S.st='roll';for(const t of ['sargento','desertor','granadero','recluta'])__t.S.squad.push({ty:t,r:1});__t.S.vehs=['tanque','heli'];__t.openForm(null);document.activeElement.blur()");pg.wait_for_timeout(700);pg.evaluate("document.activeElement.blur()");pg.screenshot(path=O+'formacion.png')
    pg.evaluate("__t.showHQ(()=>{});[...document.querySelectorAll('#ov button')].find(b=>/^Armer/.test(b.innerText.trim())).click()");pg.wait_for_timeout(500);pg.evaluate("document.activeElement.blur()");pg.screenshot(path=O+'armeria.png')
    pg.close()
    g=cx.new_page();g.goto('http://localhost:8130/garra/index.html?embed=1');g.wait_for_timeout(1500);g.evaluate("m=>postMessage(m,'*')",dict(type='garra',tries=3,visit=4,unl=ALL[:9]));g.wait_for_timeout(1500);n=0
    for k in range(4):
        g.evaluate("x=>__g.drop(x)",330+k*70)
        for i in range(120):
            g.wait_for_timeout(60);s=g.evaluate("()=>{const c=__g.claw;if(c.st==='drop'&&c.halt)__g.stop();return [c.st,c.held.length,c.y]}")
            if s[0]=='lift' and s[1]>=2 and s[2]<470: g.screenshot(path=O+f'garra{n}.png');n+=1;break
            if s[0] in('aim','results'): break
        for i in range(150):
            g.wait_for_timeout(60)
            if g.evaluate("__g.claw.st") in('aim','results'): break
        if g.evaluate("__g.claw.st")=='results': break
    print('garra',n);g.close()
    cx2=b.new_context(viewport={'width':960,'height':540},device_scale_factor=2);a=cx2.new_page();a.goto('http://localhost:8130/asalto/index.html?embed=1');a.wait_for_timeout(2500)
    def fight(nm,zone,ts,sq,vehs,lv=1,**k):
        m=dict(type='asalto',arm=arm(lv),zone=zone,vehs=vehs,airs=['bomb','carpet','missile','napalm'],squad=[{'ty':t,'r':r,'i':i} for i,(t,r) in enumerate(sq)],ord=False,lim=12,buff=1,emul=2.2,wmul=2,imul=.7,garr=5,bossm=3,hpm=3,canRevive=False);m.update(k);a.evaluate("m=>postMessage(m,'*')",m)
        for j,t in enumerate(ts):
            for i in range(400):
                if a.evaluate("t=>__a.B&&__a.B.t>=t",t): break
                a.wait_for_timeout(50)
            a.evaluate("k=>{if(__a.B){__a.B.air=k;__a.strike()}}",['bomb','carpet','napalm','missile'][j%4]);a.wait_for_timeout(1350);a.screenshot(path=O+f'{nm}{j}.png')
    sq=[(t,1+(i%3)) for i,t in enumerate(['recluta','ametrallador','sargento','comando','granadero','bazuca','zapador','medico','franco','desertor'])]
    fight('jefe','desert',[6,11,17],sq,['tanque','heli'],1,fort=2)
    fight('fuerte','desert',[3,6,10],sq,['jeep','cohetes'],1,fort=1)
    for z in('snow','jungle','moon','city'): fight(z,z,[4,8],sq,[V[len(z)%7]],1,fort=0)
