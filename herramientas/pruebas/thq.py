from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':540,'height':960});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/matter.min.js',lambda r:r.fulfill(path='/home/claude/garra/node_modules/matter-js/build/matter.min.js',content_type='application/javascript'))
    pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(2500)
    pg.evaluate("window.__fast=true")
    pg.screenshot(path='prev2/hq0.png')
    pg.evaluate("document.querySelector('[data-i=\"4\"]').click()");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('[data-i=\"7\"]').click()");pg.wait_for_timeout(200)   # +200
    for i in (0,3,3,1,2,4):
        pg.evaluate(f"document.querySelector('[data-i=\"{i}\"]').click()");pg.wait_for_timeout(150)
    print('HQ',pg.evaluate("JSON.stringify(window.__t.HQ())"),'MED',pg.evaluate("window.__t.MED()"))
    pg.screenshot(path='prev2/hq1.png')
    pg.evaluate("document.querySelector('[data-i=\"5\"]').click()");pg.wait_for_timeout(500)  # anuncio
    print('tras anuncio',pg.evaluate("window.__t.MED()"))
    for i in range(3):
        pg.evaluate("document.querySelector('[data-i=\"5\"]')&&!document.querySelector('[data-i=\"5\"]').disabled&&document.querySelector('[data-i=\"5\"]').click()");pg.wait_for_timeout(400)
    print('tras 4 intentos de anuncio (tope 3)',pg.evaluate("window.__t.MED()"))
    pg.evaluate("document.querySelector('[data-i=\"6\"]').click()");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('[data-i=\"0\"]').click()");pg.wait_for_timeout(500)
    print('nuevo juego: monedas',pg.evaluate("window.__t.S.coins"),'soldados',pg.evaluate("window.__t.S.squad.length"))
    pg.evaluate("window.__t.S.lap=3;window.__t.finish(true)");pg.wait_for_timeout(300)
    m0=pg.evaluate("window.__t.MED()")
    pg.screenshot(path='prev2/hq2.png')
    pg.evaluate("document.querySelector('[data-i=\"0\"]').click()");pg.wait_for_timeout(500)
    print('medallas fin',m0,'-> duplicadas',pg.evaluate("window.__t.MED()"),'botón dup visible',pg.evaluate("!!document.querySelector('[data-i=\"0\"]')"))
    print(errs)
