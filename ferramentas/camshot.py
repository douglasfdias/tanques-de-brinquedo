# câmera livre: camshot.py arquivo saida "px,py,pz,tx,ty,tz;..."
import sys, time
from playwright.sync_api import sync_playwright
THREE=open('/home/claude/game/three.min.js').read()
html,out,views=sys.argv[1],sys.argv[2],sys.argv[3]
pre=sys.argv[4] if len(sys.argv)>4 else ''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':900,'height':500})
    pg.add_init_script("(()=>{const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>r(t=>{if(!window.__stop)cb(t)})})()")
    pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    pg.goto('file://'+html); pg.wait_for_function('window.__dbg',timeout=60000)
    pg.click('.mode[data-m="explore"]'); time.sleep(3)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    if pre: pg.evaluate('()=>{'+pre+'}'); time.sleep(1)
    pg.evaluate("()=>{window.__stop=true;document.querySelectorAll('.hud,.modal').forEach(e=>e.style.display='none')}")
    for k,v in enumerate(views.split(';')):
        a=[float(x) for x in v.split(',')]
        pg.evaluate("a=>{const d=__dbg,r=d.renderer;const cam=new THREE.PerspectiveCamera(45,900/500,.5,500);cam.position.set(a[0],a[1],a[2]);cam.lookAt(a[3],a[4],a[5]);r.setRenderTarget(null);r.setSize(900,500,false);d.scene.fog.near=400;d.scene.fog.far=800;r.shadowMap.needsUpdate=true;r.render(d.scene,cam)}",a)
        pg.screenshot(path=f'{out}_{k}.png')
    print(errs);b.close()
