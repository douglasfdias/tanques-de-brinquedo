import sys, time
from playwright.sync_api import sync_playwright
THREE=open('/home/claude/game/three.min.js').read()
html,out=sys.argv[1],sys.argv[2]
W,H=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (844,340)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':W,'height':H},has_touch=True)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
    pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=open('/home/claude/tools/fonts.css').read(),content_type='text/css'))
    pg.goto('file://'+html); pg.wait_for_function('window.__dbg',timeout=60000); time.sleep(2)
    pg.screenshot(path=out+'_start.png')
    pg.click('.pill[data-v="set"]'); time.sleep(.5); pg.screenshot(path=out+'_ajustes.png')
    pg.click('#go'); time.sleep(.3)
    pg.click('.hlp[data-h="2"]'); pg.click('.dif[data-d="dificil"]'); time.sleep(.2); pg.screenshot(path=out+'_start2.png')
    pg.click('.dif[data-d="normal"]')
    pg.click('.mode[data-m="battle"]'); time.sleep(10)
    pg.screenshot(path=out+'_battle.png')
    pg.evaluate("()=>{__dbg.AI.waveT=0.5;__dbg.AI.money=99}"); time.sleep(4); pg.screenshot(path=out+'_onda.png')
    pg.click('#bb'); time.sleep(1.2); pg.screenshot(path=out+'_build.png'); pg.click('#bb')
    pg.click('#helpB'); time.sleep(.5); pg.screenshot(path=out+'_pausa.png'); pg.click('#go')
    pg.click('#tb'); time.sleep(.5); pg.screenshot(path=out+'_tanque.png'); pg.click('#upX')
    print('erros',errs[:8]); b.close()
