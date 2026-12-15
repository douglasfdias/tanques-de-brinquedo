import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
import json
p,b,pg,errs=start(sys.argv[1],render_every=1);pg.wait_for_timeout(1500)
r=pg.evaluate("""()=>new Promise(res=>{const d=__dbg;d.pcs=99999;d.mbs=999;for(let i=0;i<3;i++)d.levelUp();const out={};
 const kinds=['wall','tower','gum','bino','repair','shield','ramp','bridge'];let i=0;const B=d.B1;
 const cnt=()=>{let m=0;d.scene.traverse(o=>{if(o.isMesh&&o.visible)m++});return[m,d.renderer.info.memory.textures]};
 function step(){if(i>=kinds.length*3){res(out);return}const k=kinds[i%kinds.length];d.setPiece(k);if(!d.building)d.toggleBuild();
  const a=i*0.9,rr=6+(i%6);const x=B.x+Math.cos(a)*rr,z=B.z+Math.sin(a)*rr;d.tank.x=x-2.5;d.tank.z=z;
  setTimeout(()=>{const c0=cnt();d.renderer.render(d.scene,d.camera);const [sx,sy]=d.w2s(x,z);const p0=d.pcs;d.tryPlace(sx,sy);d.renderer.render(d.scene,d.camera);const c1=cnt();
   if(d.pcs<p0)(out[k]=out[k]||[]).push([c1[0]-c0[0],c1[1]-c0[1]]);i++;setTimeout(step,0)},40)}
 step()})""")
print(json.dumps(r));print(errs[:3]);b.close();p.stop()
