import sys,time;sys.path.insert(0,'/home/claude/tools')
from harness import start
# filma a animação de vitória: derruba o forte e o super tanque e tira fotos da tela em vários momentos
p,b,pg,errs=start(sys.argv[1],mode='battle',helpers=1,w=900,h=380,render_every=1)
pg.wait_for_timeout(1500)
pg.evaluate("()=>{const d=__dbg,t=d.tank;t.x=d.B3.x;t.z=d.B3.z+20;t.head=1.57;t.y=d.ground(t.x,t.z).y;d.damage(d.BOSS.core,999)}")
pg.wait_for_timeout(600)
pg.evaluate("()=>__dbg.damage(__dbg.BOSS.o,999)")
t0=time.time();shots=eval(sys.argv[3]) if len(sys.argv)>3 else [1.5,3,4.5,6,8,10]
for k,ts in enumerate(shots):
  while time.time()-t0<ts:time.sleep(.05)
  pg.screenshot(path=f"{sys.argv[2]}_{k}.jpg",quality=82)
  print(ts,pg.evaluate("()=>[__dbg.VICT.on,__dbg.VICT.t.toFixed(1),__dbg.DOOR.open.toFixed(2),document.body.className,!document.getElementById('ov').hidden]"))
print('erros',errs[:3]);b.close();p.stop()
