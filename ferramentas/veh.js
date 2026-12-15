/* ================= GARAGEM, RETROESCAVADEIRA E CAMINHÃO ================= */
// rodas de brinquedo: pneu com cravos, aro amarelo e parafusos
const tireTex=()=>ctex('tire',64,32,(c,w,h)=>{c.fillStyle='#24262c';c.fillRect(0,0,w,h);c.fillStyle='#3a3d45';for(let x=0;x<w;x+=8){c.fillRect(x,0,4,h*.4);c.fillRect(x+4,h*.6,4,h*.4)}},true);
function wheel(p,x,y,z,r,w,rim){const t=mesh(CY(r,r,w,18),tmat('tire',tireTex(),{shininess:12}),x,y,z,p);t.rotation.x=Math.PI/2;const s=z<0?-1:1;
  const rm=mesh(CY(r*.55,r*.55,w+.02,14),rim,x,y,z,p,{shininess:90});rm.rotation.x=Math.PI/2;const hb=mesh(CY(r*.2,r*.2,w+.06,8),'#c9cdd9',x,y,z,p,{shininess:120});hb.rotation.x=Math.PI/2;
  for(let k=0;k<5;k++){const a=k/5*6.283,b=mesh(SP(.04,6,4),'#c9cdd9',x+Math.cos(a)*r*.38,y+Math.sin(a)*r*.38,z+s*(w/2+.02),p)}}
