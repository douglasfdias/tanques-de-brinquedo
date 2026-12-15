import sys, time
from playwright.sync_api import sync_playwright
THREE=open('/home/claude/game/three.min.js').read()
html,out=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':844,'height':390})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    pg.goto('file://'+html); pg.wait_for_function('window.__dbg',timeout=60000)
    pg.click('.mode[data-m="explore"]'); time.sleep(3)
    info=pg.evaluate("""()=>{const d=__dbg;let best=null;for(let z=36;z<50;z+=.5)for(let x=66;x<76;x+=.5){const h=d.terrH(x,z);if(h>.45&&h<.75&&Math.abs(d.terrH(x+2,z)-h)<.2&&!d.OBS.some(o=>d.obsHit(o,x,z,2.5))){best=[x,z,h];break}}
      const [x,z]=best;const hs=[];for(let n=0;n<5;n++){d.crater(x,z,1.8,.24);hs.push(d.terrH(x,z).toFixed(2)+(d.isDeep(x,z)?' FUNDO':d.terrH(x,z)<0?' raso':' seco'))}
      // uma poça rasa ao lado, para comparar
      let x2=x+5;for(let n=0;n<4;n++)d.crater(x2,z,1.8,.24);
      // corta a passagem norte
      for(const zz of[27.5,29.5,31.5])d.crater(80,zz,1.8,.24);
      d.tank.x=x+2;d.tank.z=z+5;return {spot:best,hs,raso2:d.terrH(x2,z).toFixed(2)}}""")
    print(info)
    pg.evaluate("()=>{__dbg.camLv=2}"); time.sleep(6); pg.screenshot(path=out+'_poca.png')
    pg.evaluate("()=>{const d=__dbg;d.tank.x=72;d.tank.z=30}"); time.sleep(6); pg.screenshot(path=out+'_corte.png')
    pg.evaluate("()=>{const d=__dbg;d.tank.x=70;d.tank.z=62;d.camLv=0}"); time.sleep(6); pg.screenshot(path=out+'_lagoa.png')
    print(errs); b.close()
