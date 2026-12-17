from playwright.sync_api import sync_playwright
M='/home/claude/garra/node_modules/matter-js/build/matter.min.js'
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    pg=br.new_page(viewport={'width':720,'height':1280});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/matter.min.js',lambda r:r.fulfill(path=M,content_type='text/javascript'))
    pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(2000)
    pg.evaluate("window.__t.begin('suerte')");pg.wait_for_timeout(2500)
    print('card?',pg.evaluate("document.querySelector('.card h1')?.textContent"))
    for i in range(5):
        pg.screenshot(path=f'/tmp/tut{i}.png')
        pg.evaluate("document.querySelector('.card button').click()");pg.wait_for_timeout(300)
    print('después',pg.evaluate("document.querySelector('.card h1')?.textContent"),pg.evaluate("localStorage.getItem('gg.tut')"))
    # no vuelve a aparecer
    pg.evaluate("window.__t.begin('dinamita')");pg.wait_for_timeout(2500)
    print('2da vez',pg.evaluate("document.querySelector('.card h1')?.textContent"))
    print(errs)
