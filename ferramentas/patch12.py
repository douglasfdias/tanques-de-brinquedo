import base64,glob,os,re
s=open('/home/claude/game/base.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c>=1 and (n==0 or c==n),(c,a[:90]);s=s.replace(a,b)
I3={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('/home/claude/icons/*.webp'))}
im=lambda k,c='':f'<img class="i3 {c}" data-i="{k}" alt="" draggable="false">'
# ============ 1. BEIRA DA ÁGUA ============
rep("function ahead(x,z,dx,dz){const F","function ahead(x,z,dx,dz,nw){const F")
rep("return 0;for(const f of[.9,ext*.78])","return 0;if(!nw)for(const f of[.9,ext*.78])")
rep("const h=ground(ox+dx*t,oz+dz*t).y;if(h-prev>.62)","const gg=ground(ox+dx*t,oz+dz*t),h=gg.y;if(h-prev>(gg.k===T.BRIDGE?1.15:gg.k<0&&!hardAt(ox+dx*t,oz+dz*t)?1:.62))")
rep("// pegada do veículo: uma caixa girada","""// margem: para que lado fica a terra firme (vetor que aponta para fora da água funda); null se não há água funda perto
function shoreN(x,z){let nx=0,nz=0;for(let k=0;k<16;k++){const a=k*Math.PI/8,c=Math.cos(a),s=Math.sin(a);for(const r of[.45,.8,1.15,1.5,1.9])if(isDeep(x+c*r,z+s*r)){nx-=c/r;nz-=s/r;break}}const l=Math.hypot(nx,nz);return l<.05?null:{x:nx/l,z:nz/l}}
// anda encostado na água sem travar: tira só a parte do movimento que entra na água e segue ao longo da margem
function shoreMove(ux,uz,vl,dt){const N=shoreN(tank.x,tank.z);if(!N)return false;const vn=ux*N.x+uz*N.z,tx=ux-Math.min(0,vn)*N.x,tz=uz-Math.min(0,vn)*N.z,tl=Math.hypot(tx,tz);if(tl<.16)return false;
  for(const w of[.08,.35,.8,1.6]){let dx=tx/tl+N.x*w,dz=tz/tl+N.z*w;const l=Math.hypot(dx,dz);dx/=l;dz/=l;const m=vl*Math.min(1,tl*1.15)*dt,qx=tank.x+dx*m,qz=tank.z+dz*m;
    if(isDeep(qx,qz)||isDeep(qx+dx*.35,qz+dz*.35)||ahead(tank.x,tank.z,dx,dz,true)>=0)continue;tank.x=qx;tank.z=qz;return true}return false}
// pegada do veículo: uma caixa girada""")
rep("const r0=go(0);\n    if(r0>=0){if(r0===2)stepBlk=true;let ok=false;","const r0=go(0);\n    if(r0>=0){if(r0===2)stepBlk=true;let ok=r0===3&&shoreMove(ux,uz,vl,dt);")
rep("for(const a of[.4,-.4,.8,-.8,1.2,-1.2]){if(go(a*ss)<0)","if(!ok)for(const a of[.4,-.4,.8,-.8,1.2,-1.2]){if(go(a*ss)<0)")
# empurrado para dentro da água por um encontrão: volta para a margem
rep("  tank.px=tank.x;tank.pz=tank.z;\n","  if(isDeep(tank.x,tank.z)){const N=shoreN(tank.x,tank.z);if(N){tank.x+=N.x*3.5*dt;tank.z+=N.z*3.5*dt}}\n  tank.px=tank.x;tank.pz=tank.z;\n")
# o casco não pode ser empurrado para a água funda
rep("  pushOut();mow(tank.x","  {const px=tank.x,pz=tank.z;pushOut();if(isDeep(tank.x,tank.z)&&!isDeep(px,pz)){tank.x=px;tank.z=pz}}mow(tank.x")
# ============ 2. COMANDANTE SEM ONDAS ============
rep("const AI={money:20","""// sem ondas marcadas: o computador junta tanques, compara forças e escolhe quando, onde e com quantos atacar
Object.assign(DIFF.facil,{cap:3,capM:6,grow:260,train:26,calm:300,brave:.7,gap:60,gapA:110,smart:0});
Object.assign(DIFF.normal,{cap:4,capM:9,grow:170,train:17,calm:200,brave:1,gapA:75,smart:1});
Object.assign(DIFF.dificil,{cap:6,capM:12,grow:120,train:11,calm:150,brave:1.2,gapA:48,smart:2});
const AI={money:20""")
rep("function updAI(dt){if(MODE","""const newCmd=()=>({T:0,tr:14,think:6,hold:DF.calm,since:0,n:0,heal:0,sq:[]});
// força da defesa de vocês em volta de um ponto (em "tanques")
function defAt(x,z){let d=0;for(const o of OBS){if(o.dead||o.team!=='p'||!o.hp)continue;const r=Math.hypot(o.x-x,o.z-z);if(o.isTower&&r<16)d+=1.5;else if(o.name==='Muro'&&r<9)d+=.1;else if(o.shieldGen&&r<14)d+=1}
  for(const a of ALLY)if(!a.dead&&Math.hypot(a.x-x,a.z-z)<24)d+=.9;for(const a of ARMY)if(!a.dead&&Math.hypot(a.x-x,a.z-z)<22)d+=a.unit==='mini'?.6:.3;
  if(PL.dead<=0&&Math.hypot(tank.x-x,tank.z-z)<32)d+=1.5+upTotal()*.12;return d}
function atkTargets(){const L=[];if(BASEO&&!BASEO.dead)L.push({k:'base',o:BASEO,x:B1.x,z:B1.z,v:5+(DF.smart>1&&BASEO.hp<BASEO.maxhp*.5?1.6:0),base:true});
  for(const o of OBS){if(o.dead||o.team!=='p')continue;if(o.isCol)L.push({k:'col',o,x:o.x,z:o.z,v:3+Math.min(1,Math.hypot(o.x-B1.x,o.z-B1.z)/90)});else if(o===BARR||o===FACT||o.isGar)L.push({k:'pre',o,x:o.x,z:o.z,v:3.3})}return L}
function launchSquad(tg,units,r){const C=AI.c,ap=tg.base?chooseApproach():null,c=CROSS[r];AI.last=r;AI.waveN++;
  const q={units,n:units.length,t:0,ph:'g',r,tg,wp:[{k:'X'+r,x:c.x,z:c.z,sr:2.2}].concat(ap?[{k:'A'+ap.k,x:ap.x,z:ap.z,sr:3}]:[],[tg.base?{k:'base',x:B1.x,z:B1.z,sr:6}:{k:'R'+Math.round(tg.x)+'_'+Math.round(tg.z),x:tg.x,z:tg.z,sr:5}]),ap};
  for(const o of units){o.role='attack';o.route=r;o.wi=0;o.sq=q;o.resv=false;o.wp=[{k:'G'+r,x:c.x,z:c.z-17,sr:4}]}
  C.sq.push(q);C.since=0;C.hold=DF.gapA*(tg.base?1:.65)*rnd(.75,1.3)}
function decideAttack(res){const C=AI.c;if(C.hold>0||!res.length)return;const r=chooseRoute();
  if(!r){if(!AI.list.some(o=>!o.dead&&o.role==='bridge')&&AI.money>=15){const ks=Object.keys(CROSS).filter(k=>bridgeSpot(k)).sort((a,b)=>Math.hypot(CROSS[a].x-B2.x,CROSS[a].z-B2.z)-Math.hypot(CROSS[b].x-B2.x,CROSS[b].z-B2.z));
      if(ks.length){AI.money-=15;C.hold=15;spawnEnemy('B','bridge',{bk:ks[0],name:'Construtor inimigo',reward:{pc:5}});toast('🟠 Um construtor inimigo vai refazer uma passagem')}}return}
  const threat=AI.fortHitT>0||PL.dead<=0&&Math.hypot(tank.x-B2.x,tank.z-B2.z)<46,home=threat?Math.max(2,Math.ceil(res.length*.6)):DF.smart?1:0,n=res.length-home,full=res.length>=armyCap();if(n<1)return;
  let best=null,bs=-1e9;for(const T of atkTargets()){if(T.base&&(n<(DF.smart?3:2)||DF.smart<2&&T.o.hp<T.o.maxhp*.3))continue;
    const need=defAt(T.x,T.z)*1.1+(T.base?1.4:.6),m=n*DF.brave-need;if(m<0&&!(full&&C.since>150&&T.base))continue;const sc=T.v+Math.min(2.5,m)*.6+Math.random()*(DF.smart===2?.5:DF.smart?1.2:2.6);if(sc>bs){bs=sc;best={T,need}}}
  if(!best)return;const cnt=best.T.base?n:Math.min(n,Math.max(DF.smart?2:1,Math.ceil(best.need/DF.brave)+1));res.sort((a,b)=>b.hp-a.hp);launchSquad(best.T,res.slice(0,AI.waveN?cnt:Math.min(cnt,[2,3,4][DF.smart])),r)}
const armyCap=()=>Math.min(DF.capM,DF.cap+Math.floor((AI.c?AI.c.T:0)/DF.grow));
function goHome(o){o.role='home';o.sq=null;o.resv=true;o.route=null}
function updCmd(dt){const C=AI.c||(AI.c=newCmd());C.T+=dt;C.hold-=dt;C.since+=dt;if(AI.fortHitT>24)C.hold=Math.min(C.hold,20);
  const live=AI.list.filter(o=>!o.dead),res=live.filter(o=>o.resv&&o.role==='guard'),army=live.filter(o=>o.resv||o.sq).length;
  C.tr-=dt;if(C.tr<=0){C.tr=DF.train*(AI.plan==='atacar'?.85:AI.plan==='expandir'?1.4:1);if(army<armyCap()&&AI.money>=12+(AI.plan==='expandir'?20:0)){AI.money-=12;const k=C.n++%10,P=nearSpot(B2.x-11+(k%5)*5.5,B2.z+20+Math.floor(k/5)*5,1.5)||[B2.x,B2.z+22];const o=spawnEnemy(['N','B','S'][k%3],'guard',{resv:true});o.px=P[0];o.pz=P[1]}}
  // dinheiro sobrando vira melhoria: tomar os baús dele deixa isso mais lento
  C.inv=(C.inv==null?45:C.inv)-dt;if(C.inv<=0){C.inv=20;const lv=AI.lv||0,c=110+80*lv;if(lv<[1,3,5][DF.smart]&&AI.money>=c+24){AI.money-=c;AI.lv=lv+1;toast('🔴 O computador melhorou a blindagem dos tanques dele')}}
  C.heal-=dt;if(C.heal<=0){C.heal=5;for(const o of res)if(o.hp<o.mhp){o.hp=Math.min(o.mhp,o.hp+1);part(o.x,o.y+2,o.z,'#5ccb3a',0,1.5,0,.7,0,1.2)}}
  for(let i=C.sq.length-1;i>=0;i--){const q=C.sq[i],a=q.units.filter(o=>!o.dead&&o.sq===q);q.t+=dt;if(!a.length){C.sq.splice(i,1);continue}
    if(q.ph==='g'){const g=CROSS[q.r];if(q.t>40||a.every(o=>Math.hypot(o.x-g.x,o.z-(g.z-17))<9)){q.ph='x';q.t=0;for(const o of a){o.wp=q.wp;o.wi=0}AI.arrow=CROSS[q.r];AI.arrowT=8;
        toast('⚠️ '+(a.length>1?a.length+' tanques inimigos vêm ':'Um tanque inimigo vem ')+CROSS[q.r].n+(q.ap?q.ap.t:''));sfx('horn')}}
    else if(q.tg.o.dead||DF.smart&&q.n>=3&&a.length<=q.n*.34&&!(q.tg.base&&BASEO.hp<BASEO.maxhp*.15)){a.forEach(goHome);C.sq.splice(i,1)}
    else if(DF.smart===2)for(const o of a)if(o.hp<=1&&o.mhp>=4&&a.length>1&&Math.random()<dt*.5)goHome(o)}
  C.think-=dt;if(C.think<=0){C.think=[8,5,3][DF.smart];decideAttack(res)}}
function updAI(dt){if(MODE""")
rep("  AI.waveT-=dt*(AI.plan==='atacar'?1.15:AI.plan==='defender'?.8:1);if(!AI.warn10&&AI.waveT<10&&AI.waveT>0){AI.warn10=true;toast('⏰ Próximo ataque em 10 segundos!')}if(AI.waveT<=0)sendWave();","  if(PACT){AI.waveT-=dt;if(AI.waveT<=0)sendWave()}else updCmd(dt);")
rep("AI.planK=K;if(best!==AI.plan){AI.plan=best;toast(PLANS[best]+(best==='fortificar'?CROSS[K].n.replace('pela ','na saída da ').replace('pelo ','na saída do '):''))}}","AI.planK=K;AI.plan=best}")
rep("sabotar:thC>=2?1.2+(thC-myC)*.6:-9};","sabotar:-9};")
rep("(AI.waveN>=1||AI.plan==='defender')","(AI.waveN>=1||AI.plan==='defender'||AI.c&&AI.c.T>150)")
rep("if(o.wi===0&&o.route&&(o.rchk","if(o.wi===0&&o.route&&!(o.sq&&o.sq.ph==='g')&&(o.rchk")
rep("    if(T&&T.q&&T.d<9)hold=true;}","    if(T&&T.q&&T.d<9)hold=true;if(o.sq&&o.sq.ph==='g'&&fv<=1)hold=true}")
rep("  else if(o.role==='bridge'){const b=","""  else if(o.role==='home'){const F=field('HOME',B2.x,B2.z+20,6);if(fval(F,o.x,o.z)<3){o.role='guard';if(o.px==null){o.px=o.x;o.pz=o.z}}else{dir=fieldDir(F,o.x,o.z);if(!dir){o.role='attack';o.route=null;o.wi=0;o.wp=[{k:'base',x:B1.x,z:B1.z,sr:6}]}}}
  else if(o.role==='bridge'){const b=""")
