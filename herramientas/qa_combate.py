from playwright.sync_api import sync_playwright
import sys
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':915,'height':515})
    pg.on('pageerror',lambda e:errs.append('JS '+str(e)[:250]));pg.on('response',lambda r:errs.append('404 '+r.url) if r.status>=400 else None);pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' else None)
    pg.goto('http://localhost:8130/asalto/index.html?embed=1');pg.wait_for_timeout(2500)
    pg.evaluate("window.__done=null;addEventListener('message',e=>{if(e.data&&e.data.type==='asaltoDone')window.__done=e.data})")
    U=['recluta','granadero','medico','ametrallador','franco','zapador','bazuca','comando','sargento','desertor'];V=['jeep','tanque','heli','jeepb','pesado','arti','cohetes'];Z=['desert','snow','jungle','city','moon']
    cases=[]
    for i,z in enumerate(Z):
        for f in (0,1,2): cases.append(dict(zone=z,fort=f,vehs=[V[(i*3+f+k)%7] for k in range(3)],lv=(i+f)%4,sq=[(U[(k+i)%10],1+k%3) for k in range(12)]))
        cases.append(dict(zone=z,amb=1+i%3,vehs=[V[i]],lv=i%4,sq=[(U[(k+i)%10],1+k%2) for k in range(8)]))
    cases+=[dict(zone='desert',fort=0,vehs=[],lv=0,sq=[]),dict(zone='desert',amb=1,vehs=['jeep'],lv=0,sq=[]),dict(zone='city',fort=2,vehs=[],lv=0,sq=[('medico',1)]),dict(zone='snow',fort=0,vehs=['jeep'],lv=0,sq=[('medico',1)]*3)]
    import json,time
    for c in cases:
        l=c['lv'];arm={k:{'a':l,'w':l,'s':l} for k in U+V}
        m=dict(type='asalto',arm=arm,zone=c['zone'],vehs=c['vehs'],airs=['bomb','carpet','missile','napalm'],squad=[{'ty':t,'r':r,'i':i} for i,(t,r) in enumerate(c['sq'])],ord=False,lim=12,buff=1.1,emul=1.4,wmul=1.3 if 'fort' in c else [0,2,5,10][c['amb']],imul=.85,garr=3,bossm=1.2,hpm=1,canRevive=True)
        m.update({'fort':c['fort']} if 'fort' in c else {'amb':c['amb']})
        pg.evaluate("m=>{window.__done=null;postMessage(m,'*')}",m)
        t0=time.time();bad=0;rev=False;peak=0;mn=1e9;shots=0;nu=None
        while time.time()-t0<110:
            pg.wait_for_timeout(400)
            r=pg.evaluate("""()=>{const a=__a,B=a.B;if(!B)return null;if(a.state==='battle'){a.setSpeed(2);const ks=['bomb','carpet','missile','napalm'];for(const k of ks)if(!(B.acd[k]>0)){B.air=k;a.strike();break}if(B.t>8)a.charge()}
              const q=[...B.u,...B.e,...B.v,...B.walls,B.flag];const nan=q.some(o=>!Number.isFinite(o.x)||!Number.isFinite(o.hp)||(o.y!==undefined&&!Number.isFinite(o.y)));
              return {nan,n:B.e.length,u:B.u.length,over:a.ovon(),t:B.t,txt:document.querySelector('#ov').innerText.slice(0,60),W:B.over}}""")
            if not r: continue
            nu=r['u'];bad+=r['nan'];peak=max(peak,r['n'])
            if r['over']:
                if 'Revivir' in pg.evaluate("document.querySelector('#ov').innerText") and not rev:
                    rev=True;pg.evaluate("window.ClawsAds={showRewarded:(a,f)=>f()};document.querySelector('[data-act=revive]').click()")
                    if not pg.evaluate("__a.ovon()&&!!document.querySelector('.adfail')"): errs.append('revivir con fallo mal')
                    pg.evaluate("window.ClawsAds={showRewarded:(a,f)=>a()};document.querySelector('[data-act=revive]').click()");continue
                pg.evaluate("document.querySelector('[data-act=embwin],[data-act=emblose]').click()");pg.wait_for_timeout(60);break
        d=pg.evaluate("window.__done")
        print(c['zone'],'F%d'%(c['fort']+1) if 'fort' in c else 'E%d'%c['amb'],'arm',l,'u',nu,c['vehs'],'nan',bad,'picoEnem',peak,'->',d and {k:d[k] for k in('win','stars','alive','t','revived')},flush=True)
        if not d: errs.append('sin fin '+json.dumps(c)[:100])
    print('ERRORES',list(dict.fromkeys(errs)))
