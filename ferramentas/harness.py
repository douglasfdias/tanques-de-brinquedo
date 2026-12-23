import sys, json, time
from playwright.sync_api import sync_playwright
THREE=open('/home/claude/game/three.min.js').read()
INIT=open('/home/claude/tools/soak.py').read().split('INIT = """')[1].split('"""')[0]
def start(html,mode='explore',w=844,h=390,helpers=0,render_every=20,scn=None):
    p=sync_playwright().start()
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--enable-precise-memory-info','--js-flags=--expose-gc'])
    pg=b.new_page(viewport={'width':w,'height':h})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append('C:'+m.text[:400]) if m.type=='error' else None)
    pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body='',content_type='text/css'))
    pg.add_init_script(INIT)
    if scn: pg.add_init_script("try{sessionStorage.setItem('tq_scn','%s')}catch(e){}"%scn)
    pg.goto('file://'+html);pg.wait_for_function('window.__dbg',timeout=90000)
    pg.evaluate("n=>{window.__renderEvery=n;const r=__dbg.renderer,orig=r.render.bind(r);let k=0,last=false;r.render=(s,c)=>{if(s===__dbg.scene){last=(k++%window.__renderEvery)===0;if(!last)return;orig(s,c)}else if(last)orig(s,c)}}",render_every)
    if mode:
        pg.evaluate(f"()=>{{const h=document.querySelector('.hlp[data-h=\"{helpers}\"]');if(h)h.click()}}")
        pg.evaluate(f"()=>document.querySelector('.mode[data-m=\"{mode}\"]').click()")
        pg.evaluate("()=>{window.__simOn=true}")
    return p,b,pg,errs