rep("if(!o.dead&&o.role==='attack'){o.wp=[{k:'boss'","o.sq=null;if(!o.dead&&o.role==='attack'){o.wp=[{k:'boss'")
rep("AI.waveT=Math.max(AI.waveT,40);setTimeout","if(AI.c)AI.c.hold=40;setTimeout")
rep("AI.waveT=DF.first;fortCore()","AI.waveT=DF.first;AI.c=newCmd();fortCore()")
rep("o super tanque. 1º ataque em '+DF.first+' s'","o super tanque'")
rep("O computador não manda mais ondas.","O computador não ataca mais.")
rep("Ondas aguentadas","Ataques aguentados");rep("Ondas enfrentadas","Ataques enfrentados")
rep("manda as ondas dele contra","manda os tanques dele contra");rep("manda as ondas contra","manda os tanques contra")
rep("const ehp=DF.hp+Math.floor(upTotal()/4);","const ehp=DF.hp+Math.floor(upTotal()/4)+(AI.lv||0);")
rep("if(have<(AI.plan==='defender'?3:2)","if(have<(AI.plan==='defender'?3:2)+((AI.lv||0)>>1)")
rep("if(gs<DF.guards+1||!r||PACT){o.role='guard';o.px=gx+rnd(-4,4);o.pz=gz+rnd(-4,4);return}","if(!PACT){o.px=B2.x+rnd(-10,10);o.pz=B2.z+20+rnd(-2,3);goHome(o);return}if(gs<DF.guards+1||!r||PACT){o.role='guard';o.px=gx+rnd(-4,4);o.pz=gz+rnd(-4,4);return}")
rep("AI.c=newCmd();fortCore()","AI.c=newCmd();AI.lv=0;fortCore()")
# ============ 3. GIRO NO CENTRO ============
rep("const side=e.clientX<SW/2?'m':'a';taps[e.pointerId]=","const fx=e.clientX/SW,side=fx<.36?'m':fx>.64?'a':'c';taps[e.pointerId]=")
rep("if(!sticks[side]&&!(building","if(side==='c'||(side==='a'&&building)){CAMD[e.pointerId]={x:e.clientX,y:e.clientY};pinch=0;return}\n  if(!sticks[side]&&!(building")
rep("canvas.addEventListener('pointermove',e=>{","""// centro da tela: um dedo gira e inclina, dois dedos aproximam, dois toques voltam para trás do tanque
const CAMD={};let camPit=0,pinch=0,lastCT=0;
function camDrag(e){const c=CAMD[e.pointerId],ids=Object.keys(CAMD);if(ids.length>=2){c.x=e.clientX;c.y=e.clientY;const a=CAMD[ids[0]],b=CAMD[ids[1]],d=Math.hypot(a.x-b.x,a.y-b.y);if(pinch>20&&d>20)zoomT=clamp(zoomT*pinch/d,.6,1.6);pinch=d;return}
  camYawT-=(e.clientX-c.x)*.0085;camYaw=camYawT;camPit=clamp(camPit+(e.clientY-c.y)*.004,-.62,.25);c.x=e.clientX;c.y=e.clientY}
function camBack(){const w=tank.head-Math.PI/2;let d=w-camYaw;d=Math.atan2(Math.sin(d),Math.cos(d));camYawT=camYaw+d;camPit=0;zoomT=1}
canvas.addEventListener('pointermove',e=>{if(CAMD[e.pointerId]){camDrag(e);return}""")
rep("const tp=taps[e.pointerId];delete taps[e.pointerId];","const tp=taps[e.pointerId];delete taps[e.pointerId];const cd=CAMD[e.pointerId];delete CAMD[e.pointerId];pinch=0;")
rep("{if(!tapObject(e.clientX,e.clientY)&&tp.x>=SW/2)tapFire=true}","{if(cd){const n=performance.now();if(n-lastCT<340){lastCT=0;camBack()}else{lastCT=n;tapObject(e.clientX,e.clientY)}}else if(!tapObject(e.clientX,e.clientY)&&tp.x>=SW*.64)tapFire=true}")
rep("addEventListener('blur',()=>{","addEventListener('blur',()=>{for(const k in CAMD)delete CAMD[k];")
rep("+CAML[camLv][1],.3,1.12)-camEl)*Math.min(1,dt*5)","+CAML[camLv][1]+camPit,.3,1.17)-camEl)*Math.min(1,dt*9)")
# ============ 4. HUD ============
a=s.index('<div class="hud">');b=s.index('  <div id="toast" role="status">')
s=s[:a]+f'''<div class="hud">
  <div class="tl"><span class="res">{im('pc')}<b id="pc">0</b></span><span class="res">{im('mb')}<b id="mb">0</b></span><span class="res" id="loadC" hidden>{im('dump')}<b id="loadv">0/3</b></span>
    <span hidden><small id="rate"></small><i id="hpC"><b id="hpv"></b></i><i id="allyC"><b id="allyv"></b></i><i id="baseC"><b id="blv"></b><i id="baseBar"></i></i><span id="ter"></span></span></div>
  <div class="score" id="score" hidden><span class="sb me">{im('shoe')}<i><u id="sMe"></u></i></span><span class="sb en" id="sEnW"><i><u id="sEn"></u></i>{im('fort')}</span><span class="sb bo" id="sBoW"><i><u id="sBo"></u></i>{im('boss')}</span></div>
  <div id="wave" hidden><span id="wvN"></span><span id="wvT"></span><small id="wvE"></small></div>
  <div class="tr">
    <button class="rb pe" id="helpB" aria-label="Pausa, ajuda e ajustes"><svg width="22" height="22" viewBox="0 0 18 18" aria-hidden="true"><rect x="3" y="2" width="4.500" height="14" rx="2" fill="#fff"/><rect x="10.500" y="2" width="4.500" height="14" rx="2" fill="#fff"/></svg></button>
    <div class="mmw pe" id="mmw"><div class="cmp" id="cmp"><span class="n" id="cN"></span><span id="cL"></span><span id="cS"></span><span id="cO"></span></div>
      <canvas id="mm" width="200" height="200" aria-label="Minimapa: toque para ver o quintal inteiro"></canvas>
      <button class="gb" id="camL" hidden></button><button class="gb" id="camR" hidden></button></div>
  </div>
  <div id="edges"></div>
'''+s[b:]
def btn(id,ic):
    global s
    m=re.search(r'(<button class="cb pe" id="'+id+r'"[^>]*>)(<svg.*?</svg>)',s,re.S);assert m,id
    s=s[:m.start(2)]+im(ic)+s[m.end(2):]
