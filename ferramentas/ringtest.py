import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
import json
p,b,pg,errs=start(sys.argv[1]);pg.wait_for_timeout(1500)
r=pg.evaluate("""()=>new Promise(res=>{const d=__dbg,K=d.keys,out=[];let x=52,z=36;for(let t=0;t<400;t++){const cx=20+Math.random()*60,cz=15+Math.random()*90;if(!d.OBS.some(o=>!o.dead&&Math.hypot(o.x-cx,o.z-cz)<o.ext+11)&&d.terrH(cx,cz)>-.1&&d.cellType(cx,cz)!==6){x=cx;z=cz;break}}out.push(['spot',+x.toFixed(1),+z.toFixed(1)]);
 for(const[a,c]of[[4,0],[-4,0],[0,4],[0,-4],[3,3],[-3,3],[3,-3],[-3,-3]])for(let i=0;i<7;i++)d.moundAt(x+a,z+c,12);
 const keys=['d','a','w','s'];let ki=0;
 function one(){if(ki>=keys.length){res(out);return}['w','a','s','d'].forEach(k=>K[k]=false);d.tank.x=x;d.tank.z=z;d.tank.vx=d.tank.vz=0;d.tank.stuck=0;K[keys[ki]]=true;let f=0;window.__max=0;
  (function st(){f++;if(f<150){setTimeout(st,0);return}out.push([keys[ki],+d.ground(x+4,z).y.toFixed(2),+Math.hypot(d.tank.x-x,d.tank.z-z).toFixed(2),Math.round(window.__max)]);ki++;one()})()}
 one()})""")
print(json.dumps(r),'erros',errs[:3]);b.close();p.stop()
