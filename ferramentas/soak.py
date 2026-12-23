# Uso: python3 soak.py <arquivo.html> <minutos_de_jogo> <modo explore|battle> [tiros 0/1]
import sys, json, time
from playwright.sync_api import sync_playwright
html, mins, mode = sys.argv[1], float(sys.argv[2]), sys.argv[3]
scn = sys.argv[5] if len(sys.argv) > 5 else ''
shoot = len(sys.argv) > 4 and sys.argv[4] == '1'
THREE = open('/home/claude/game/three.min.js').read()
INIT = """
(()=>{let fake=0;const step=1000/30;window.__simOn=false;window.__cpu=0;window.__frames=0;
const realNow=performance.now.bind(performance);window.__realNow=realNow;
performance.now=()=>window.__simOn?fake:realNow();
const q=[];window.requestAnimationFrame=cb=>{q.push(cb);return q.length};
function pump(){const cbs=q.splice(0);if(window.__simOn){fake+=step}else{fake=realNow()}
 const t0=realNow();for(const cb of cbs)cb(fake);const dtc=realNow()-t0;window.__cpu+=dtc;if(window.__simOn){window.__max=Math.max(window.__max||0,dtc);if(dtc>50)window.__spk=(window.__spk||0)+1;if(dtc>300)(window.__big=window.__big||[]).push([window.__T,+(fake/1000).toFixed(1),Math.round(dtc),window.__dbg?__dbg.QUAL:-1,window.__dbg?__dbg.AI.waveN:-1])};window.__frames++;setTimeout(pump,0)}
setTimeout(pump,0);})();
"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--enable-precise-memory-info','--js-flags=--expose-gc','--disable-background-networking','--disable-sync'])
    pg = b.new_page(viewport={'width':844,'height':390}, device_scale_factor=1)
    errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/three.min.js', lambda r: r.fulfill(body=THREE, content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**', lambda r: r.fulfill(body=open('/home/claude/tools/fonts.css').read(),content_type='text/css'))
    pg.add_init_script(INIT)
    if scn: pg.add_init_script("try{sessionStorage.setItem('tq_scn','%s')}catch(e){}"%scn)
    pg.goto('file://'+html)
    pg.wait_for_function('window.__dbg', timeout=60000)
    # pula renderização na maior parte dos quadros para a simulação andar rápido
    pg.evaluate("""()=>{const r=__dbg.renderer,orig=r.render.bind(r);let n=0,last=false;window.__renderEvery=20;r.render=(s,c)=>{if(s===__dbg.scene){last=(n++%window.__renderEvery)===0;if(!last)return;const t0=window.__realNow();orig(s,c);window.__calls=r.info.render.calls;window.__tris=r.info.render.triangles;window.__rms=window.__realNow()-t0;window.__rmax=Math.max(window.__rmax||0,window.__rms)}else if(last)orig(s,c)}}""")
    pg.evaluate("()=>{const h=document.querySelector('.hlp[data-h=\"2\"]');if(h)h.click()}")
    pg.evaluate("m=>{const b=[...document.querySelectorAll('#ovB button,.mode,#go')];const t=b.find(x=>x.dataset&&x.dataset.m===m)||b.find(x=>/batalha/i.test(x.textContent)&&m==='battle')||b.find(x=>/explorar|livre|começar/i.test(x.textContent));t.click()}", mode)
    pg.evaluate("()=>{window.__simOn=true;(function tr(){const d=__dbg;if(d.ALLY)for(const a of d.ALLY)if(!a.dead&&!(d.PLs&&d.PLs.dead>0)){const m=Math.hypot(a.x-d.tank.x,a.z-d.tank.z);window.__minAP=Math.min(window.__minAP??99,m)}requestAnimationFrame(tr)})()}")
    print('erros iniciais', errs)
    stat = """()=>{const d=__dbg;let objs=0;const geos=new Set(),mats=new Set();d.scene.traverse(o=>{objs++;if(o.geometry)geos.add(o.geometry.uuid);if(o.material)(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>mats.add(m.uuid))});
      const mi=d.renderer.info.memory;return {simMin:+(performance.now()/60000).toFixed(2),heapMB:+(performance.memory.usedJSHeapSize/1048576).toFixed(1),objs,sceneGeos:geos.size,mats:mats.size,glGeos:mi.geometries,glTex:mi.textures,
      progs:d.renderer.info.programs.length,PICK:d.PICK.length,OBS:d.OBS.length,SURF:d.SURF.length,ants:d.ANT.list.length,fields:Object.keys(d.NAV.fields).length,dom:document.querySelectorAll('*').length,
      cpuMsPerFrame:+(window.__cpu/window.__frames).toFixed(2),qual:d.QUAL,calls:window.__calls,tris:window.__tris,renderMs:+(window.__rms||0).toFixed(1),maxMs:+(window.__max||0).toFixed(0),spikes:window.__spk||0,rmax:+(window.__rmax||0).toFixed(0),minAP:+(window.__minAP??99).toFixed(2)}}"""
    dirs=['w','a','s','d']
    t_end = mins*60
    k=0; nextLog=0
    t0=time.time()
    while True:
        st = pg.evaluate(stat)
        sim = st['simMin']*60
        if sim >= nextLog:
            pg.evaluate("()=>{window.__cpu=0;window.__frames=0;window.__max=0;window.__spk=0;window.__rmax=0;window.__minAP=99}")
            print(json.dumps(st), flush=True); nextLog += 60
        if sim >= t_end: break
        # dirige em direções que mudam
        pg.evaluate("k=>{const K=__dbg.keys;['w','a','s','d',' '].forEach(x=>K[x]=false);K[['w','a','s','d'][k%4]]=true;if(k%3==0)K[['w','a','s','d'][(k+1)%4]]=true;if(SHOOT)K[' ']=true}".replace('SHOOT','true' if shoot else 'false'), k)
        k+=1
        time.sleep(1.5)
    print('grandes',pg.evaluate('window.__big||[]'));print('erros', errs[:5], 'tempo real s', round(time.time()-t0))
    b.close()
