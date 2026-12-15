import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
import json
p,b,pg,errs=start(sys.argv[1])
pg.wait_for_timeout(1500)
r=pg.evaluate("""()=>new Promise(res=>{const d=__dbg,K=d.keys,out=[];
 function drive(x,z,key,frames,cb){['w','a','s','d'].forEach(k=>K[k]=false);d.tank.x=x;d.tank.z=z;d.tank.vx=d.tank.vz=0;let f=0;window.__max=0;K[key]=true;
   const x0=x,z0=z;(function st(){f++;if(f<frames){setTimeout(st,0);return}K[key]=false;cb({moved:+Math.hypot(d.tank.x-x0,d.tank.z-z0).toFixed(2),maxMs:Math.round(window.__max||0),y:+d.tank.y.toFixed(2)})})()}
 // caso 1: morro grande (3 despejos de 12 pás) e dirigir contra ele
 const mx=52,mz=36;for(let i=0;i<3;i++)d.moundAt(mx,mz,12);
 drive(mx-7,mz,'d',90,r1=>{out.push(['morro alto, subir',r1]);
 // caso 2: tanque em cima do morro e tentar descer em cada direção
 drive(mx,mz,'a',60,r2=>{out.push(['descer do topo',r2]);
 // caso 3: buraco (crateras em volta do tanque) e tentar sair
 const px=60,pz=90;for(let i=0;i<6;i++)d.crater(px,pz,2.2,.5,'#6b4a2b');
 drive(px,pz,'d',90,r3=>{out.push(['sair do buraco',r3,'h',+d.terrH(px,pz).toFixed(2)]);
 // caso 4: tanque ao lado do morro, despejar morro encostado e andar
 drive(mx+6,mz,'a',90,r4=>{out.push(['contra o morro pelo outro lado',r4]);res(out)})})})})})""")
for x in r: print(json.dumps(x,ensure_ascii=False))
print('erros',errs[:3]);b.close();p.stop()
