from playwright.sync_api import sync_playwright
sq=[{'ty':'recluta','r':2},{'ty':'granadero','r':2},{'ty':'medico','r':1},{'ty':'ametrallador','r':2},{'ty':'franco','r':2},{'ty':'bazuca','r':2},{'ty':'recluta','r':1},{'ty':'granadero','r':1}]
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    pg=br.new_page(viewport={'width':1280,'height':720});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto('http://localhost:8130/asalto/index.html?embed=1');pg.wait_for_timeout(1500)
    pg.evaluate("(m)=>postMessage(m,'*')",{'type':'asalto','zone':'desert','fort':2,'squad':sq,'vehs':['tanque'],'airs':['bomb','carpet','missile'],'buff':1.2,'emul':1.2,'wmul':1,'imul':1,'garr':3,'bossm':1})
    pg.wait_for_timeout(1000);pg.evaluate("window.__a.setSpeed(3)")
    seen=set()
    for i in range(60):
        pg.wait_for_timeout(1500)
        k=pg.evaluate("window.__a.B?window.__a.B.e.filter(e=>e.hp>0).map(e=>e.kind).join(','):''");seen|=set(k.split(','))
        if i in (8,16):pg.screenshot(path=f'/tmp/mc{i}.png')
        if pg.evaluate("window.__a.ovon()"):break
    print('kinds',seen,'t',i*1.5,pg.evaluate("window.__a.ovon()"),errs)
    pg.screenshot(path='/tmp/mc_end.png')
