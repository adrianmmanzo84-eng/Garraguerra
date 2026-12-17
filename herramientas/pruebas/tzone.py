from playwright.sync_api import sync_playwright
import sys
M='/home/claude/garra/node_modules/matter-js/build/matter.min.js'
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    pg=br.new_page(viewport={'width':1280,'height':720});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.on('response',lambda r:r.status>=400 and errs.append('HTTP %s %s'%(r.status,r.url)))
    pg.goto('http://localhost:8130/asalto/index.html?embed=1');pg.wait_for_timeout(1500)
    sq=[{'ty':'recluta','r':2},{'ty':'granadero','r':1},{'ty':'ametrallador','r':1},{'ty':'medico','r':1},{'ty':'franco','r':1}]
    for z in ['snow','jungle','moon','city']:
        pg.evaluate("(m)=>postMessage(m,'*')",{'type':'asalto','zone':z,'fort':0,'squad':sq,'buff':1,'emul':1,'wmul':1,'imul':1,'garr':3})
        pg.wait_for_timeout(2500);pg.evaluate("window.__a.setSpeed(1)");pg.wait_for_timeout(1500)
        pg.screenshot(path=f'/tmp/z_asalto_{z}.png')
    pg2=br.new_page(viewport={'width':720,'height':1280});pg2.on('pageerror',lambda e:errs.append(str(e)))
    pg2.route('**/matter.min.js',lambda r:r.fulfill(path=M,content_type='text/javascript'))
    pg2.goto('http://localhost:8130/index.html');pg2.wait_for_timeout(2500)
    for z in ['snow','jungle','moon','city']:
        pg2.evaluate("(z)=>{window.__t.begin('dinamita');window.__t.S().zone=z}",z) if False else None
    pg2.evaluate("window.__t.begin('dinamita')");pg2.wait_for_timeout(800)
    for z in ['snow','jungle','moon','city']:
        pg2.evaluate("(z)=>{window.__t.S.zone=z}",z);pg2.wait_for_timeout(1500);pg2.screenshot(path=f'/tmp/z_board_{z}.png')
    print(errs)
