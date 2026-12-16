import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],render_every=1);pg.wait_for_timeout(1200)
info=pg.evaluate("()=>__dbg.BUR.map(b=>[+b.x.toFixed(1),+b.z.toFixed(1),b.rich])");print('baus',len(info),info)
x,z=info[0][0],info[0][1]
pg.evaluate("([x,z])=>{const d=__dbg;d.tank.x=x-5;d.tank.z=z+1}",[x,z]);pg.wait_for_timeout(2500);pg.screenshot(path='/home/claude/work/bur_x.png')
r=pg.evaluate("([x,z])=>{const d=__dbg;const p0=d.pcs;d.crater(x,z,1.8,.24);const a=d.BUR[0].found;d.crater(x+.3,z,1.8,.24);return [a,d.BUR[0].found,p0]}",[x,z]);print('tiros',r)
pg.wait_for_timeout(1800);pg.screenshot(path='/home/claude/work/bur_open.png');pg.wait_for_timeout(3000)
print('pecinhas depois',pg.evaluate("()=>[__dbg.pcs,__dbg.mbs]"),'erros',errs[:3]);b.close();p.stop()
