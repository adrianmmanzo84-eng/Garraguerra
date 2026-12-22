from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    pg=br.new_page(viewport={'width':540,'height':960});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.route('**/matter.min.js',lambda r:r.fulfill(path='/home/claude/garra/node_modules/matter-js/build/matter.min.js'))
    pg.add_init_script("window.__fast=1")
    pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("window.__t.begin('dinamita')");pg.wait_for_timeout(1500)
    pg.evaluate("""(()=>{const S=window.__t.S;S.squad=[];const ty=['medico','medico','medico','medico','medico','recluta','recluta','granadero','granadero','franco','franco','recluta','recluta','recluta','recluta','ametrallador','ametrallador','bazuca'];
      ty.forEach(t=>S.squad.push({ty:t,r:1}));S.vehs=[];S.veh=null;S.lap=1})()""")
    # formación manual: orden por defecto de la lista, primeros 5 = médicos
    pg.evaluate("(()=>{const S=window.__t.S;window.__t.fieldSel();const fg=Array(15).fill(null);S.squad.slice(0,6).forEach((s,i)=>fg[10+i%5]=null);S.squad.slice(0,5).forEach((s,i)=>fg[10+i]='s'+s.id);S.squad.slice(5,8).forEach((s,i)=>fg[i]='s'+s.id);S.fg=fg;S.fv=[null,null,null];S.formKnown=S.squad.map(s=>'s'+s.id)})()")
    print('sel',pg.evaluate("window.__t.fieldSel().items.length"),pg.evaluate("window.__t.fieldSel().rest.length"))
    pg.evaluate("window.__t.assault(()=>{})");pg.wait_for_timeout(600)
    print(pg.evaluate("[...document.querySelectorAll('#ov button')].map(b=>b.innerText.trim())"))
    pg.screenshot(path='/tmp/f3.png')
    pg.click('#ov button >> text=Al asalto');pg.wait_for_timeout(3500)
    fr=[f for f in pg.frames if 'asalto' in f.url][0]
    print(fr.evaluate("(()=>{const B=window.__a.B;return B.u.map(u=>u.ty+'@'+Math.round(u.x)).join(' ')})()"))
    print(errs)
