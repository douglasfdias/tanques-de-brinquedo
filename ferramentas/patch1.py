import sys
p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt, (n,a[:80])
    s=s.replace(a,b)

# 1) registro de geometrias compartilhadas + descarte
rep("const geo=(k,f)=>GEOS[k]||(GEOS[k]=f());",
    "const SHAREDG=new WeakSet();const geo=(k,f)=>GEOS[k]||(GEOS[k]=(g=>(SHAREDG.add(g),g))(f()));\n"
    "function disposeObj(root){if(!root)return;root.traverse(m=>{if(m.geometry&&!m.isInstancedMesh&&!SHAREDG.has(m.geometry))m.geometry.dispose()})}")

# 2) destroços: uma caixa só, escalada
rep("const m=mesh(BX(flat?s*1.4:s,flat?.04:s,flat?s:s),cols[k%cols.length],x+rnd(-.6,.6),y+rnd(0,1.5),z+rnd(-.6,.6));\n  DEB.push({m,",
    "const m=mesh(BX(1,1,1),cols[k%cols.length],x+rnd(-.6,.6),y+rnd(0,1.5),z+rnd(-.6,.6)),sx=flat?s*1.4:s,sy=flat?.04:s,sz=s;m.scale.set(sx,sy,sz);\n  DEB.push({m,sx,sy,sz,")
rep("d.m.scale.setScalar(k);d.m.position.y-=dt*.15","d.m.scale.set(d.sx*k,d.sy*k,d.sz*k);d.m.position.y-=dt*.15")

# 3) destruir: descarta geometria própria e marca para sair da lista
rep("if(o.g&&!o.keep)scene.remove(o.g);if(o.onDestroy)","if(o.g&&!o.keep){scene.remove(o.g);disposeObj(o.g);o.gone=true}if(o.onDestroy)")
# superfícies destruídas
rep("function destroySurf(s){if(s.dead)return;s.dead=true;NAV.dirty=true;scene.remove(s.g);","function destroySurf(s){if(s.dead)return;s.dead=true;NAV.dirty=true;scene.remove(s.g);disposeObj(s.g);")
# decoração amassada
rep("if(Math.hypot(d.x-x,d.z-z)<r){scene.remove(d.g);DECOR.splice(n,1);","if(Math.hypot(d.x-x,d.z-z)<r){scene.remove(d.g);disposeObj(d.g);DECOR.splice(n,1);")
# linhas de círculo
rep("function setRing(p){if(p.ring){scene.remove(p.ring)}","function dropLine(l){scene.remove(l);l.geometry.dispose();l.material.dispose()}\nfunction setRing(p){if(p.ring){dropLine(p.ring)}")
rep("function drawTerr(){terrLines.forEach(l=>scene.remove(l));","function drawTerr(){terrLines.forEach(dropLine);")

# 4) bolinhas: materiais de vidro e brilho compartilhados
rep("mesh(SP(.4,20,14),new THREE.MeshPhongMaterial({color:'#ffffff',transparent:true,opacity:.18,shininess:200,specular:0xffffff}),0,0,0,g);const hl=new THREE.Sprite(new THREE.SpriteMaterial({map:SOFT,color:'#7fe8ff',transparent:true,opacity:.55,depthWrite:false,blending:THREE.AdditiveBlending}));",
    "mesh(SP(.4,20,14),MATS.mglass||(MATS.mglass=new THREE.MeshPhongMaterial({color:'#ffffff',transparent:true,opacity:.18,shininess:200,specular:0xffffff})),0,0,0,g);const hl=new THREE.Sprite(MATS.mglow||(MATS.mglow=new THREE.SpriteMaterial({map:SOFT,color:'#7fe8ff',transparent:true,opacity:.55,depthWrite:false,blending:THREE.AdditiveBlending})));")
# pecinhas coletadas: descarta geometria juntada (pegas pelo tanque, aspirador e formigas)
rep("if(d<1.1&&Math.abs(p.base-tank.y)<2.5){p.got=true;scene.remove(p.g);","if(d<1.1&&Math.abs(p.base-tank.y)<2.5){p.got=true;scene.remove(p.g);disposeObj(p.g);")
rep("if(Math.hypot(p.x-o.x,p.z-o.z)<2.4&&Math.abs(p.base-gy)<2.5){p.got=true;scene.remove(p.g);","if(Math.hypot(p.x-o.x,p.z-o.z)<2.4&&Math.abs(p.base-gy)<2.5){p.got=true;scene.remove(p.g);disposeObj(p.g);")
rep("if(hd<1.6){q.got=true;scene.remove(q.g);","if(hd<1.6){q.got=true;scene.remove(q.g);disposeObj(q.g);")

# 5) caminhos: reaproveita a fila (antes criava 600 KB por caminho) e limita o cache
rep("function field(key,tx,tz,sr){if(NAV.fields[key])return NAV.fields[key];const F=new Float32Array(W*D).fill(1e9),B=NAV.blocked,G=NAV.gy;\n  const HK=new Int32Array(W*D*4),HV=new Float32Array(W*D*4);let hn=0;",
    "const HK=new Int32Array(W*D*4),HV=new Float32Array(W*D*4);\nfunction field(key,tx,tz,sr){if(NAV.fields[key])return NAV.fields[key];{const ks=Object.keys(NAV.fields);if(ks.length>=40)for(let i=0;i<10;i++)delete NAV.fields[ks[i]]}const F=new Float32Array(W*D).fill(1e9),B=NAV.blocked,G=NAV.gy;\n  let hn=0;")

open(p,'w').write(s); print('ok')
