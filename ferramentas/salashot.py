import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start('/home/claude/game/index.html',mode='battle',helpers=1,w=844,h=390,render_every=1,scn='sala')
pg.add_style_tag(content=open('/home/claude/tools/fonts.css').read())
pg.evaluate("()=>{__dbg.PL.max=999;__dbg.PL.hp=999}")
def go(n,u,v,yaw,lv=0,head=1.57,wait=3500):
    pg.evaluate("([u,v,y,l,h])=>{const d=__dbg,t=d.tank;t.x=30+u;t.z=130+v;t.head=h;t.vx=t.vz=0;t.y=d.ground(t.x,t.z).y;d.setCam(l,y)}",[u,v,yaw,lv,head]);pg.wait_for_timeout(wait);pg.screenshot(path=f'/home/claude/shots/r{n}.png')
pg.wait_for_timeout(4000)
go(1,60,100,0);go(2,28,95,.4);go(3,40,76,-.5);go(4,70,55,0);go(5,24,46,0.3);go(6,68,92,1.6)
print(errs[:4],pg.evaluate("()=>({obs:__dbg.OBS.length,mb:__dbg.PICK.filter(p=>p.kind==='marble').length,pc:__dbg.PICK.length,pts:__dbg.PTS.map(p=>[Math.round(p.x-30),Math.round(p.z-130)]).join(' '),tris:__dbg.renderer.info.render.triangles})"));b.close();p.stop()
from PIL import Image
s=Image.new('RGB',(1688,1170))
for i in range(6): s.paste(Image.open(f'/home/claude/shots/r{i+1}.png').convert('RGB'),((i%2)*844,(i//2)*390))
s.save('/home/claude/shots/r.jpg',quality=88)
