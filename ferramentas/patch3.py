p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:100]); s=s.replace(a,b)

# ---------- formas de colisão: círculo, caixa girada, cápsula ----------
rep("function obsHit(o,x,z,rad){if(o.dead)return false;if(o.c)return(x-o.x)**2+(z-o.z)**2<(o.r+rad)**2;const dx=Math.max(Math.abs(x-o.x)-o.hw,0),dz=Math.max(Math.abs(z-o.z)-o.hd,0);return dx*dx+dz*dz<rad*rad}\nfunction addObs(o){o.c=o.r!=null;OBS.push(o);return o}",
"""/* forma de colisão de cada objeto: círculo (r), caixa que pode girar (hw, hd, rot) ou cápsula (cap:[ax,az,bx,bz], r) */
const _cp={x:0,z:0,r:0,in:false},_pp={nx:0,nz:0,ov:0};
function obsCore(o,x,z){_cp.in=false;
  if(o.cap){const a=o.cap,dx=a[2]-a[0],dz=a[3]-a[1];let t=((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz||1);t=t<0?0:t>1?1:t;_cp.x=a[0]+dx*t;_cp.z=a[1]+dz*t;_cp.r=o.r;return _cp}
  if(o.c){_cp.x=o.x;_cp.z=o.z;_cp.r=o.r;return _cp}
  const c=o.rc,sn=o.rs,ex=x-o.x,ez=z-o.z,lx=ex*c+ez*sn,lz=-ex*sn+ez*c;let qx=lx<-o.hw?-o.hw:lx>o.hw?o.hw:lx,qz=lz<-o.hd?-o.hd:lz>o.hd?o.hd:lz;
  if(qx===lx&&qz===lz){_cp.in=true;if(o.hw-Math.abs(lx)<o.hd-Math.abs(lz))qx=lx<0?-o.hw:o.hw;else qz=lz<0?-o.hd:o.hd}
  _cp.x=o.x+qx*c-qz*sn;_cp.z=o.z+qx*sn+qz*c;_cp.r=0;return _cp}
function obsHit(o,x,z,rad){if(o.dead)return false;const p=obsCore(o,x,z);if(p.in)return true;const dx=x-p.x,dz=z-p.z,m=p.r+rad;return dx*dx+dz*dz<m*m}
// quanto e para onde empurrar um círculo (x,z,rad) para fora do objeto; null se não encosta
function obsPush(o,x,z,rad){const p=obsCore(o,x,z);let dx=x-p.x,dz=z-p.z,d=Math.hypot(dx,dz);
  if(p.in){if(d<1e-4){dx=1;dz=0;d=1}_pp.nx=-dx/d;_pp.nz=-dz/d;_pp.ov=d+rad;return _pp}
  const m=p.r+rad;if(d>=m)return null;if(d<1e-4){dx=x-o.x;dz=z-o.z;d=Math.hypot(dx,dz);if(d<1e-4){dx=1;dz=0;d=1}_pp.nx=dx/d;_pp.nz=dz/d;_pp.ov=m;return _pp}
  _pp.nx=dx/d;_pp.nz=dz/d;_pp.ov=m-d;return _pp}
function addObs(o){if(o.cap){const a=o.cap;o.c=false;o.x=(a[0]+a[2])/2;o.z=(a[1]+a[3])/2;o.ext=Math.hypot(a[2]-a[0],a[3]-a[1])/2+o.r}
  else{o.c=o.r!=null;if(!o.c){o.rot=o.rot||0;o.rc=Math.cos(o.rot);o.rs=Math.sin(o.rot);o.ext=Math.hypot(o.hw,o.hd)}else o.ext=o.r}
  OBS.push(o);return o}
// cápsula entre dois pontos do chão
const capObs=(ax,az,bx,bz,r,extra)=>addObs(Object.assign({cap:[ax,az,bx,bz],r},extra))""")

# ---------- árvore: tronco com a base alargada e raízes que seguem o desenho ----------
rep("tg.computeVertexNormals();mesh(tg,bark,0,0,0)}for(let s=1;s<6;s+=2){const r=12+s*3.4,rx=tx+Math.cos(a)*r,rz=tz+Math.sin(a)*r;if(rx<W&&rz>0)addObs({x:rx,z:rz,r:1.9,top:ty+2.8,name:'Raiz'})}}",
    "tg.computeVertexNormals();mesh(tg,bark,0,0,0);\n"
    "      // colisão: cápsulas encadeadas pela mesma curva da raiz, afinando como o desenho; a ponta rente ao chão dá para passar por cima\n"
    "      const A=new THREE.Vector3(),B=new THREE.Vector3();for(let j=0;j<24;j+=2){cv.getPointAt(j/24,A);cv.getPointAt((j+2)/24,B);const f=1-(j+1)/24*.8,rr=2.4*f,mx=(A.x+B.x)/2,mz=(A.z+B.z)/2;\n"
    "        if(mx>W+1||mz<-1)continue;const top=(A.y+B.y)/2+rr*.7;if(top-terrH(clamp(mx,0,W),clamp(mz,0,D))<.45)continue;capObs(A.x,A.z,B.x,B.z,rr,{top,name:'Raiz'})}}}")
