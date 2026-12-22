from playwright.sync_api import sync_playwright
NAT="""window.__shown=0;const L={};window.Capacitor={isNativePlatform:()=>true,Plugins:{AdMob:{addListener:(n,f)=>{L[n]=f;return Promise.resolve({})},requestConsentInfo:async()=>({status:'NOT_REQUIRED',canRequestAds:true}),initialize:async()=>{},prepareRewardVideoAd:async()=>{},showRewardVideoAd:async()=>{window.__shown++;setTimeout(()=>{L.onRewardedVideoAdReward({});L.onRewardedVideoAdDismissed({})},30)},showPrivacyOptionsForm:async()=>{}}}};"""
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((320,568),(360,800),(412,915),(768,1024),(915,412)):
        cx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<500 else 1,has_touch=True);cx.add_init_script("if(window===top)"+"{"+NAT+"}");pg=cx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        pg.goto('http://localhost:8130/index.html');pg.wait_for_timeout(3200)
        S=[]
        def chk(n):
            pg.wait_for_timeout(250)
            r=pg.evaluate("()=>{const c=document.querySelector('#ov .card');if(!c)return null;const r=c.getBoundingClientRect();return {corteX:c.scrollWidth>c.clientWidth+2,fuera:r.left<-1||r.right>innerWidth+1||r.top<-1||r.bottom>innerHeight+1,scroll:c.scrollHeight>c.clientHeight+2,min:Math.min(...[...c.querySelectorAll('button')].map(b=>b.getBoundingClientRect().height)).toFixed(0)}}")
            S.append((n,r));pg.screenshot(path=f'/tmp/qa/{w}_{n}.png')
        chk('menu');pg.evaluate("__t.showHQ(()=>{})");chk('hq')
        pg.evaluate("[...document.querySelectorAll('#ov button')].find(b=>/^Armer/.test(b.innerText.trim())).click()");chk('armeria');pg.evaluate("document.querySelector('.armg button').click()");chk('unidad')
        pg.evaluate("localStorage.setItem('gg.tut','true');__t.begin('tuercas');for(const t of ['franco','bazuca','sargento','medico','comando'])__t.S.squad.push({ty:t,r:2});__t.S.lap=3;__t.S.coins=300");pg.wait_for_timeout(3500);chk('tablero')
        pg.evaluate("__t.openForm(null)");chk('formacion');pg.evaluate("[...document.querySelectorAll('#ov button')].find(b=>b.innerText=='Listo').click()")
        r=pg.evaluate("()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width,r.height]}")
        pg.mouse.click(r[0]+187/720*r[2],r[1]+1038/1280*r[3]);chk('tienda');pg.evaluate("[...document.querySelectorAll('#ov button')].find(b=>b.innerText=='Cerrar').click()")
        pg.mouse.click(r[0]+360/720*r[2],r[1]+1205/1280*r[3]);pg.wait_for_timeout(1500);chk('dados')
        # volver a tirar con anuncio nativo
        a=pg.evaluate("__t.S.dice.join()");pg.mouse.click(r[0]+530/720*r[2],r[1]+1212/1280*r[3]);pg.wait_for_timeout(1600);S.append(('reroll anuncio',pg.evaluate("[__shown,__t.S.adReroll,__t.S.st]")))
        pg.evaluate("__t.S.st='tile';__t.assault(()=>{})");chk('previa');pg.evaluate("[...document.querySelectorAll('#ov button')].find(b=>/asalto/i.test(b.innerText)).click()");pg.wait_for_timeout(5500);pg.screenshot(path=f'/tmp/qa/{w}_asalto.png')
        fa=[f for f in pg.frames if 'asalto' in f.url][0]
        # toque real en el campo: ataque aéreo en el lugar tocado (con el campo girado)
        pg.mouse.click(w/2,h/2);pg.wait_for_timeout(80);S.append(('toque aéreo',fa.evaluate("__a.B.strikes.map(s=>[Math.round((s.x-__a.B.cam)*1.1),Math.round(s.y)])")))
        # matar pelotón y revivir con anuncio nativo
        fa.evaluate("__a.B.u.forEach(u=>{u.hp=0;u.down=true})");pg.wait_for_timeout(2000);fa.evaluate("document.querySelector('[data-act=revive]').click()");pg.wait_for_timeout(400);S.append(('revivir anuncio real',pg.evaluate("__shown"),fa.evaluate("[__a.B.u.filter(u=>!u.down).length,__a.state]")))
        print(w,h);[print('   ',x) for x in S];cx.close()
    print('ERRORES',errs)