function glassM(){return MATS.vglass||(MATS.vglass=new THREE.MeshPhongMaterial({color:'#9fd6ff',transparent:true,opacity:.55,shininess:160,specular:0xffffff}))}
function makeDigger(){const g=new THREE.Group(),tilt=new THREE.Group(),tg=new THREE.Group();g.add(tilt);const Y='#ffc72c',DK='#d99a10',BK='#2a2d38';
  // chassi, capô com grade e escapamento
  mesh(rbox(2.1,.45,1.25,.12),Y,-.05,.78,0,tilt,{shininess:70,specular:0x555555});mesh(rbox(.95,.5,1.05,.12),Y,.6,1.22,0,tilt,{shininess:70});
  for(let k=0;k<4;k++)mesh(BX(.04,.06,.8),BK,1.08,1.05+k*.1,0,tilt);mesh(CY(.06,.07,.7,10),'#4a4d55',.75,1.75,.32,tilt,{shininess:90});mesh(CY(.09,.06,.08,10),'#4a4d55',.75,2.12,.32,tilt);
  for(const s of[-1,1])mesh(SP(.09,10,8),'#fff6a0',1.1,1.3,.36*s,tilt,{emissive:'#776600'});
  // cabine com colunas, teto, vidros, banco e volante
  for(const[x,z]of[[-.75,-.5],[-.75,.5],[.05,-.5],[.05,.5]])mesh(BX(.08,.95,.08),BK,x,1.5,z,tilt);mesh(rbox(1.05,.12,1.18,.05),Y,-.35,2.02,0,tilt,{shininess:70});
  mesh(BX(.02,.75,.92),glassM(),.06,1.48,0,tilt);for(const s of[-1,1])mesh(BX(.75,.75,.02),glassM(),-.35,1.48,.52*s,tilt);
  mesh(BX(.35,.12,.4),'#3a3d45',-.45,1.1,0,tilt);mesh(BX(.1,.38,.4),'#3a3d45',-.6,1.3,0,tilt);const sw=mesh(geo('swh',()=>new THREE.TorusGeometry(.13,.025,6,14)),BK,-.12,1.32,0,tilt);sw.rotation.y=Math.PI/2;sw.rotation.x=.5;
  mesh(SP(.07,8,6),'#ff7a1a',-.35,2.12,0,tilt,{emissive:'#a03000'});
  // rodas: grandes atrás, pequenas na frente, com para-lamas
  for(const s of[-1,1]){wheel(tilt,-.62,.48,.72*s,.48,.36,Y);wheel(tilt,.72,.36,.66*s,.36,.3,Y);mesh(rbox(.9,.08,.4,.03),DK,-.62,.98,.72*s,tilt);mesh(rbox(.7,.07,.34,.03),DK,.72,.75,.66*s,tilt)}
  // pá da frente (encosta e empurra)
  for(const s of[-1,1]){const a=mesh(BX(.9,.1,.1),DK,1.2,.82,.55*s,tilt);a.rotation.z=-.35}
  const sc=new THREE.Group();sc.position.set(1.65,.5,0);tilt.add(sc);mesh(BX(.1,.5,1.55),'#b8bcc6',0,.1,0,sc,{shininess:90});mesh(BX(.4,.08,1.55),'#b8bcc6',.18,-.14,0,sc,{shininess:90});for(const s of[-1,1])mesh(BX(.4,.45,.06),'#b8bcc6',.18,.08,.76*s,sc);
  for(let k=-3;k<=3;k++)mesh(geo('tooth',()=>new THREE.ConeGeometry(.05,.16,4)),'#e8ecf4',.42,-.15,k*.22,sc).rotation.z=-Math.PI/2;
  // braço de trás (gira para onde você mira) com balde e terra dentro
  tg.position.set(-1.05,1.05,0);tilt.add(tg);mesh(CY(.28,.32,.25,14),DK,0,0,0,tg);const arm=new THREE.Group();arm.position.y=.15;tg.add(arm);
  const b1=mesh(BX(1.5,.2,.22),Y,.62,.42,0,arm,{shininess:70});b1.rotation.z=.6;const knee=new THREE.Group();knee.position.set(1.22,.86,0);arm.add(knee);mesh(CY(.1,.1,.3,10),BK,0,0,0,knee).rotation.x=Math.PI/2;
  const b2=mesh(BX(1.25,.17,.18),Y,.5,-.35,0,knee,{shininess:70});b2.rotation.z=-.62;const bk=new THREE.Group();bk.position.set(1.0,-.72,0);knee.add(bk);
  mesh(lathe('dbuck',[[0,0],[.3,.02],[.34,.28],[.3,.36]],12),'#b8bcc6',0,0,0,bk,{side:THREE.DoubleSide,shininess:90});for(let k=-1;k<=1;k++)mesh(geo('tooth',()=>new THREE.ConeGeometry(.05,.16,4)),'#e8ecf4',k*.16,-.06,.28,bk).rotation.x=Math.PI/2;
  const dirt=mesh(SP(.28,12,8),tmat('dsoil',soilTex(),{shininess:2}),0,.28,0,bk);dirt.scale.set(1,.55,1);dirt.visible=false;
  const hyd=mesh(CY(.05,.05,.8,8),'#c9cdd9',.4,.25,.15,arm,{shininess:120});hyd.rotation.z=1.1;
  scene.add(g);PROT.add(tg);mergeGroup(tilt);PROT.delete(tg);PROT.add(arm);mergeGroup(tg);PROT.add(tg);PROT.add(tilt);g.visible=false;return{g,tilt,tg,arm,knee,dirt}}
