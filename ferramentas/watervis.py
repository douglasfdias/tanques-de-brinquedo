import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],render_every=1);pg.wait_for_timeout(1200)
out=sys.argv[2]
pg.evaluate("""()=>{const d=__dbg;const x=d.tank.x+6,z=d.tank.z+3;for(let k=0;k<6;k++){d.crater(x,z,2.2,.5,null);d.crater(x+2.5,z+.5,2,.5,null)}}""")
pg.wait_for_timeout(2500)

pg.wait_for_timeout(600);pg.screenshot(path=out+'_hole.png')
pg.evaluate("()=>{const d=__dbg;d.tank.x=74;d.tank.z=34}");pg.wait_for_timeout(3500);pg.screenshot(path=out+'_bank.png')
print(errs[:3]);b.close();p.stop()
