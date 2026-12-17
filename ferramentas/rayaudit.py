import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
# Compara a forma de colisão de cada obstáculo com a malha que aparece na tela, com raios horizontais.
# stick = quanto a malha passa para fora da forma (o tanque entra visualmente no objeto)
# gap   = quanto a forma passa para fora da malha (parede invisível)
p,b,pg,errs=start(sys.argv[1],render_every=1000)
pg.wait_for_timeout(800)
res=pg.evaluate("""()=>{const d=__dbg,S=d.scene,skip=new Set();
 const addSk=o=>o&&o.traverse(c=>skip.add(c));addSk(d.tank.g);(d.TCH||[]).forEach(addSk);addSk(d.water);
 Object.values(d.VEH||{}).forEach(v=>v&&v.mdl&&addSk(v.mdl.g));
 const meshes=[];S.updateMatrixWorld(true);
 S.traverse(m=>{if(skip.has(m)||!m.visible)return;if(!(m.isMesh))return;if(m.isInstancedMesh&&m.count>150)return;
   const mt=Array.isArray(m.material)?m.material[0]:m.material;if(mt&&mt.transparent&&mt.opacity<.6)return;if(mt&&mt.depthWrite===false)return;
   const bb=new THREE.Box3().setFromObject(m);if(bb.isEmpty())return;const sz=bb.getSize(new THREE.Vector3());if(sz.x>60||sz.z>60)return;meshes.push({m,bb})});
 const rc=new THREE.Raycaster(),V=THREE.Vector3,out=[];
 for(const o of d.OBS){if(o.dead||o.tank||o.x<0||o.z<0)continue;const R=o.ext+4;
  const cand=meshes.filter(q=>q.bb.max.x>o.x-o.ext-1&&q.bb.min.x<o.x+o.ext+1&&q.bb.max.z>o.z-o.ext-1&&q.bb.min.z<o.z+o.ext+1).map(q=>q.m);
  let stick=0,gap=0,sa=0,ga=0,miss=0,N=32;
  for(let k=0;k<N;k++){const a=k/N*6.2832,dx=-Math.cos(a),dz=-Math.sin(a),ox=o.x-dx*R,oz=o.z-dz*R;
   // fronteira da forma
   let lo=0,hi=R*2,hit=false;for(let t=0;t<=R*2;t+=.05){if(d.obsHit(o,ox+dx*t,oz+dz*t,0)){hi=t;hit=true;break}lo=t}
   if(!hit)continue;for(let it=0;it<12;it++){const m=(lo+hi)/2;if(d.obsHit(o,ox+dx*m,oz+dz*m,0))hi=m;else lo=m}const cd=hi;
   const bx=ox+dx*cd,bz=oz+dz*cd,gy=d.terrH(bx,bz);let md=1e9;
   for(const h of[.12,.45,.9,1.3]){rc.set(new V(ox,gy+h,oz),new V(dx,0,dz));rc.far=R*2;const I=rc.intersectObjects(cand,false);for(const it of I){const px=it.point.x,pz=it.point.z;if(Math.hypot(px-o.x,pz-o.z)>o.ext+1.5)continue;if(d.OBS.some(q=>q!==o&&!q.dead&&Math.abs(q.x-px)<q.ext+.2&&Math.abs(q.z-pz)<q.ext+.2&&d.obsHit(q,px,pz,.15)))continue;if(it.distance<md)md=it.distance;break}}
   if(md>1e8){miss++;continue}
   if(cd-md>stick){stick=cd-md;sa=a}if(md-cd>gap){gap=md-cd;ga=a}}
  out.push({n:o.name||'?',x:+o.x.toFixed(1),z:+o.z.toFixed(1),shape:o.cap?'cap':o.c?'circ':'box',stick:+stick.toFixed(2),gap:+gap.toFixed(2),miss,sa:+sa.toFixed(2),ga:+ga.toFixed(2)})}
 return out}""")
bad=[r for r in res if r['stick']>.25 or r['gap']>.35 or r['miss']>4]
by={}
for r in bad:
  k=r['n'];by.setdefault(k,[]).append(r)
print('obstáculos:',len(res),' com problema:',len(bad))
for k,v in sorted(by.items(),key=lambda kv:-max(max(x['stick'],x['gap']) for x in kv[1])):
  w=max(v,key=lambda x:max(x['stick'],x['gap']))
  print(f"{k:22s} n={len(v):3d} pior: stick={w['stick']} gap={w['gap']} miss={w['miss']} {w['shape']} em ({w['x']},{w['z']})")
json.dump(res,open('/home/claude/work/rayaudit.json','w'),ensure_ascii=False)
print('erros',errs[:3]);b.close();p.stop()