function makeTruck(){const g=new THREE.Group(),tilt=new THREE.Group(),tg=new THREE.Group();g.add(tilt);tilt.add(tg);const R='#e8463a',BK='#2a2d38',O='#ff9a3d';
  mesh(rbox(3.2,.3,1.2,.08),BK,0,.62,0,tilt);mesh(rbox(1.0,1.0,1.35,.16),R,1.15,1.22,0,tilt,{shininess:80,specular:0x555555});mesh(BX(.02,.45,1.1),glassM(),1.66,1.4,0,tilt);for(const s of[-1,1])mesh(BX(.55,.4,.02),glassM(),1.15,1.42,.68*s,tilt);
  mesh(rbox(.5,.45,1.3,.1),R,1.75,.95,0,tilt,{shininess:80});for(let k=0;k<3;k++)mesh(BX(.03,.05,.9),'#c9cdd9',2.01,.85+k*.12,0,tilt);for(const s of[-1,1])mesh(SP(.1,10,8),'#fff6a0',2.0,1.05,.45*s,tilt,{emissive:'#776600'});
  mesh(CY(.05,.05,.9,8),'#c9cdd9',.6,1.6,-.6,tilt);mesh(BX(.5,.08,.2),'#ffd23f',1.15,1.78,0,tilt,{emissive:'#7a5a00'});
  for(const s of[-1,1]){wheel(tilt,1.15,.4,.68*s,.4,.3,'#ffd23f');wheel(tilt,-.55,.4,.68*s,.4,.3,'#ffd23f');wheel(tilt,-1.25,.4,.68*s,.4,.3,'#ffd23f')}
  // caçamba basculante (gira para despejar) com terra
  const bed=new THREE.Group();bed.position.set(-1.6,.85,0);tilt.add(bed);const bm=mat(O,{shininess:70});mesh(BX(2.1,.1,1.3),bm,1.05,0,0,bed);for(const s of[-1,1])mesh(BX(2.1,.6,.08),bm,1.05,.3,.62*s,bed);mesh(BX(.08,.6,1.3),bm,.02,.3,0,bed);mesh(BX(.08,.75,1.3),bm,2.08,.37,0,bed);
  for(let k=0;k<4;k++)for(const s of[-1,1])mesh(BX(.06,.5,.02),'#e07a20',.35+k*.5,.3,.665*s,bed);
  const bdirt=mesh(geo('bdirt',()=>{const gg=new THREE.BoxGeometry(1.95,.5,1.18,6,1,4),p=gg.attributes.position;for(let i=0;i<p.count;i++)if(p.getY(i)>0)p.setY(i,.25+Math.random()*.12);gg.computeVertexNormals();return gg}),tmat('dsoil',soilTex(),{shininess:2}),1.05,.3,0,bed);bdirt.visible=false;
  scene.add(g);PROT.add(bed);mergeGroup(tilt);PROT.add(tilt);return{g,tilt,tg,bed,bdirt}}
// garagem: caixa de papelão com porta de enrolar listrada, placa, lâmpada e pneus empilhados
function garageMesh(x,z,rot){const y=ground(x,z).y,g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=rot;scene.add(g);
  const kr=tmat('krp',kraft('p',''),{shininess:8});mesh(BX(5.2,3.4,4.6),kr,0,1.7,0,g);mesh(BX(5.6,.35,5.0),kr,0,3.55,0,g);mesh(BX(5.62,.12,.4),'#e85a4e',0,3.4,0,g);
  const door=tmat('gdoor',ctex('gdoor',128,128,(c,w,h)=>{for(let y2=0;y2<h;y2+=11){c.fillStyle=(y2/11)%2?'#f2ede2':'#e8463a';c.fillRect(0,y2,w,11);c.fillStyle='rgba(0,0,0,.18)';c.fillRect(0,y2+9,w,2)}c.fillStyle='#2a2d38';c.fillRect(w/2-14,h-18,28,6)}),{shininess:20});
  mesh(BX(.06,2.6,3.3),door,2.63,1.3,0,g);mesh(BX(.12,2.8,.22),'#7a5530',2.62,1.4,1.75,g);mesh(BX(.12,2.8,.22),'#7a5530',2.62,1.4,-1.75,g);mesh(BX(.12,.22,3.7),'#7a5530',2.62,2.75,0,g);
  const sign=mesh(BX(.08,.7,2.6),tmat('gsign',ctex('gsign',256,72,(c,w,h)=>{c.fillStyle='#ffd23f';c.fillRect(0,0,w,h);c.strokeStyle='#2b1a0e';c.lineWidth=6;c.strokeRect(3,3,w-6,h-6);c.fillStyle='#2b1a0e';c.font='bold 38px Arial Black,Arial';c.textAlign='center';c.textBaseline='middle';c.fillText('GARAGEM',w/2,h/2+2)}),{shininess:30}),2.66,3.25,0,g);
  mesh(CY(.15,.22,.18,10),'#2a2d38',2.75,2.95,0,g);mesh(SP(.14,10,8),'#fff3c8',2.75,2.85,0,g,{emissive:'#ffd27a'});
  for(let k=0;k<3;k++){const t=mesh(geo('gtire',()=>new THREE.TorusGeometry(.55,.25,10,20)),tmat('tire',tireTex(),{shininess:12}),2.2,.25+k*.42,2.9,g);t.rotation.x=Math.PI/2}
  mesh(CY(.28,.28,.75,12),'#3a7bd5',-1.8,.38,2.65,g,{shininess:80});mesh(CY(.08,.08,.2,8),'#ffd23f',-1.8,.85,2.65,g);
  for(const s of[-1,1])mesh(BX(1.2,.9,.05),glassM(),-.6,2.0,2.31*s,g);return{g,y}}
