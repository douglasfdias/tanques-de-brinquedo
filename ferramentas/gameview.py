import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
# como o jogador vê: põe o tanque em cada lugar e tira foto da tela do jogo (câmera do jogo)
p,b,pg,errs=start(sys.argv[1],w=int(sys.argv[4]) if len(sys.argv)>4 else 1000,h=int(sys.argv[5]) if len(sys.argv)>5 else 420,render_every=1)
pg.wait_for_timeout(1500)
for k,(x,z,h,yaw) in enumerate(eval(sys.argv[3])):
  pg.evaluate("([x,z,h,yaw])=>{const d=__dbg,t=d.tank;t.x=x;t.z=z;t.head=h;t.vx=t.vz=0;t.y=d.ground(x,z).y;d.setCam(1,yaw)}",[x,z,h,yaw])
  pg.wait_for_timeout(2200);pg.screenshot(path=f"{sys.argv[2]}_{k}.jpg",quality=85)
print(errs[:3]);b.close();p.stop()
