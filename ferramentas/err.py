import sys
from playwright.sync_api import sync_playwright
THREE=open('/home/claude/game/three.min.js').read()
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
  pg=b.new_page();errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e)+' '+(e.stack or '')[:300]))
  pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript'))
  pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body='',content_type='text/css'))
  pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(8000);print(errs[:3]);b.close()
