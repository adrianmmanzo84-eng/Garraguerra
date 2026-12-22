from playwright.sync_api import sync_playwright
U='http://localhost:8130/index.html'
errs=[]
def new(b,q='',w=412,h=915,init=None):
    pg=b.new_page(viewport={'width':w,'height':h},has_touch=True)
    if init: pg.add_init_script(init)
    pg.on('pageerror',lambda e:errs.append('JS '+str(e)[:200]));pg.on('console',lambda m:errs.append('CON '+m.text[:200]) if m.type=='error' else None)
    pg.on('response',lambda r:errs.append('404 '+r.url) if r.status>=400 else None)
    pg.add_init_script("window.__fast=true");pg.goto(U+q);pg.wait_for_function("window.__t&&window.__t.overlay()",timeout=20000);return pg
STUB="""()=>{ // reemplaza garra y asalto por respuestas inmediatas
 window.__sub=[];for(const id of ['fg','fa']){const f=document.getElementById(id);new MutationObserver(()=>{if(f.classList.contains('on')){window.__sub.push(id);setTimeout(()=>window.postMessage(id=='fg'?{type:'garraDone',got:['recluta','medico'],coins:12}:{type:'asaltoDone',win:window.__win!==false,amb:true,stars:2,alive:3,total:5,t:20,fallen:[0],revived:false},'*'),5)}}).observe(f,{attributes:true,attributeFilter:['class']})}}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=new(b);pg.evaluate(STUB)
    # recorre al azar todas las casillas con clicks al azar y comprueba que siempre se vuelva al turno
    r=pg.evaluate("""async()=>{const out={visitas:{},trabas:[],malos:[],textos:{}};const sleep=ms=>new Promise(r=>setTimeout(r,ms));
     const btns=()=>[...document.querySelectorAll('#ov button:not(:disabled)')];
     for(let rep=0;rep<520;rep++){ if(!__t.S||__t.S.st==='over'||rep%60===0){__t.begin(['dinamita','suerte','tuercas'][rep%3])}
      const S=__t.S;S.lap=1+rep%3;S.coins=Math.max(S.coins,rep%7?60:0);while(S.squad.length>12)S.squad.pop();if(rep%11===0)S.squad=[];S.tiles.forEach(t=>{const m={minas:2}[t.t]||({cuartel:1,suministros:1,arsenal:1,paracaidistas:1}[t.t]?3:1);t.lv=1+rep%m});
      window.__win=rep%4!==0;S.st='pick';const pos=rep%16;S.pos=(pos+15)%16;S.patrol.pos=(pos+8)%16;S.dice=[1,1+rep%6];S.rollT=2;S.skip=0;const t=S.tiles[pos].t;
      __t.choose(0);let n=0,last='';
      while(n++<400){await sleep(6);if(S!==__t.S)break;
        const ms=document.querySelector('#ov .ms');
        if(ms&&!__mines.over){const c=__mines.cells();if(rep%2){const i=Math.floor(Math.random()*56);if(!c[i].o)__mines.dig(i)}else{if(!c.some(x=>x.m))__mines.dig(20);const i=c.findIndex((x,k)=>x.m&&!x.f);if(i>=0)__mines.flag(i)}continue}
        if(__t.overlay()){const B=btns();const tx=document.querySelector('#ov').innerText;last=tx.slice(0,80);if(/undefined|NaN|\\[object|null/.test(tx))out.malos.push(tx.slice(0,200));
          if(/Operación (terminada|cumplida)|Operación cumplida/.test(tx)){S.st='over';break}
          if(B.length)B[Math.floor(Math.random()*B.length)].click();continue}
        if(S.st==='roll'&&!S.patrol.hop)break}
      out.visitas[t]=(out.visitas[t]||0)+1;if(n>=400)out.trabas.push([t,S.st,last]);
      if(!Number.isFinite(S.coins)||S.coins<0||!Number.isFinite(__t.power()))out.malos.push('estado '+t+' '+S.coins+' '+__t.power());
      if(S.st==='roll'&&__t.overlay())out.trabas.push(['tarjeta abierta en tu turno',t,last])}
     return out}""")
    print('CASILLAS',r)
    # todos los sucesos y eventos
    print('SUCESOS',pg.evaluate("""()=>{const out=[];for(const a of __t.AUTO){__t.begin('suerte');__t.auto(a);const t=document.querySelector('#ov').innerText;if(/undefined|NaN|object/.test(t))out.push(t)}return [__t.AUTO.length,out]}"""))
    # buscaminas ganado con banderas: un solo fin de turno
    print('MINAS',pg.evaluate("""async()=>{__t.begin('suerte');__t.mines();document.querySelector('#ov button').click();__mines.dig(20);const c=__mines.cells();c.forEach((x,i)=>{if(x.m&&!x.f)__mines.flag(i)});const seguir=[...document.querySelectorAll('#ov button')].some(b=>b.innerText=='Seguir');await new Promise(r=>setTimeout(r,1100));return {seguirAntes:seguir,recompensa:document.querySelector('#ov').innerText.slice(0,30)}}"""))
    pg.close()
    # tienda, cuartel, armería
    pg=new(b)
    print('TIENDA',pg.evaluate("""async()=>{const out=[];for(const lap of [1,2,3]){__t.begin('dinamita');const S=__t.S;S.lap=lap;const seen=new Set();for(let k=0;k<40;k++){S.coins=999;if(!__t.overlay()){const c=document.getElementById('c'),r=c.getBoundingClientRect();c.dispatchEvent(new PointerEvent('pointerdown',{clientX:r.left+187/720*r.width,clientY:r.top+1038/1280*r.height,bubbles:true}))}
      const B=[...document.querySelectorAll('#ov .shopi:not(:disabled)')].filter(b=>!seen.has(b.innerText));if(!B.length)break;seen.add(B[0].innerText);B[0].click()}
      out.push([lap,seen.size,S.squad.length,S.vehs.join(),S.airs.join(),/undefined|NaN/.test(document.querySelector('#ov').innerText)])}return out}"""))
    print('CUARTEL',pg.evaluate("""async()=>{__t.addMed(99999);__t.setOps(9);__t.showHQ(()=>{});const q=()=>[...document.querySelectorAll('#ov button:not(:disabled)')];let n=0;
      for(let k=0;k<60;k++){const b=q().find(b=>b.closest('.hq')&&!b.classList.contains('maxed'));if(!b)break;b.click();n++}
      q().find(b=>/^Armer/.test(b.innerText.trim())).click();const N=document.querySelectorAll('.armg button').length;let m=0,bad=[];
      for(let i=0;i<N;i++){document.querySelectorAll('.armg button')[i].click();for(let k=0;k<12;k++){const b=q().find(b=>b.closest('.col'));if(!b)break;b.click();m++;}const im=[...document.querySelectorAll('#ov img')];await Promise.all(im.map(x=>x.decode().catch(()=>bad.push(x.src))));if(/undefined|NaN/.test(document.querySelector('#ov').innerText))bad.push(i);q().find(b=>b.innerText=='Volver').click()}
      return {mejorasCuartel:n,unidades:N,mejorasArmeria:m,malos:bad}}"""))
    # guardado: recarga
    pg.reload();pg.wait_for_function("window.__t&&window.__t.overlay()");print('GUARDADO',pg.evaluate("[__t.OPS,__t.MED()>0,JSON.stringify(__t.HQ())]"))
    # guardado dañado
    pg.evaluate("localStorage.setItem('gg.hq','{roto');localStorage.setItem('gg.med','null');localStorage.setItem('gg.arm','null')");pg.reload()
    try: pg.wait_for_function("window.__t&&window.__t.overlay()",timeout=8000);print('DAÑADO ok',pg.evaluate("document.querySelector('#ov').innerText.match(/.* medallas/)[0]"))
    except Exception as e: print('DAÑADO falla')
    print('ERRORES',list(dict.fromkeys(errs))[:12],len(errs))
