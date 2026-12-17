import sys,base64;sys.path.insert(0,'/home/claude/tools')
from harness import start
# vista de cima ortográfica, girada como a planta: casa à direita, cerca do início à esquerda
out=sys.argv[2];w=int(sys.argv[3]) if len(sys.argv)>3 else 1500
p,b,pg,errs=start(sys.argv[1],w=w,h=int(w*0.56),render_every=1)
pg.wait_for_timeout(1500)
u=pg.evaluate("""(w)=>{const d=__dbg,r=d.renderer,s=d.scene,f=s.fog;s.fog=null;const W=d.W,D=d.D,h=Math.round(w*.56);
 const pad=14,hw=(D+40)/2,hh=hw*h/w;const cam=new THREE.OrthographicCamera(-hw,hw,hh,-hh,1,900);
 cam.up.set(-1,0,0);cam.position.set(W/2,400,D/2-14);cam.lookAt(W/2,0,D/2-14);r.setSize(w,h,false);r.render(s,cam);s.fog=f;return r.domElement.toDataURL('image/jpeg',.88)}""",w)
open(out,'wb').write(base64.b64decode(u.split(',')[1]));print(errs[:3]);b.close();p.stop()
