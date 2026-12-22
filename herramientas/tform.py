from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    pg=br.new_page(viewport={'width':540,'height':960});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.route('**/matter.min.js',lambda r:r.fulfill(path='/home/claude/garra/node_modules/matter-js/build/matter.min.js'))
    pg.add_init_script("window.__fast=1")
    pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("window.__t.begin('tuercas')");pg.wait_for_timeout(1500)
    pg.evaluate("""(()=>{const S=window.__t.S;S.squad=[];const ty=['recluta','granadero','medico','ametrallador','franco','zapador'];
      for(let i=0;i<20;i++)S.squad.push({ty:ty[i%6],r:1+(i%3===0?1:0)});S.vehs=['tanque','heli','arti','pesado'];S.veh='jeep';S.lap=3})()""")
    print('auto',pg.evaluate("(()=>{const F=window.__t.fieldSel();return {n:F.items.length,v:F.items.filter(i=>i.k==='v').length,rest:F.rest.length,man:F.manual}})()"))
    pg.mouse.click(500*.75,1038*.75);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/f1.png')
    print('btns',pg.evaluate("[...document.querySelectorAll('#ov button')].map(b=>b.innerText.trim()).slice(0,8)"))
    # subir el 2º con ▲ (cambia a manual)
    pg.click('#ov button >> nth=3');pg.wait_for_timeout(300)
    print('manual',pg.evaluate("(()=>{const F=window.__t.fieldSel();return {n:F.items.length,v:F.items.filter(i=>i.k==='v').length,man:F.manual,first:F.items.slice(0,3).map(i=>i.k+(i.t||i.o.ty))}})()"))
    # quitar el primero, añadir un vehículo de reserva (debería estar bloqueado si hay 3)
    print('veh en reserva disabled',pg.evaluate("[...document.querySelectorAll('#ov div[style*=\"#0001\"] button')].slice(0,2).map(b=>b.disabled)"))
    pg.screenshot(path='/tmp/f2.png')
    # enviar al asalto: mensaje
    pg.evaluate("window.__t.S.lap=1")
    print('msg',pg.evaluate("(()=>{const m=window.__t.fieldSel();return m.items.length})()"))
    print(errs)