rep("addObs({x:tx,z:tz,r:13.5,top:ty+180,name:'Árvore'});","addObs({x:tx,z:tz,r:15.6,top:ty+180,name:'Árvore'});")

# ---------- tênis: uma cápsula no comprimento do sapato ----------
rep("addObs({x:x+Math.cos(rot)*2,z:z-Math.sin(rot)*2,r:1.8,top:y+3,name:'Tênis'});addObs({x:x-Math.cos(rot)*1.6,z:z+Math.sin(rot)*1.6,r:1.9,top:y+3.4,name:'Tênis'});",
    "{const c=Math.cos(rot),sn=Math.sin(rot);capObs(x-c*2.55,z+sn*2.55,x+c*2.55,z-sn*2.55,1.5,{top:y+3.3,name:'Tênis'})}")

# ---------- mangueira enrolada: cápsulas pela mangueira inteira (antes o rabo tinha buracos) ----------
rep("  for(let i=0;i<cv.points.length;i+=1){const v=cv.points[i];addObs({x:v.x,z:v.z,r:.7,top:v.y+.6,hp:999,team:'n',name:'Mangueira',onHit:o=>{",
    "  const HP=cv.getSpacedPoints(Math.ceil(cv.getLength()/1.4));for(let i=0;i<HP.length-1;i++){const v=HP[i],v2=HP[i+1];capObs(v.x,v.z,v2.x,v2.z,.6,{top:Math.max(v.y,v2.y)+.55,hp:999,team:'n',name:'Mangueira',onHit:o=>{")

# ---------- carrinho: caixa girada no tamanho do carro ----------
rep("addObs({x:x+Math.cos(.9)*1.4,z:z-Math.sin(.9)*1.4,r:1.8,top:y+3,hp:10,","addObs({x,z,hw:2.75,hd:1.95,rot:-.9,top:y+3,hp:10,")
rep("o.g.rotation.z=Math.PI;o.g.position.y+=3.4}});addObs({x:x-Math.cos(.9)*1.4,z:z+Math.sin(.9)*1.4,r:1.8,top:y+3,name:'Carrinho'})}",
    "o.g.rotation.z=Math.PI;o.g.position.y+=3.4;o.dead=false;o.hp=0;o.top=terrH(o.x,o.z)+3.6}})}")

# ---------- regador: o bico também bate ----------
rep("addObs({x,z,r:2.5,top:y+5,hp:8,team:'n',g,keep:true,debris:['#2fbf73','#ffffff'],dsize:.5,reward:{pc:3},name:'Regador',onDestroy:o=>{",
    "const spout=capObs(x+Math.cos(.4)*2.3,z-Math.sin(.4)*2.3,x+Math.cos(.4)*3.5,z-Math.sin(.4)*3.5,.45,{top:y+2.2,name:'Regador'});\n"
    "  addObs({x,z,r:2.5,top:y+5,hp:8,team:'n',g,keep:true,debris:['#2fbf73','#ffffff'],dsize:.5,reward:{pc:3},name:'Regador',onDestroy:o=>{spout.dead=true;")

# ---------- calha: o bloco de concreto embaixo do cano ----------
rep("mesh(BX(2.4,.4,3.6),cm,140,.9+.4,2.8);","mesh(BX(2.4,.4,3.6),cm,140,.9+.4,2.8);addObs({x:140,z:2,hw:1.3,hd:2.2,top:2.1,name:'Calha'});")

# ---------- balanço de pneu ----------
rep("const tire=new THREE.Group();tire.position.set(sx,4.6,sz);scene.add(tire);",
    "const tire=new THREE.Group();tire.position.set(sx,4.6,sz);scene.add(tire);capObs(sx-2.3,sz,sx+2.3,sz,1,{top:terrH(sx,sz)+5.6,name:'Balanço'});")

# ---------- cogumelos: amassam quando o tanque passa, como as flores ----------
rep("const m=new THREE.Group();m.position.set(x,y,z);m.scale.setScalar(s);scene.add(m);",
    "const m=new THREE.Group();m.position.set(x,y,z);m.scale.setScalar(s);scene.add(m);DECOR.push({g:m,x,z});")

