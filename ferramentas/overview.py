import sys,base64;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],w=1200,h=900,render_every=1);pg.wait_for_timeout(1500)
views=sys.argv[3:] if len(sys.argv)>3 else ['top']
for v in views:
  url=pg.evaluate("""v=>{const d=__dbg,r=d.renderer,s=d.scene,f=s.fog;s.fog=null;const W=d.W||224,D=d.D||168;
   const cam=new THREE.PerspectiveCamera(v==='top'?50:45,1200/900,1,2000);
   if(v==='top'){cam.position.set(W/2,250,D/2+60);cam.lookAt(W/2,0,D/2+8)}
   else{const [x,z,h,dx,dz]=v.split(',').map(Number);cam.position.set(x+dx,h,z+dz);cam.lookAt(x,0,z)}
   r.setSize(1200,900,false);r.render(s,cam);const u=r.domElement.toDataURL('image/jpeg',.85);s.fog=f;return u}""",v)
  open(sys.argv[2]+'_'+v.replace(',','_')+'.jpg','wb').write(base64.b64decode(url.split(',')[1]))
print(errs[:3]);b.close();p.stop()