btn('bb','build');btn('tb','tool');btn('vehB','shoe');btn('armyB','sold')
m=re.search(r'<button class="cb pe" id="camZ".*?</button>',s,re.S);s=s.replace(m.group(0),'<button id="camZ" hidden></button>')
m=re.search(r'(<div class="fire" id="fireB"[^>]*><i>)<svg.*?</svg>',s,re.S);s=s[:m.end(1)]+im('shell')+s[m.end():]
for c,k in (('follow','follow'),('attack','attack'),('hold','defend'),('back','back')):
    m=re.search(r'(<button data-c="'+c+r'" class="c\d">)<svg.*?</svg>',s,re.S);assert m,c
    s=s[:m.end(1)]+im(k)+s[m.end():]
# ícones: um dicionário só, usado em toda parte
rep("let piece='col';\n","""const I3=@@I3@@;
const i3=(k,c)=>'<img class="i3'+(c?' '+c:'')+'" src="'+I3[k]+'" alt="" draggable="false">';
document.querySelectorAll('img[data-i]').forEach(e=>{e.src=I3[e.dataset.i]});
for(const k of['col','wall','tower','ramp','bridge','gum','bino','repair','shield','barr','fact','garage','lvl','sold','mini','speed','armor','magnet'])ICO[k]=i3(k);ICO.cannon=i3('shell');
let piece='col';
""")
import json
s=s.replace('@@I3@@',json.dumps(I3))
rep("const PCI='<svg","const PCI=i3('pc','mi'),PCI0='<svg")
s=re.sub(r"const SHOVEL='<svg.*?</svg>',\s*CROSSH='<svg.*?</svg>';","const SHOVEL=i3('dump'),CROSSH=i3('shell');",s,flags=re.S)
rep("L.c+PCI+'+'+L.m+'🔮</small>","L.c+PCI+' '+L.m+i3('mb','mi')+'</small>")
rep("(lock?'🔒 Nv'+p.lv:(p.m?p.d:p.c+' '+PCI))","(lock?'Nv '+p.lv:(p.m?p.d:p.c))")
rep("$('#bhint').textContent=hint}","$('#bhint').innerHTML='<b>'+(PIECES.find(p=>p.id===piece)||{}).n+'</b> '+hint}")
rep("'<svg width=\"16\" height=\"16\" viewBox=\"0 0 22 22\"><circle cx=\"11\" cy=\"11\" r=\"9\" fill=\"#5AD1FF\" stroke=\"#2B1A0E\" stroke-width=\"2.5\"/></svg>","'+i3('mb','mi')+'") if s.count("'<svg width=\"16\" height=\"16\" viewBox=\"0 0 22 22\"><circle")==1 else None
# construir vira "pronto" com um certo verde
rep("$('#bb').querySelector('em').textContent=building?'Pronto':'Construir';","$('#bb').querySelector('em').textContent=building?'Pronto':'Construir';document.body.classList.toggle('bld',building);")
# botão do lugar: mostra o prédio de verdade; botão do tanque: só quando dá para melhorar (ou para despejar)
rep("b.classList.toggle('pulse',near.k==='gar')}}","b.classList.toggle('pulse',near.k==='gar');const ik=near.k==='gar'?'garage':near.k==='base'?(base.lvl>=3?'lvl':'shoe'):near.k==='barr'||near.k==='fact'?near.k:'tank';if(b._k!==ik){b._k=ik;b.querySelector('img').src=I3[ik]}}\n  {const dig=PL.veh==='dig',can=dig||!UPDEF.every(d=>mbs<upCost(UP[d[0]])),tb=$('#tb');tb.hidden=!can;if(tb._d!==dig){tb._d=dig;tb.querySelector('img').src=I3[dig?'dump':'tool']}}}")
# placar + setas de inimigos fora da tela
i=s.index("    const wv=$('#wave');if(MODE==='battle'&&!won){");j=s.index("else wv.hidden=true}",i)+len("else wv.hidden=true}")
s=s[:i]+"    updScore()}"+s[j:]
rep("function updHP(){","""function updScore(){const on=MODE==='battle'&&!won;$('#score').hidden=!on;if(!on){$('#edges').textContent='';return}const pc=(e,o,m)=>{e.style.width=(o&&!o.dead?Math.max(0,o.hp/m*100):0)+'%'};
  pc($('#sMe'),BASEO,BASEO?BASEO.maxhp:1);pc($('#sEn'),BOSS.core,BOSS.core?BOSS.core.mhp:1);pc($('#sBo'),BOSS.o,BOSS.o?BOSS.o.mhp:1);$('#sMe').parentNode.parentNode.classList.toggle('low',!!BASEO&&BASEO.hp<BASEO.maxhp*.35);$('#sEnW').classList.toggle('dn',!!BOSS.fortDead);$('#sBoW').classList.toggle('dn',!!BOSS.bossDead)}
const EDG=[];function updEdges(){let n=0;if(MODE==='battle'&&!won&&!paused&&!VICT.on)for(const o of AI.list){if(n>=5)break;if(o.dead||o.role!=='attack')continue;const d=Math.hypot(o.x-tank.x,o.z-tank.z),db=Math.hypot(o.x-B1.x,o.z-B1.z);if(d>60&&db>34)continue;V.set(o.x,o.y+1,o.z).project(camera);if(Math.abs(V.x)<1&&Math.abs(V.y)<1&&V.z<1)continue;
    const r=o.x-tank.x,q=o.z-tank.z,c=Math.cos(camYaw),sn=Math.sin(camYaw),sx=r*c-q*sn,sy=r*sn+q*c,a=Math.atan2(sy,sx),hw=SW/2-22,hh=SH/2-22,k=Math.min(hw/Math.max(.01,Math.abs(Math.cos(a))),hh/Math.max(.01,Math.abs(Math.sin(a))));let e=EDG[n];if(!e){e=document.createElement('i');$('#edges').appendChild(e);EDG[n]=e}n++;e.style.display='block';e.style.transform='translate('+(SW/2+Math.cos(a)*k)+'px,'+(SH/2+Math.sin(a)*k)+'px) rotate('+a+'rad)'}
  for(let i=n;i<EDG.length;i++)EDG[i].style.display='none'}
function updHP(){""")
rep("if(!on){$('#edges').textContent='';return}","if(!on)return;")
rep("drawCmp();updBars();","drawCmp();updBars();updEdges();")
rep("$('#bossBar');if(!el)return;","$('#bossBar');if(!el)return;el.hidden=true;return;")
# só o triângulo do norte na borda do minimapa
rep("el.style.transform='translate('+(x*c-y*sn)*R2+'px,'+(x*sn+y*c)*R2+'px)'}}","const qx=x*c-y*sn,qy=x*sn+y*c;el.style.transform='translate('+qx*(R2+6)+'px,'+qy*(R2+6)+'px) rotate('+(Math.atan2(qy,qx)+Math.PI/2)+'rad)'}}")
rep("$('#armyB').classList.toggle('on',ARMYC.open);","$('#armyB').classList.toggle('on',ARMYC.open);document.body.classList.toggle('armo',ARMYC.open);")
# exército: segurar e deslizar
rep("$('#armyB').addEventListener('click',()=>{initAudio();armyPanel()});","""{const ab=$('#armyB');let hid=-1,was=false,moved=false;const over=e=>{const q=document.elementFromPoint(e.clientX,e.clientY);return q&&q.closest('#armC [data-c]')};
 ab.addEventListener('pointerdown',e=>{initAudio();hid=e.pointerId;was=ARMYC.open;moved=false;try{ab.setPointerCapture(hid)}catch(_){}if(!was)armyPanel(true)});
 ab.addEventListener('pointermove',e=>{if(e.pointerId!==hid)return;const q=over(e);if(q)moved=true;document.querySelectorAll('#armC [data-c]').forEach(b=>b.classList.toggle('hov',b===q))});
 ab.addEventListener('pointerup',e=>{if(e.pointerId!==hid)return;hid=-1;const q=over(e);document.querySelectorAll('#armC .hov').forEach(b=>b.classList.remove('hov'));if(q)q.click();else if(was||moved)armyPanel(false)});
 ab.addEventListener('pointercancel',()=>{hid=-1})}""")
