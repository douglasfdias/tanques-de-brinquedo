import sys,base64;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],render_every=1);pg.wait_for_timeout(1000)
def shot(name,kind,h,dx,dz):
  u=pg.evaluate("""([kind,h,dx,dz])=>{const d=__dbg,c=d.CRIT.find(c=>c.k===kind),r=d.renderer,s=d.scene,f=s.fog;s.fog=null;const P=c.g.position;const cam=new THREE.PerspectiveCamera(45,1200/900,.1,2000);cam.position.set(P.x+dx,P.y+h,P.z+dz);cam.lookAt(P.x,P.y,P.z);r.setSize(1200,900,false);r.render(s,cam);const u=r.domElement.toDataURL('image/jpeg',.85);s.fog=f;return [u,P.x,P.y,P.z,c.g.visible]}""",[kind,h,dx,dz])
  print(name,u[1:]);open('/home/claude/work/c2_'+name+'.jpg','wb').write(base64.b64decode(u[0].split(',')[1]))
shot('fly','fly',1.5,2.5,2.5);shot('sq','sq',6,7,7);shot('lady','lady',.8,.9,.9);shot('hop','hop',1.2,1.6,1.6)
b.close();p.stop()