let GAR=null,TRUCK=null;
const VEH={tank:{n:'Tanque',d:'Atira. O melhor para defender e atacar.',st:'driven'},
  dig:{n:'Retroescavadeira',d:'Cava buracos e faz morros. Não atira: ataca encostando a pá.',st:'none',c:25,m:0,lv:3,max:5},
  truck:{n:'Caminhão',d:'Ajudante que leva muita terra (12 pás). Acompanha a retroescavadeira.',st:'none',c:35,m:2,lv:4,max:8}};
VEH.tank.mdl={g:tank.g,tilt:tank.tilt,tg:tank.tg};PL.veh='tank';
const DIGM=makeDigger(),TRKM=makeTruck();VEH.dig.mdl=DIGM;
const DIG={load:0,cap:3,anim:0,ram:0};
function doorPt(){const a=GAR.rot;return{x:GAR.x+Math.cos(a)*4.4,z:GAR.z-Math.sin(a)*4.4,a}}
function setModel(key){tank.g.visible=false;const m=VEH[key].mdl;tank.g=m.g;tank.tilt=m.tilt;tank.tg=m.tg;tank.g.visible=true;PL.veh=key;vehUI()}
function leaveCur(st){const v=VEH[PL.veh];v.hp=Math.max(1,PL.hp);v.max=PL.max;v.st=st;if(st==='garage')v.mdl.g.visible=false;else if(st==='parked')parkObs(PL.veh,tank.x,tank.z,tank.head)}
function takeOver(key,x,z,head){const v=VEH[key];if(v.obs){v.obs.dead=true;v.obs.gone=true;v.obs=null}v.st='driven';PL.max=v.max;PL.hp=Math.min(v.hp,v.max);setModel(key);
  Object.assign(tank,{x,z,head,vx:0,vz:0});tank.y=ground(x,z).y;tank.tg.rotation.y=0;tank.g.position.set(x,tank.y,z);tank.g.rotation.y=head;PL.inv=1;updHP();
  if(key==='dig'&&VEH.truck.st!=='none'&&!TRUCK)truckOut();if(key!=='dig'&&TRUCK)TRUCK.home=true}
// veículo estacionado fora da garagem: vira alvo, e quem chegar perto pode entrar
function parkObs(key,x,z,head){const v=VEH[key],m=v.mdl;m.g.visible=true;const y=ground(x,z).y;m.g.position.set(x,y,z);m.g.rotation.y=head;m.tg.rotation.y=0;
  v.obs=addObs({x,z,r:1.15,top:y+1.8,team:'p',hp:Math.max(1,v.hp),maxhp:v.max,keep:true,name:v.n+' parado',parked:key,head,debris:['#2a2d38','#c9cdd9'],dsize:.5,
    onDestroy:o=>{m.g.visible=false;v.obs=null;if(key==='tank'){v.st='resp';v.t=10;toast('💥 O tanque parado foi destruído! Ele volta na base em 10 s')}else{v.st='none';toast('💥 A '+v.n.toLowerCase()+' parada foi destruída')}}})}
