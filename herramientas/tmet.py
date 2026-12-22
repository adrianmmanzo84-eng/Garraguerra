from playwright.sync_api import sync_playwright
sq=[{'ty':'recluta','r':1},{'ty':'granadero','r':1},{'ty':'medico','r':1},{'ty':'ametrallador','r':1},{'ty':'franco','r':1}]
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    pg=br.new_page(viewport={'width':1280,'height':720});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto('http://localhost:8130/asalto/index.html?embed=1');pg.wait_for_timeout(1500)
    def start(fort,**kw):
        m={'type':'asalto','zone':'desert','fort':fort,'squad':sq,'vehs':[],'airs':['bomb'],'buff':1,'emul':1,'wmul':1,'imul':1,'garr':0};m.update(kw)
        pg.evaluate("(m)=>postMessage(m,'*')",m);pg.wait_for_timeout(1300)
    # 1) desfile de enemigos comunes
    start(0)
    pg.evaluate("""(()=>{const B=window.__a.B;B.e=[];B.cam=0;const xs=[480,600,720,840,960,1080];['robot','heavy','arty','elite'].forEach((k,i)=>{const e=window.__a.mk(k,xs[i]+60,0);e.y=700+(i%2)*60;e.em=0;e.spd=0;e.cool=99;B.e.push(e)});
       const h=window.__a.mk('heavy',1180,0);h.y=760;h.hp=h.max*.3;h.em=0;h.spd=0;h.cool=99;B.e.push(h);
       B.u.forEach((u,i)=>{u.x=150+i*70;u.y=720+(i%3)*40});B.flag.hp=1e9;B.walls.forEach(w=>w.hp=1e9)})()""")
    pg.wait_for_timeout(200);pg.screenshot(path='/tmp/m1.png')
    # 2) jefe 3 fases
    start(2,bossm=1)
    for ph in (1,2,3):
        pg.evaluate(f"(()=>{{const B=window.__a.B;B.e.forEach(e=>{{if(e.kind!=='boss')e.hp=0}});const b=B.boss||B.e.find(e=>e.kind==='boss');b.phase={ph};b.hp=b.max*{[1,.5,.2][ph-1]};b.wait=0;b.em=0;B.cam=0}})()")
        pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/m_boss{ph}.png')
    print(errs)
