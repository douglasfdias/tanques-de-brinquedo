# capturas de lugares do quintal: look.py arquivo saida "x,z,lv,yaw;x,z,lv,yaw;..."
import sys, time
from playwright.sync_api import sync_playwright
THREE=open('/home/claude/game/three.min.js').read();FONTS=open('/home/claude/tools/fonts.css').read()
html,out,spots=sys.argv[1],sys.argv[2],sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':844,'height':340})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=FONTS,content_type='text/css'))
    pg.goto('file://'+html); pg.wait_for_function('window.__dbg',timeout=60000)
    pg.click('.mode[data-m="explore"]'); time.sleep(2)
    pg.evaluate("()=>{document.querySelector('.qb[data-q=\"2\"]').click();window.__noq=true}")
    for k,sp in enumerate(spots.split(';')):
        x,z,lv,yaw=[float(v) for v in sp.split(',')]
        pg.evaluate("([x,z,lv,yaw])=>{const d=__dbg;d.tank.x=x;d.tank.z=z;d.setCam&&d.setCam(lv,yaw)}",[x,z,lv,yaw]); time.sleep(5)
        pg.screenshot(path=f'{out}_{k}.png')
    print(errs); b.close()
