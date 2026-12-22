from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    pg=br.new_page(viewport={'width':540,'height':960});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.route('**/matter.min.js',lambda r:r.fulfill(path='/home/claude/garra/node_modules/matter-js/build/matter.min.js'))
    pg.add_init_script("window.__fast=1")
    pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("window.__t.begin('tuercas')");pg.wait_for_timeout(1500)
    pg.evaluate("""(()=>{const S=window.__t.S;S.squad=[];const ty=['recluta','granadero','medico','ametrallador','franco','zapador'];
      for(let i=0;i<8;i++)S.squad.push({ty:ty[i%6],r:1});S.vehs=['tanque','heli','arti','pesado'];S.veh='jeep';S.lap=3})()""")
    st=lambda:pg.evaluate("(()=>{const F=window.__t.fieldSel();return {n:F.items.length,v:F.items.filter(i=>i.k==='v').length,rest:F.rest.length,man:F.manual,fg:F.fg.map(k=>k||'.').join(',')}})()")
    print('auto',st())
    pg.mouse.click(500*.75,1038*.75);pg.wait_for_timeout(500);pg.screenshot(path='/tmp/g1.png')
    def drag(sel_from,sel_to):
        a=pg.locator(sel_from).first.bounding_box();b=pg.locator(sel_to).first.bounding_box()
        pg.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);pg.mouse.down();pg.mouse.move(a['x']+a['width']/2+20,a['y']+a['height']/2+20,steps=4)
        pg.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2,steps=8);pg.mouse.up();pg.wait_for_timeout(300)
    # mover unidad de la casilla (col2,fila2)=g12 a casilla vacía g7 (col1 fila2)? usar una vacía cualquiera
    first=pg.evaluate("window.__t.fieldSel().fg.findIndex(k=>k)")
    empty=pg.evaluate("window.__t.fieldSel().fg.findIndex(k=>!k)")
    drag(f'.fc[data-g="{first}"] .ft',f'.fc[data-g="{empty}"]');print('mover',first,'->',empty,st())
    # quitar a reserva
    g2=pg.evaluate("window.__t.fieldSel().fg.findIndex(k=>k)");pg.locator('.fres').scroll_into_view_if_needed();pg.evaluate("document.querySelector('.fwrap').scrollTop=0");a=pg.locator(f'.fc[data-g="{g2}"] .ft').first.bounding_box();pg.mouse.move(a['x']+20,a['y']+20);pg.mouse.down();pg.mouse.move(a['x']+40,a['y']+40,steps=3)
    w=pg.locator('.fwrap').bounding_box();pg.mouse.move(w['x']+w['width']/2,w['y']+w['height']-10,steps=5)
    for _ in range(30):
        pg.mouse.move(w['x']+w['width']/2,w['y']+w['height']-8);pg.wait_for_timeout(30)
    b=pg.locator('.fres').first.bounding_box();pg.mouse.move(b['x']+b['width']/2,min(b['y']+b['height']/2,w['y']+w['height']-6),steps=3);pg.mouse.up();pg.wait_for_timeout(300);print('quitar',st())
    # añadir vehículos de reserva a plazas
    for z in range(3):
        drag('.fres .ft[data-k^="v"]',f'.fc[data-v="{z}"]')
    print('veh',st())
    # cuarto vehículo: no hay plaza; intentar soltar sobre cualquier slot ocupado = intercambio
    # tap-mode: tocar reserva y tocar casilla vacía
    pg.locator('.fres .ft[data-k^="s"]').first.click();pg.wait_for_timeout(200)
    e2=pg.evaluate("window.__t.fieldSel().fg.findIndex(k=>!k)");pg.locator(f'.fc[data-g="{e2}"]').click();pg.wait_for_timeout(300);print('tap',st())
    pg.screenshot(path='/tmp/g2.png')
    # llenar hasta 15 plazas: 8 soldados + 3 veh = 11; agregar más soldados y comprobar tope
    pg.evaluate("(()=>{const S=window.__t.S;for(let i=0;i<10;i++)S.squad.push({ty:'recluta',r:1})})()")
    print('auto-agregados',st())
    print(errs)