# ---------- formigueiro: é um morrinho sólido (as formigas entram nele) ----------
rep("{const hx=118,hz=84,hy=terrH(hx,hz);","{const hx=118,hz=84,hy=terrH(hx,hz);addObs({x:hx,z:hz,r:2.5,top:hy+1.6,name:'Formigueiro',noAnt:true});")
rep("function antWalk(x,z){const g=ground(x,z);if(g.k<0&&terrH(x,z)<-.18)return false;for(const o of OBS){if(o.dead||o.mobile||",
    "function antWalk(x,z){const g=ground(x,z);if(g.k<0&&terrH(x,z)<-.18)return false;for(const o of OBS){if(o.dead||o.mobile||o.noAnt||")
rep("const blk=OBS.some(o=>!o.dead&&!o.mobile&&Math.abs(o.x-nx)<6","const blk=OBS.some(o=>!o.dead&&!o.mobile&&!o.noAnt&&Math.abs(o.x-nx)<6")

# ---------- usos que pressupunham círculo ou caixa reta ----------
rep("for(const o of OBS){if(o.dead||o.mobile)continue;const r=(o.c?o.r:Math.max(o.hw,o.hd))+.8;","for(const o of OBS){if(o.dead||o.mobile)continue;const r=o.ext+.8;")
rep("const d=Math.hypot(q.x-o.x,q.z-o.z)-(q.c?q.r:Math.max(q.hw,q.hd));","const d=Math.hypot(q.x-o.x,q.z-o.z)-q.ext;")
rep("OBS.forEach(o=>{if(o.mobile||o.dead)return;const s=o.c?o.r:Math.max(o.hw,o.hd),h=o.top-terrH(clamp(o.x,0,W),clamp(o.z,0,D));if(h<.3)return;dark(o.x,o.z,o.c?o.r*.8:o.hw,o.c?0:o.hd,o.c,",
    "OBS.forEach(o=>{if(o.mobile||o.dead)return;const s=o.ext,h=o.top-terrH(clamp(o.x,0,W),clamp(o.z,0,D));if(h<.3)return;const circ=o.c||o.cap||o.rot;dark(o.x,o.z,circ?(o.c?o.r:o.ext*.7)*.8:o.hw,circ?0:o.hd,circ,")
rep("scorch(o.x,o.z,(o.r||Math.max(o.hw||1,o.hd||1))+.8)","scorch(o.x,o.z,Math.min(o.ext||1,4)+.8)")

# ---------- bolas: batem em qualquer forma ----------
rep("for(const q of OBS){if(q===o||q.dead||!q.c||Math.abs(q.x-nx)>8||Math.abs(q.z-nz)>8)continue;const dx=nx-q.x,dz=nz-q.z,d=Math.hypot(dx,dz),m=q.r+o.r;if(d<m&&d>.01){nx=q.x+dx/d*m;nz=q.z+dz/d*m;const vn=(o.vx*dx+o.vz*dz)/d;if(vn<0){o.vx-=1.5*vn*dx/d;o.vz-=1.5*vn*dz/d}if(q.ball){q.vx-=vn*dx/d*.5;q.vz-=vn*dz/d*.5}}}",
    "for(const q of OBS){if(q===o||q.dead||Math.abs(q.x-nx)>q.ext+o.r+1||Math.abs(q.z-nz)>q.ext+o.r+1)continue;const P=obsPush(q,nx,nz,o.r);if(!P)continue;const ux=P.nx,uz=P.nz;nx+=ux*P.ov;nz+=uz*P.ov;const vn=o.vx*ux+o.vz*uz;if(vn<0){o.vx-=1.5*vn*ux;o.vz-=1.5*vn*uz}if(q.ball){q.vx-=vn*ux*.5;q.vz-=vn*uz*.5}}")

