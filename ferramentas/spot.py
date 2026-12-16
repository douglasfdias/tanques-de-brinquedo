import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],render_every=1);pg.wait_for_timeout(1200)
for i,spec in enumerate(sys.argv[3:]):
  x,z=map(float,spec.split(','))
  pg.evaluate("([x,z])=>{const d=__dbg;d.tank.x=x;d.tank.z=z;d.tank.vx=d.tank.vz=0}",[x,z]);pg.wait_for_timeout(2500)
  pg.screenshot(path=f'{sys.argv[2]}_{i}.png')
print(errs[:3]);b.close();p.stop()
