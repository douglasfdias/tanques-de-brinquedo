import sys,base64;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],render_every=1);pg.wait_for_timeout(1000)
pg.evaluate("()=>{__dbg.DOG.t=0}");pg.wait_for_timeout(2500)
st=pg.evaluate("()=>{const d=__dbg.DOG;return [d.st,+d.x.toFixed(1),+d.z.toFixed(1),d.path.length]}");print('dog',st)
def shot(name,cx,cz,h,dx,dz):
  u=pg.evaluate("""([cx,cz,h,dx,dz])=>{const d=__dbg,r=d.renderer,s=d.scene,f=s.fog;s.fog=null;const cam=new THREE.PerspectiveCamera(45,1200/900,.5,2000);cam.position.set(cx+dx,h,cz+dz);cam.lookAt(cx,d.terrH(cx,cz)+h*.15,cz);r.setSize(1200,900,false);r.render(s,cam);const u=r.domElement.toDataURL('image/jpeg',.85);s.fog=f;return u}""",[cx,cz,h,dx,dz])
  open('/home/claude/work/cr_'+name+'.jpg','wb').write(base64.b64decode(u.split(',')[1]))
d=pg.evaluate("()=>[__dbg.DOG.x,__dbg.DOG.z]");shot('dog',d[0],d[1],22,-26,20)
h=pg.evaluate("()=>{const c=__dbg.CRIT.find(c=>c.k==='ham');return [c.x,c.z]}");shot('ham',h[0],h[1],12,-12,10)
s=pg.evaluate("()=>{const c=__dbg.CRIT.find(c=>c.k==='sq');return [c.x,c.z,c.y]}");print('sq',s);shot('sq',max(2,min(222,s[0])),max(2,min(166,s[1])),34,14 if s[0]<10 else -14,-10 if s[1]>150 else 12)
f=pg.evaluate("()=>{const c=__dbg.CRIT.find(c=>c.k==='fly');return [c.x,c.z]}");shot('fly',f[0],f[1],6,-4,4)
print('erros',errs[:3]);b.close();p.stop()
