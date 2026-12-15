import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
import json
p,b,pg,errs=start(sys.argv[1],render_every=1);pg.wait_for_timeout(1500)
N=int(sys.argv[2]) if len(sys.argv)>2 else 120
stat="""()=>{const d=__dbg,r=d.renderer;let objs=0,meshes=0;d.scene.traverse(o=>{objs++;if(o.isMesh)meshes++});return{heapMB:+(performance.memory.usedJSHeapSize/1048576).toFixed(1),objs,meshes,geos:r.info.memory.geometries,tex:r.info.memory.textures,calls:r.info.render.calls,tris:r.info.render.triangles,OBS:d.OBS.length,SURF:d.SURF.length,maxMs:Math.round(window.__max||0)}}"""
print('antes',pg.evaluate(stat))
res=pg.evaluate("""N=>new Promise(res=>{const d=__dbg;d.pcs=99999;d.mbs=999;for(let i=0;i<3;i++)d.levelUp&&d.levelUp();
 d.setCam&&d.setCam(1,0);const kinds=['wall','wall','wall','tower','ramp','bridge','wall','gum'];let i=0,ok=0,why={};
 const B=d.B1;function step(){if(i>=N){res({ok,why});return}
  const piece=kinds[i%kinds.length];d.setPiece(piece);if(!d.building)d.toggleBuild();
  const a=i*0.7,rr=4+ (i%20)*0.7;const x=B.x+Math.cos(a)*rr,z=B.z+Math.sin(a)*rr;d.tank.x=x-2;d.tank.z=z;
  setTimeout(()=>{const [sx,sy]=d.w2s(x,z);const before=d.pcs;d.tryPlace(sx,sy);if(d.pcs<before)ok++;i++;setTimeout(step,0)},30)}
 step()})""",N)
print('colocados',res)
pg.evaluate("()=>{if(__dbg.building)__dbg.toggleBuild();window.__max=0}")
pg.wait_for_timeout(4000)
print('depois',pg.evaluate(stat))
print('erros',errs[:3]);b.close();p.stop()
