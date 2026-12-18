from playwright.sync_api import sync_playwright
sq=[{'ty':'recluta','r':2},{'ty':'granadero','r':1},{'ty':'ametrallador','r':1},{'ty':'medico','r':1}]
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    pg=br.new_page(viewport={'width':1280,'height':720});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto('http://localhost:8130/asalto/index.html?embed=1');pg.wait_for_timeout(1500)
    for f in (0,1,2):
        pg.evaluate("(m)=>postMessage(m,'*')",{'type':'asalto','zone':'desert','fort':f,'squad':sq,'buff':1,'emul':1,'wmul':1,'imul':1,'garr':0})
        pg.wait_for_timeout(2500)
        pg.evaluate("window.__a.B.cam=Math.max(0,Math.min(window.__a.B.flag.x-780,736));window.__a.B.u.forEach(u=>u.x=Math.max(u.x,Math.min(window.__a.B.flag.x-780,736)+300))")
        for tag,fr in (('0',1),('1',.5),('2',.2)):
            pg.evaluate("(fr)=>{const B=window.__a.B;B.flag.hp=B.flag.max*fr;B.walls.forEach(w=>w.hp=w.max*fr);B.cam=Math.max(0,Math.min(B.flag.x-780,1900-1164))}",fr)
            pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/f{f}_{tag}.png')
        pg.evaluate("()=>{const B=window.__a.B;B.flag.hp=0;B.walls.forEach(w=>w.hp=0)}")
        for k,ms in (('x1',200),('x2',500),('x3',1200)):
            pg.wait_for_timeout(ms);pg.screenshot(path=f'/tmp/f{f}_{k}.png')
    print(errs)