function drive(key){if(!GAR||GAR.dead||PL.veh===key)return;const v=VEH[key];if(v.st!=='garage')return;const d=doorPt();leaveCur('garage');takeOver(key,d.x,d.z,d.a);closeGar();
  banner(key==='tank'?'DE VOLTA AO TANQUE':v.n.toUpperCase(),key==='dig'?'Puxe o polegar direito para cavar. Despejar faz morros e tapa água':'',key==='tank'?'blue':'good')}
function buildVeh(key){const v=VEH[key];if(v.st!=='none')return;if(base.lvl<v.lv){toast('Suba a base para o nível '+v.lv);return}if(pcs<v.c||mbs<v.m){toast('Precisa de '+v.c+' pecinhas'+(v.m?' e '+v.m+' bolinhas':''));sfx('err');return}
  pcs-=v.c;mbs-=v.m;updRes();v.st='garage';v.hp=v.max;sfx('build');sfx('pling');toast(v.n+' pronta na garagem!');if(key==='truck'&&PL.veh==='dig')truckOut();renderGar()}
// garagem destruída: quem estava dentro sai com pouca vida
function garageLost(){const d=GAR;for(const key in VEH){const v=VEH[key];if(v.st!=='garage')continue;v.hp=Math.max(1,Math.round(v.max*.25));v.st='parked';
    const a=Math.random()*6.283,x=clamp(d.x+Math.cos(a)*3.2,3,W-3),z=clamp(d.z+Math.sin(a)*3.2,3,D-3);if(key==='truck'){truckOut(x,z);continue}parkObs(key,x,z,a)}
  GAR=null;banner('A GARAGEM CAIU!','Os veículos saíram com pouca vida','blue');vehUI()}
// cavar e despejar
const capTotal=()=>DIG.cap+(TRUCK&&!TRUCK.dead&&!TRUCK.home?12:0);
function digAt(x,z){if(isDeep(x,z))return'Aqui é água funda';const g=ground(x,z);if(g.k>=0&&g.k!==T.SHALLOW)return'Não dá para cavar em cima disso';
  if(OBS.some(o=>!o.dead&&!o.mobile&&o.name!=='Mangueira'&&obsHit(o,x,z,1.2)))return'Tem algo aí: cave no chão livre';if(Math.hypot(x-B1.x,z-B1.z)<5)return'Muito perto da caixa de sapato';
  crater(x,z,1.6,.32);paintTerr(x,z,1.2,'#6a4426',.5,true);NAV.dirty=true;return''}
function moundAt(x,z,n){const V=n*1.2,R=1.9+Math.sqrt(n)*.55,h=2*V/(Math.PI*R*R);if(OBS.some(o=>!o.dead&&!o.mobile&&!o.parked&&Math.hypot(o.x-x,o.z-z)<R+o.ext*.6))return false;
  markDirty(x-R-1,z-R-1,x+R+1,z+R+1);const i0=Math.max(0,Math.floor(x-R)),i1=Math.min(W,Math.ceil(x+R)),j0=Math.max(0,Math.floor(z-R)),j1=Math.min(D,Math.ceil(z+R));
  for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const d=Math.hypot(i-x,j-z);if(d>R)continue;const k=gi(i,j);GH[k]=Math.min(GH[k]+h*(1-(d/R)**2)*(GH[k]<0?1.6:1),7)}
  for(let j=Math.max(0,j0-1);j<Math.min(D,j1+1);j++)for(let i=Math.max(0,i0-1);i<Math.min(W,i1+1);i++){const hh=terrH(i+.5,j+.5),k=j*W+i,old=TYG[k];const nt=hh<DEEP_H?T.DEEP:hh<0?T.SHALLOW:(old===T.DEEP||old===T.SHALLOW||Math.hypot(i+.5-x,j+.5-z)<R*.8?T.MUD:old);if(nt!==old){TYG[k]=nt;mmPix(i,j)}}
  depthPaint(i0,j0,i1,j1);for(let j=Math.floor((z-R)*RS);j<=Math.ceil((z+R)*RS);j++)for(let i=Math.floor((x-R)*RS);i<=Math.ceil((x+R)*RS);i++){if(i<0||j<0||i>W*RS||j>D*RS)continue;tpos.setY(j*VW+i,terrH(i/RS,j/RS))}tpos.needsUpdate=true;
  paintTerr(x,z,R,'#7a5030',.85,true);waterTint(x,z,R+.5);normDirty=true;surfDirty=true;NAV.dirty=true;
  for(let q=0;q<14;q++)part(x+rnd(-R,R)*.6,ground(x,z).y+.3,z+rnd(-R,R)*.6,'#7a5030',rnd(-2,2),rnd(1,3),rnd(-2,2),.7,8,.7);sfx('dump',x,z);return true}