rep("banner(op?'PASSAGEM ABERTA':'PASSAGEM CORTADA',(op?'Dá para passar ':'Não dá mais para passar ')+CROSS[k].n,op?'good':'blue')","if(AI.c&&AI.c.T>15)toast((op?'Abriu de novo: dá para passar ':'Passagem cortada: não dá mais para passar ')+CROSS[k].n)")
CSS=open('/home/claude/game/hud2.css').read()
rep('<div class="modal shop" id="upM" hidden>','<style id="hud2">'+CSS+'</style>\n<div class="modal shop" id="upM" hidden>')
rep('<title>Tanques de Brinquedo: o quintal</title>','<title>Tanques de Brinquedo: teste do HUD novo</title>')
rep("<b>Polegar esquerdo:</b> dirigir. <b>Direito:</b> mirar e atirar.","<b>Esquerda:</b> dirigir. <b>Centro:</b> arraste para girar a tela, dois dedos aproximam, dois toques voltam para trás do tanque. <b>Direita:</b> mirar e atirar.")
s=s.replace("no botão laranja","no botão")
rep("window.__dbg={maxSp,","window.__dbg={shoreN,updCmd,newCmd,defAt,armyCap,decideAttack,setDF(k){DF=DIFF[k]},get camPit(){return camPit},get zoom(){return zoomT},maxSp,")
open('/home/claude/game/index.html','w').write(s);print(len(s))
