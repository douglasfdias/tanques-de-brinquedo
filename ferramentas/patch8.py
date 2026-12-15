p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:110]); s=s.replace(a,b)
# níveis da base
rep("const base={lvl:1,hp:100,parts:[]};",
"""const base={lvl:1,hp:100,parts:[]};
// níveis da base: área de construção, vida extra e o que cada nível libera
const BLV=[null,{r:14},{r:20,c:40,m:3,hp:60,un:'Máquina, Binóculo e Escudo'},{r:25,c:70,m:6,hp:60,un:'Garagem e Retroescavadeira'},{r:30,c:110,m:10,hp:70,un:'Caminhão e torres mais fortes'}],BMAX=BLV.length-1;""")
rep("  {id:'lvl',i:'⬆️',n:'Base nv.2',c:40,m:3,d:'40🧩 + 3🔮'}];","  {id:'lvl',i:'⬆️',n:'Subir a base',c:0,d:'mais área'}];")
rep("pal.innerHTML=PIECES.map(p=>{if(p.id==='lvl'&&base.lvl>=2)return'';const lock=p.lv&&base.lvl<p.lv,poor=pcs<p.c||(p.m&&mbs<p.m);",
    "pal.innerHTML=PIECES.map(p=>{if(p.id==='lvl'){if(base.lvl>=BMAX)return'';const L=BLV[base.lvl+1];return'<button class=\"opt'+(pcs<L.c||mbs<L.m?' lock':'')+'\" data-p=\"lvl\" title=\"Libera: '+L.un+'\"><i>⬆️</i><b>Base nv.'+(base.lvl+1)+'</b><small>'+L.c+' '+PCI+' + '+L.m+' 🔮</small></button>'}const lock=p.lv&&base.lvl<p.lv,poor=pcs<p.c||(p.m&&mbs<p.m);")
rep("(lock?'🔒 base nv.2':","(lock?'🔒 base nv.'+p.lv:")
rep("if(p.lv&&base.lvl<p.lv){toast('Suba a base para o nível 2 primeiro');return}","if(p.lv&&base.lvl<p.lv){toast('Suba a base para o nível '+p.lv+' primeiro');return}")
rep("const t=[{x:B1.x,z:B1.z,r:base.lvl>=2?20:14}];","const t=[{x:B1.x,z:B1.z,r:BLV[base.lvl].r}];")
rep("function levelUp(){if(base.lvl>=2)return;if(pcs<40||mbs<3){toast('Precisa de 40🧩 e 3🔮');return}pcs-=40;mbs-=3;base.lvl=2;upgradeBaseMesh();updRes();drawTerr();\n  banner('BASE NÍVEL 2!','Área maior, Máquina e Binóculo liberados','good');",
    "function levelUp(){if(base.lvl>=BMAX)return;const L=BLV[base.lvl+1];if(pcs<L.c||mbs<L.m){toast('Precisa de '+L.c+' pecinhas e '+L.m+' bolinhas');sfx('err');return}pcs-=L.c;mbs-=L.m;base.lvl++;upgradeBaseMesh(base.lvl);\n  if(BASEO){BASEO.maxhp+=L.hp;BASEO.hp+=L.hp;updBase()}updRes();drawTerr();refreshPal();\n  banner('BASE NÍVEL '+base.lvl+'!','Área maior. Liberado: '+L.un,'good');")