function digAction(a,rng){const r=clamp(rng*.32,2.6,4.6),x=tank.x+Math.cos(a)*r,z=tank.z-Math.sin(a)*r;
  if(DIG.load>=DIG.cap){if(TRUCK&&!TRUCK.home&&TRUCK.load<12&&Math.hypot(TRUCK.x-tank.x,TRUCK.z-tank.z)<7){fillTruck()}else{toast('Balde cheio! Toque em Despejar');sfx('err');return}}
  const why=digAt(x,z);if(why){toast(why);sfx('err');return}DIG.load++;DIG.anim=.55;sfx('dig',x,z);vib(25);
  for(let q=0;q<10;q++)part(x,ground(x,z).y+.3,z,'#6a4426',(tank.x-x)*rnd(.3,.6),rnd(2,4),(tank.z-z)*rnd(.3,.6),.6,9,.6);
  if(DIG.load>=DIG.cap&&TRUCK&&!TRUCK.home&&TRUCK.load<12&&Math.hypot(TRUCK.x-tank.x,TRUCK.z-tank.z)<7)fillTruck();vehUI()}
function fillTruck(){const n=Math.min(DIG.load,12-TRUCK.load);if(n<=0)return;TRUCK.load+=n;DIG.load-=n;sfx('dump',TRUCK.x,TRUCK.z,.7);
  for(let q=0;q<12;q++)part(tank.x,tank.y+2,tank.z,'#6a4426',(TRUCK.x-tank.x)*rnd(.8,1.2),rnd(3,5),(TRUCK.z-tank.z)*rnd(.8,1.2),.6,9,.6);vehUI()}
function dumpAction(){const a=tank.aimOn?tank.head+tank.tg.rotation.y:tank.head,r=Math.max(4,(tank.aimR||6)*.4),x=clamp(tank.x+Math.cos(a)*r,4,W-4),z=clamp(tank.z-Math.sin(a)*r,4,D-4);
  if(TRUCK&&!TRUCK.home&&TRUCK.load>0){TRUCK.task={x,z};toast('O caminhão vai despejar ali');aimMark(x,z);return}
  if(!DIG.load){toast('O balde está vazio: cave primeiro');sfx('err');return}if(Math.hypot(x-B1.x,z-B1.z)<6){toast('Muito perto da caixa de sapato');return}
  const n=DIG.load;if(!moundAt(x,z,n)){toast('Tem algo no caminho: despeje em lugar livre');sfx('err');return}DIG.load=0;DIG.anim=-.55;vehUI()}
