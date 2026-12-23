import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start('/home/claude/game/index.html',mode='battle',helpers=0,w=844,h=390,render_every=1,scn='sala')
pg.add_style_tag(content=open('/home/claude/tools/fonts.css').read())
pg.evaluate("()=>{__dbg.PL.max=999;__dbg.PL.hp=999}");pg.wait_for_timeout(3000)
ev="""([t,x,y])=>document.getElementById('gl').dispatchEvent(new PointerEvent(t,{pointerId:3,pointerType:'touch',clientX:x,clientY:y,bubbles:true}))"""
def go(n,u,v,yaw,drag,head=1.57):
    pg.evaluate("([u,v,y,h])=>{const d=__dbg,t=d.tank;t.x=30+u;t.z=130+v;t.head=h;t.vx=t.vz=0;t.y=d.ground(t.x,t.z).y;d.setCam(0,y)}",[u,v,yaw,head]);pg.evaluate(ev,['pointerdown',400,200]);pg.evaluate(ev,['pointermove',400,200+drag]);pg.evaluate(ev,['pointerup',400,200+drag]);pg.wait_for_timeout(3000);pg.screenshot(path=f'/home/claude/shots/r{n}.png')
go(1,60,98,0,-150);go(2,66,58,-.2,-20);go(3,24,50,0,-10);go(4,45,55,3.1,0)
pg.evaluate("()=>{__dbg.PL.dead=0;__dbg.startVictory()}");pg.wait_for_timeout(5200);pg.screenshot(path='/home/claude/shots/r5.png');pg.wait_for_timeout(4500);pg.screenshot(path='/home/claude/shots/r6.png')
print(errs[:4]);b.close();p.stop()
from PIL import Image
s=Image.new('RGB',(1688,1170))
for i in range(6): s.paste(Image.open(f'/home/claude/shots/r{i+1}.png').convert('RGB'),((i%2)*844,(i//2)*390))
s.save('/home/claude/shots/r.jpg',quality=88)
