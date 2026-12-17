import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
# Coloca o tanque em 120 lugares com relevo (morros, crateras, bordas de livro) e mede, depois de assentar,
# quanto a parte de baixo do casco entra na terra (dig) e quanto o tanque fica no ar (float = menor folga).
p,b,pg,errs=start(sys.argv[1],render_every=1000)
pg.wait_for_timeout(800)
res=pg.evaluate("""()=>new Promise(res=>{const d=__dbg,t=d.tank;let seed=11;const rr=()=>(seed=(seed*16807)%2147483647)/2147483647;
 const pts=[];let tries=0;while(pts.length<140&&tries<20000){tries++;const x=6+rr()*(d.W-12),z=6+rr()*(d.D-12);
   const g=[d.terrH(x-1.3,z),d.terrH(x+1.3,z),d.terrH(x,z-1.3),d.terrH(x,z+1.3),d.terrH(x,z)];const sp=Math.max(...g)-Math.min(...g);if(sp<.35||Math.min(...g)<-.3)continue;
   if(d.OBS.some(q=>!q.dead&&d.obsHit(q,x,z,2)))continue;pts.push([x,z,rr()*6.28])}
 // crateras feitas na hora também
 for(let k=0;k<20;k++){const x=20+rr()*(d.W-40),z=20+rr()*(d.D-40);if(d.OBS.some(q=>!q.dead&&d.obsHit(q,x,z,3)))continue;d.crater(x,z,1.8,.24);d.crater(x+.8,z,1.8,.24);pts.push([x+.9,z,rr()*6.28])}
 let i=0,f=0;const dig=[],flo=[];window.__simOn=true;
 function meas(){t.g.updateMatrixWorld(true);const M=t.tilt.matrixWorld,V=new THREE.Vector3();let mx=-9,mn=9;
   for(const[u,v]of[[1.38,1.1],[1.38,-1.1],[-1.38,1.1],[-1.38,-1.1],[0,1.1],[0,-1.1],[1.38,0],[-1.38,0],[0,0],[.7,.55],[-.7,-.55],[.7,-.55],[-.7,.55]]){V.set(u/1.15,.02,v/1.15).applyMatrix4(M);const gy=Math.max(d.ground(V.x,V.z).y,-.45);const gap=V.y-gy;if(-gap>mx)mx=-gap;if(gap<mn)mn=gap}
   return[mx,mn]}
 function step(){if(i>=pts.length){dig.sort((a,b)=>b-a);flo.sort((a,b)=>b-a);res({n:pts.length,dig:dig.slice(0,8),flo:flo.slice(0,8),digAvg:dig.reduce((a,b)=>a+b,0)/dig.length,floAvg:flo.reduce((a,b)=>a+b,0)/flo.length,dig15:dig.filter(x=>x>.15).length,flo15:flo.filter(x=>x>.15).length});return}
  const[x,z,h]=pts[i];if(f===0){t.x=x;t.z=z;t.vx=t.vz=0;t.head=h;t.y=d.ground(x,z).y}
  f++;if(f>45){const[m1,m2]=meas();dig.push(+Math.max(0,m1).toFixed(3));flo.push(+Math.max(0,m2).toFixed(3));i++;f=0}setTimeout(step,0)}step()})""")
print('lugares',res['n'])
print('entra na terra: média %.3f, pior'%res['digAvg'],res['dig'],' casos >0,15:',res['dig15'])
print('no ar (menor folga): média %.3f, pior'%res['floAvg'],res['flo'],' casos >0,15:',res['flo15'])
print('erros',errs[:3]);b.close();p.stop()