function aimMark(x,z){for(let q=0;q<10;q++)part(x,ground(x,z).y+.3,z,'#ffd23f',rnd(-1,1),rnd(1,2),rnd(-1,1),.6,2,.6)}
// caminhão: dirigido pelo computador, acompanha a retroescavadeira e despeja onde você mandar
function truckOut(x,z){const v=VEH.truck,d=GAR&&!GAR.dead?doorPt():{x:x||tank.x+3,z:z||tank.z+3,a:0};x=x||d.x;z=z||d.z;const y=ground(x,z).y;TRKM.g.visible=true;TRKM.g.position.set(x,y,z);
  TRUCK=addObs({x,z,r:1.1,top:y+1.8,team:'p',hp:v.hp||v.max,mhp:v.max,max:v.max,g:TRKM.g,tank:TRKM,truckU:true,mobile:true,keep:true,name:'Caminhão',head:d.a||0,vx:0,vz:0,y,load:TRUCK?TRUCK.load:0,home:false,task:null,bed:0,
    debris:['#e8463a','#ff9a3d','#2a2d38'],dsize:.5,onDestroy:o=>{o.g.visible=false;v.st='none';TRUCK=null;toast('💥 O caminhão foi destruído');vehUI()}});v.st='out';if(MODE!=='battle')navBuild()}
function updTruck(dt){const o=TRUCK;if(!o||o.dead)return;if(NAV.dirty&&MODE!=='battle'){NAV.t-=dt;if(NAV.t<=0){navBuild();NAV.t=2}}
  let tx,tz,hold=false;
  if(o.home){if(!GAR||GAR.dead){o.home=false}else{const d=doorPt();tx=d.x;tz=d.z;if(Math.hypot(tx-o.x,tz-o.z)<2.5){o.dead=true;o.gone=true;o.g.visible=false;VEH.truck.st='garage';VEH.truck.hp=o.hp;TRUCK=null;return}}}
  if(!o.home&&o.task){tx=o.task.x;tz=o.task.z;const dd=Math.hypot(tx-o.x,tz-o.z);if(dd<3.2){hold=true;o.bed=Math.min(1,o.bed+dt*1.2);if(o.bed>=1&&o.load>0){const mx=o.x-Math.cos(o.head)*2.2,mz=o.z+Math.sin(o.head)*2.2;if(!moundAt(mx,mz,o.load))moundAt(tx,tz,o.load);o.load=0;vehUI()}if(o.load===0&&o.bed>=1)o.task=null}}
  else if(!o.home){o.bed=Math.max(0,o.bed-dt);const back=PL.veh==='dig'?5:7;tx=tank.x-Math.cos(tank.head)*back;tz=tank.z+Math.sin(tank.head)*back;if(Math.hypot(tx-o.x,tz-o.z)<2.4)hold=true}
  if(o.home||o.task===null)o.bed=Math.max(0,o.bed-dt);
  let dir=null;if(!hold&&tx!=null){const qx=clamp(Math.round(tx/3)*3,2,W-2),qz=clamp(Math.round(tz/3)*3,2,D-2),F=field('H'+qx+','+qz,qx,qz,3.6);dir=fieldDir(F,o.x,o.z);if(!dir){const dx=tx-o.x,dz=tz-o.z,l=Math.hypot(dx,dz)||1;dir={x:dx/l,z:dz/l}}}
  moveUnit(o,dir,hold,dt,maxSp()*.85);o.tank.bed.rotation.z=o.bed*.9;o.tank.bdirt.visible=o.load>0;o.tank.bdirt.scale.y=.3+o.load/12*.9}
// ataque da retroescavadeira: encostar a pá nos inimigos
function digRam(dt){DIG.ram-=dt;const spd=Math.hypot(tank.vx,tank.vz);if(spd<1.2||DIG.ram>0)return;const fx=tank.x+Math.cos(tank.head)*1.75,fz=tank.z-Math.sin(tank.head)*1.75;
  for(const o of OBS){if(o.dead||o.team!=='e'||!o.hp||Math.abs(o.x-fx)>o.ext+2||Math.abs(o.z-fz)>o.ext+2)continue;if(!obsHit(o,fx,fz,.9))continue;DIG.ram=.5;damage(o,1.5+UP.cannon*.3);sfx('clank',fx,fz);shk=Math.max(shk,.25);vib(30);
    for(let q=0;q<8;q++)part(fx,tank.y+.6,fz,q%2?'#fff3a0':'#ffc860',Math.cos(tank.head)*rnd(2,5)+rnd(-2,2),rnd(1,3),-Math.sin(tank.head)*rnd(2,5)+rnd(-2,2),.25,6,.5);break}}
