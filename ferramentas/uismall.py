import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],mode=None,w=667,h=320,render_every=1);pg.wait_for_timeout(1500)
pg.screenshot(path='/home/claude/work/st_small.png')
pg.evaluate("()=>document.querySelector('.mode[data-m=\"explore\"]').click()");pg.wait_for_timeout(800)
pg.click('#helpB');pg.wait_for_timeout(300);pg.screenshot(path='/home/claude/work/pause_small.png')
pg.click('[data-v=save]');pg.wait_for_timeout(300);pg.screenshot(path='/home/claude/work/save_small.png')
print(errs);b.close();p.stop()