# ---------- tanque do jogador: dois círculos (frente e trás) no tamanho do casco ----------
rep("""function pushOut(){for(const o of OBS){if(o.dead||Math.abs(o.x-tank.x)>9||Math.abs(o.z-tank.z)>9)continue;
  if(o.c){const dx=tank.x-o.x,dz=tank.z-o.z,d=Math.hypot(dx,dz),m=o.r+.8;if(d<m){if(d<.01){tank.x+=m;continue}const nx=dx/d,nz=dz/d,ov=m-d;
    if(o.ball){const k=1.6/o.br;o.vx-=nx*ov*14*k;o.vz-=nz*ov*14*k;o.x-=nx*ov*.6;o.z-=nz*ov*.6;tank.x+=nx*ov*.4;tank.z+=nz*ov*.4}else{tank.x=o.x+nx*m;tank.z=o.z+nz*m}}}
  else{const cx=clamp(tank.x,o.x-o.hw,o.x+o.hw),cz=clamp(tank.z,o.z-o.hd,o.z+o.hd),dx=tank.x-cx,dz=tank.z-cz,d=Math.hypot(dx,dz);if(d<.8){if(d<.01){tank.x=o.x+(tank.x>=o.x?1:-1)*(o.hw+.81);continue}tank.x=cx+dx/d*.8;tank.z=cz+dz/d*.8}}}
  tank.x=clamp(tank.x,1.5,W-1.5);tank.z=clamp(tank.z,1.5,D-1.5)}""",
"""// o casco do tanque (2,45 × 1,8) é coberto por dois círculos, um na frente e outro atrás
const HULL_R=.9,HULL_H=.36;
function hullPush(u,o,self){let mv=0;for(let it=0;it<2;it++){const fx=Math.cos(u.head)*HULL_H,fz=-Math.sin(u.head)*HULL_H;let worst=null,wo=0;
    for(const sg of[1,-1]){const P=obsPush(o,u.x+fx*sg,u.z+fz*sg,HULL_R);if(P&&P.ov>wo){wo=P.ov;worst={nx:P.nx,nz:P.nz,ov:P.ov}}}
    if(!worst)break;u.x+=worst.nx*worst.ov*self;u.z+=worst.nz*worst.ov*self;mv+=worst.ov;if(self<1)return worst}return mv?{mv}:null}
function pushOut(){for(const o of OBS){if(o.dead||Math.abs(o.x-tank.x)>o.ext+2.5||Math.abs(o.z-tank.z)>o.ext+2.5)continue;
  if(o.ball){const P=obsPush(o,tank.x,tank.z,1.1);if(P){const k=1.6/o.br,ov=P.ov;o.vx-=P.nx*ov*14*k;o.vz-=P.nz*ov*14*k;o.x-=P.nx*ov*.6;o.z-=P.nz*ov*.6;tank.x+=P.nx*ov*.4;tank.z+=P.nz*ov*.4}continue}
  if(o.tank){const P=obsPush(o,tank.x,tank.z,1);if(P){const ov=P.ov;tank.x+=P.nx*ov*.3;tank.z+=P.nz*ov*.3;o.x-=P.nx*ov*.7;o.z-=P.nz*ov*.7}continue}
  hullPush(tank,o,1)}
  tank.x=clamp(tank.x,1.5,W-1.5);tank.z=clamp(tank.z,1.5,D-1.5)}""")

# ---------- ajudantes e inimigos: mesmas formas, e o tanque do jogador agora é obstáculo para eles ----------
rep("""  for(const q of OBS){if(q===o||q.dead||Math.abs(q.x-o.x)>8||Math.abs(q.z-o.z)>8)continue;
    if(q.c){const ex=o.x-q.x,ez=o.z-q.z,d=Math.hypot(ex,ez),m=q.r+o.r;if(d<m&&d>.01){const k=q.tank?.5:1;o.x+=ex/d*(m-d)*k;o.z+=ez/d*(m-d)*k;if(q.tank){q.x-=ex/d*(m-d)*.5;q.z-=ez/d*(m-d)*.5}}}
    else{const cx=clamp(o.x,q.x-q.hw,q.x+q.hw),cz=clamp(o.z,q.z-q.hd,q.z+q.hd),ex=o.x-cx,ez=o.z-cz,d=Math.hypot(ex,ez);if(d<o.r&&d>.01){o.x=cx+ex/d*o.r;o.z=cz+ez/d*o.r}}}""",
"""  for(const q of OBS){if(q===o||q.dead||Math.abs(q.x-o.x)>q.ext+2.5||Math.abs(q.z-o.z)>q.ext+2.5)continue;
    if(q.tank){const P=obsPush(q,o.x,o.z,o.r);if(P){o.x+=P.nx*P.ov*.5;o.z+=P.nz*P.ov*.5;q.x-=P.nx*P.ov*.5;q.z-=P.nz*P.ov*.5}continue}
    if(q.ball){const P=obsPush(q,o.x,o.z,o.r);if(P){q.vx-=P.nx*P.ov*6;q.vz-=P.nz*P.ov*6;o.x+=P.nx*P.ov*.5;o.z+=P.nz*P.ov*.5}continue}
    hullPush(o,q,1)}
  if(PL.dead<=0&&tank.g.visible){const dx=o.x-tank.x,dz=o.z-tank.z,d=Math.hypot(dx,dz),m=o.r+1;if(d<m){const nx=d>.01?dx/d:1,nz=d>.01?dz/d:0;o.x+=nx*(m-d);o.z+=nz*(m-d);const vn=o.vx*nx+o.vz*nz;if(vn<0){o.vx-=vn*nx;o.vz-=vn*nz}}}""")
open(p,'w').write(s); print('ok')