function animDig(dt){const m=DIGM;if(DIG.anim>0){DIG.anim=Math.max(0,DIG.anim-dt);const t=1-DIG.anim/.55;m.arm.rotation.z=-Math.sin(t*Math.PI)*.75;m.knee.rotation.z=-Math.sin(t*Math.PI)*.5}
  else if(DIG.anim<0){DIG.anim=Math.min(0,DIG.anim+dt);const t=1+DIG.anim/.55;m.arm.rotation.z=Math.sin(t*Math.PI)*.35;m.knee.rotation.z=Math.sin(t*Math.PI)*.9}else{m.arm.rotation.z*=.9;m.knee.rotation.z*=.9}
  m.dirt.visible=DIG.load>0;m.dirt.scale.set(.6+DIG.load/DIG.cap*.5,.35+DIG.load/DIG.cap*.45,.6+DIG.load/DIG.cap*.5)}
// botões e janela da garagem
const SHOVEL='<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3l7 7"/><path d="M17.5 6.5L9 15"/><path d="M5 13l6 6-3 2-5-5z"/></svg>',
  CROSSH='<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><circle cx="12" cy="12" r="7"/><path d="M12 2v5M12 17v5M2 12h5M17 12h5"/></svg>';
let vehNear=null;
function vehUI(){const dig=PL.veh==='dig';$('#fireB').querySelector('i').innerHTML=dig?SHOVEL:CROSSH;$('#tb').querySelector('em').textContent=dig?'Despejar':'Tanque';$('#tb').setAttribute('aria-label',dig?'Despejar terra':'Melhorar tanque');
  $('#loadC').hidden=!dig;if(dig)$('#loadv').textContent=DIG.load+'/'+DIG.cap+(TRUCK&&!TRUCK.home?' +'+TRUCK.load+'/12':'')}
function vehScan(){let near=null;if(PL.dead<=0&&!(PL.sink>0)){if(GAR&&!GAR.dead){const d=doorPt();if(Math.hypot(d.x-tank.x,d.z-tank.z)<5)near={k:'gar'}}
    if(!near)for(const key in VEH){const v=VEH[key];if(v.st==='parked'&&v.obs&&Math.hypot(v.obs.x-tank.x,v.obs.z-tank.z)<3.4){near={k:key};break}}}
  vehNear=near;const b=$('#vehB');b.hidden=!near;if(near)b.querySelector('em').textContent=near.k==='gar'?'Garagem':'Entrar'}
function openGar(){paused=true;renderGar();$('#garM').hidden=false}
function closeGar(){$('#garM').hidden=true;paused=false;last=performance.now()}
function renderGar(){$('#garL').innerHTML=Object.keys(VEH).map(k=>{const v=VEH[k];let st,btn='';
  if(PL.veh===k){st='Você está nele';}
  else if(v.st==='garage'){st='Na garagem · vida '+Math.max(1,Math.round(v.hp))+'/'+v.max;btn=k==='truck'?'':'<button class="btn" data-dv="'+k+'">Dirigir</button>'}
  else if(v.st==='out'){st='Lá fora, ajudando'}else if(v.st==='parked'){st='Parado lá fora'}else if(v.st==='resp'){st='Sendo consertado…'}
  else if(base.lvl<(v.lv||0)){st='🔒 Base nível '+v.lv}else{st='Ainda não tem';btn='<button class="btn" data-bv="'+k+'">'+v.c+' '+PCI+(v.m?' + '+v.m+' 🔮':'')+'</button>'}
  return'<div class="up"><div><b>'+v.n+'</b><p>'+v.d+'</p><p><i>'+st+'</i></p></div>'+btn+'</div>'}).join('')}