# torres mais fortes no nível 4
rep("else if(o.isTower){let best=null,bd=13;","else if(o.isTower){let best=null,bd=base.lvl>=4?16:13;")
rep("if(o.cd<=0&&Math.abs(d)<.15){o.cd=1.1;","if(o.cd<=0&&Math.abs(d)<.15){o.cd=base.lvl>=4?.85:1.1;")
# visual de cada nível
rep("function upgradeBaseMesh(){const g=base.g;\n","function upgradeBaseMesh(lv){const g=base.g;if(lv===3){baseTower(-5.8,.2,5.2,'#3a7bd5');return}if(lv===4){baseTower(-1.2,-5.8,4.2,'#e8463a');bunting();base.star.visible=true;base.flag.scale.set(1.9,1.9,.12);return}\n")
rep("  base.flag.scale.set(1.5,1.5,.12);base.flag.position.y=7}",
"""  base.flag.scale.set(1.5,1.5,.12);base.flag.position.y=7}
// torre de rolo de papelão: costura em espiral, ameias, janelinhas, telhado de papel e escada de palitos
const tubeTex=()=>ctex('tube',256,256,(c,w,h)=>{c.fillStyle='#c9a26b';c.fillRect(0,0,w,h);speckle(c,w,h,1600,['rgba(120,80,40,.16)','rgba(255,240,210,.2)'],1,2);c.strokeStyle='rgba(110,70,35,.55)';c.lineWidth=3;
  for(let k=-2;k<4;k++){c.beginPath();c.moveTo(0,k*90);c.lineTo(w,k*90+150);c.stroke()}c.strokeStyle='rgba(255,240,210,.35)';c.lineWidth=1.5;for(let k=-2;k<4;k++){c.beginPath();c.moveTo(0,k*90+4);c.lineTo(w,k*90+154);c.stroke()}},true);
function baseTower(lx,lz,h,roof){const g=base.g,t=new THREE.Group();t.position.set(lx,0,lz);g.add(t);const tm=tmat('tube',tubeTex(),{shininess:6});
  mesh(CY(1,1,h,28,1,true),tm,0,h/2,0,t);mesh(CY(.92,.92,.08,24),'#7a5530',0,h-.3,0,t);
  for(let k=0;k<10;k++){const a=k/10*6.283;const b=mesh(BX(.42,.5,.22),tm,Math.cos(a)*.92,h+.22,Math.sin(a)*.92,t);b.rotation.y=-a}
  for(let k=0;k<3;k++){const a=k*2.1+.5,y=1.3+k*1.2;const wn=mesh(BX(.06,.55,.36),'#2a1a0e',Math.cos(a)*1.0,y,Math.sin(a)*1.0,t);wn.rotation.y=-a;const ar=mesh(geo('arch2',()=>new THREE.CylinderGeometry(.18,.18,.06,12,1,false,0,Math.PI)),'#2a1a0e',Math.cos(a)*1.0,y+.27,Math.sin(a)*1.0,t);ar.rotation.set(0,-a,Math.PI/2)}
  const rf=mesh(geo('troof',()=>new THREE.ConeGeometry(1.25,1.8,24)),roof,0,h+1.4,0,t,{shininess:40});mesh(geo('troofb',()=>new THREE.TorusGeometry(1.15,.06,6,24)),'#ffffff',0,h+.55,0,t).rotation.x=Math.PI/2;
  mesh(CY(.04,.04,1.3,6),'#e8cf98',0,h+2.8,0,t);const f=mesh(geo('flag',()=>new THREE.ConeGeometry(.6,1.8,3)),'#ffd23f',.45,h+3.1,0,t);f.rotation.z=-Math.PI/2;f.scale.set(.6,.6,.08);
  const lad=new THREE.Group();lad.position.set(1.15,0,0);lad.rotation.z=.12;t.add(lad);const st=mat('#e8cf98',{shininess:15});for(const s2 of[-.32,.32])mesh(BX(.12,h*.85,.08),st,0,h*.42,s2,lad);for(let y=.4;y<h*.8;y+=.45)mesh(BX(.1,.07,.72),st,0,y,0,lad);
  addObs({x:B1.x+lx,z:B1.z+lz,r:1.15,top:terrH(B1.x,B1.z)+h+2,team:'p',name:'Base'});for(let q=0;q<26;q++)part(B1.x+lx,h,B1.z+lz,BRIGHT[q%6],rnd(-3,3),rnd(2,6),rnd(-3,3),1.1,9)}
// bandeirinhas entre o mastro e as torres
function bunting(){const g=base.g,cols=['#e8463a','#ffd23f','#3a7bd5','#5ccb3a','#ff8ac0'];const line=(a,b)=>{const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),n=9;
  for(let i=1;i<n;i++){const t=i/n,p=A.clone().lerp(B,t);p.y-=Math.sin(t*Math.PI)*.6;const f=mesh(geo('bunt',()=>new THREE.ConeGeometry(.22,.45,3)),cols[i%5],p.x,p.y-.22,p.z,g,{side:THREE.DoubleSide});f.rotation.set(Math.PI,Math.atan2(B.x-A.x,B.z-A.z),0);f.scale.z=.12}
  const cv=new THREE.LineCurve3(A,B);const pts=[];for(let i=0;i<=n;i++){const p=A.clone().lerp(B,i/n);p.y-=Math.sin(i/n*Math.PI)*.6;pts.push(p)}mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),20,.025,4),'#f4f1ea',0,0,0,g)};
  line([-1.8,7,-1.4],[-5.8,7.6,.2]);line([-1.8,7,-1.4],[-1.2,6.6,-5.8])}""")
# estrela dourada no topo do mastro (aparece no nível 4)
rep("mesh(SP(.16),'#ffd23f',-1.8,7.2,-1.4,g);","mesh(SP(.16),'#ffd23f',-1.8,7.2,-1.4,g);{const st=new THREE.Mesh(geo('starx',()=>{const sh=new THREE.Shape();for(let k=0;k<10;k++){const a=k*Math.PI/5+Math.PI/2,r=k%2?.18:.42;sh.lineTo(Math.cos(a)*r,Math.sin(a)*r)}const g2=new THREE.ExtrudeGeometry(sh,{depth:.1,bevelEnabled:true,bevelThickness:.03,bevelSize:.03,bevelSegments:1});g2.translate(0,0,-.05);return g2}),mat('#ffd23f',{shininess:120,specular:0xffffff,emissive:'#5a4400'}));st.position.set(-1.8,7.6,-1.4);st.visible=false;g.add(st);PROT.add(st);base.star=st}")
rep("upgradeBaseMesh();","upgradeBaseMesh(2);",0) if False else None
s=s.replace("base.lvl++;upgradeBaseMesh(base.lvl);","base.lvl++;upgradeBaseMesh(base.lvl);")
open(p,'w').write(s); print('ok')
