import re
s=open('/home/claude/game/v13.html').read();SJ=open('/home/claude/game/sala.js').read();DJ=open('/home/claude/game/dino.js').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c>=1 and (n==0 or c==n),(c,a[:120]);s=s.replace(a,b)
rep("/* ================= QUINTAL: RELEVO ================= */","""/* ================= CENÁRIO ================= */
// cada cenário recarrega a página já no lugar certo; o que passa de fase (melhorias do tanque) fica em tq_camp
let SCN='quintal';try{SCN=sessionStorage.getItem('tq_scn')||'quintal'}catch(e){}
const SALA=SCN==='sala',ROOM={x0:30,x1:120,z0:130,z1:255},inRoom=(x,z,m)=>x>ROOM.x0+(m||0)&&x<ROOM.x1-(m||0)&&z>ROOM.z0+(m||0)&&z<ROOM.z1-(m||0);
const SCNN={quintal:'o quintal',sala:'a sala'},BN=SALA?'dinossauro robô':'super tanque';const lampLight0=[];
function goScn(k,play){try{sessionStorage.setItem('tq_scn',k);if(play)sessionStorage.setItem('tq_go',play)}catch(e){}location.reload()}
function loadCamp(){try{return JSON.parse(localStorage.getItem('tq_camp')||'null')}catch(e){return null}}
/* ================= QUINTAL: RELEVO ================= */""")
rep("const B1={x:80,z:250},B2={x:124,z:104},B3={x:60,z:22};const TREE={x:48,z:106};","const B1=SALA?{x:90,z:238}:{x:80,z:250},B2=SALA?{x:53,z:155}:{x:124,z:104},B3=SALA?{x:100,z:157}:{x:60,z:22};const TREE=SALA?{x:-300,z:-300}:{x:48,z:106};")
rep("const DECK={x0:22,x1:100,z0:0,z1:42,y:4.7},STAIR={x0:47,x1:73,z0:42,z1:51},PATIO={x0:101,z1:86,cx:117,cz:70,r:16,y:.75};","const DECK=SALA?{x0:-99,x1:-98,z0:-99,z1:-98,y:.6}:{x0:22,x1:100,z0:0,z1:42,y:4.7},STAIR=SALA?{x0:-99,x1:-98,z0:-99,z1:-98}:{x0:47,x1:73,z0:42,z1:51},PATIO=SALA?{x0:999,z1:-99,cx:999,cz:-99,r:1,y:.6}:{x0:101,z1:86,cx:117,cz:70,r:16,y:.75};")
rep("const pathD=(x,z)=>{","const pathD=(x,z)=>{if(SALA)return 1e9;");rep("const streamD=(x,z)=>{","const streamD=(x,z)=>{if(SALA)return 1e9;")
rep("function freeAt(x,z,r){","function freeAt(x,z,r){if(SALA){if(!inRoom(x,z,r+1.5)||terrH(x,z)!==terrH(75,190))return false;if(Math.hypot(x-B1.x,z-B1.z)<r+13||Math.hypot(x-B2.x,z-B2.z)<r+15||Math.hypot(x-B3.x,z-B3.z)<r+20)return false;for(const q of RES)if(Math.hypot(q[0]-x,q[1]-z)<q[2]+r+1)return false;for(const o of OBS)if(!o.dead&&obsHit(o,x,z,r+1.2))return false;for(const q of SURF)if(!q.dead&&Math.hypot(q.cx-x,q.cz-z)<Math.min(q.r,16)+r)return false;return true}")
rep("const DOGD={x:122,z:4};","const DOGD=SALA?{x:112,z:236}:{x:122,z:4};")
rep("/* ================= BASES ================= */",SJ+"/* ================= BASES ================= */")
# PROT é usado já na sala
assert s.index("const PROT=")<s.index("CENÁRIO 2")
i=s.index("const PILLOWG=");j=s.index("function pillow(x,z,w,h");L=s[i:j];s=s[:i]+s[j:];s=s.replace("/* ================= CENÁRIO 2: A SALA",L+"/* ================= CENÁRIO 2: A SALA",1)
rep("const PTS=[[30,92],[66,122]","const PTS=(SALA?[[8,56],[44,54],[82,50],[84,96],[14,118],[70,92],[62,58]].map(([u,v])=>[RU(u),RV(v)]):[[30,92],[66,122]")
rep("[30,230],[56,146]].map(p=>spot","[30,230],[56,146]]).map(p=>spot")
rep("for(let n=0;n<135;n++){const x=5+R()*(W-10),z=5+R()*(D-10);","for(let n=0;n<(SALA?210:135);n++){const x=5+R()*(W-10),z=5+R()*(D-10);if(SALA&&!inRoom(x,z,3))continue;")
rep("// ================= EVENTOS: aspirador robô e gato =================","if(SALA){ANT.list.forEach(a=>scene.remove(a.g));ANT.list.length=0;for(let i=PICK.length-1;i>=0;i--)if(!inRoom(PICK[i].x,PICK[i].z,1)){scene.remove(PICK[i].g);PICK.splice(i,1)}for(const[a,b]of[[-9,0],[0,2],[10,0]])pickup('marble',SALAX.seat[0]+a,SALAX.seat[1]+b);for(let k=0;k<6;k++)pickup('pc',SALAX.seat[0]-13+k*5,SALAX.seat[1]+4)}\n// ================= EVENTOS: aspirador robô e gato =================")
rep("const VAC={phase:'idle',t:75+Math.random()*30","const VAC={phase:'idle',t:SALA?40:75+Math.random()*30")
rep("O aspirador robô entrou no quintal!","O aspirador robô começou a limpar!")
rep("const br=SURF.find(s=>s.kind===T.BRIDGE&&Math.abs(s.cx-45)<1&&Math.abs(s.cz-160)<1);","const cx0=SALA?RU(82.5):45,cz0=SALA?RV(74):160,br=SALA?{}:SURF.find(s=>s.kind===T.BRIDGE&&Math.abs(s.cx-45)<1&&Math.abs(s.cz-160)<1);")
rep("o.x=45;o.z=160;o.dead=false;g.position.set(45,.5,160);","o.x=cx0;o.z=cz0;o.dead=false;g.position.set(cx0,.5,cz0);if(SALA)NAV.dirty=true;")
rep("'🐱 Um gato deitou em cima da régua! Atire perto dele para ele sair'","SALA?'🐱 O gato deitou na passagem do leste! Atire perto dele para ele sair':'🐱 Um gato deitou em cima da régua! Atire perto dele para ele sair'")
rep("lampLight.position.set(82.5,49,7);","lampLight.position.set(...(SALA?lampLight0:[82.5,49,7]));")
rep("function navBuild(){","function navBuild(){const ROK=(x,z)=>!SALA||inRoom(x,z,1);");rep("if(i<2||j<2||i>=W-2||j>=D-2||(g.k<0","if(!ROK(x,z)||i<2||j<2||i>=W-2||j>=D-2||(g.k<0")
rep("const okSpot=(x,z,r)=>","const okSpot=(x,z,r)=>(!SALA||inRoom(x,z,r))&&")
rep("function crater(x,z,r,dep,col){","function crater(x,z,r,dep,col){if(SALA)return;")
# travessias da sala
rep("const CBOX={","const CBOX=SALA?{N:[31,46,180,226],B:[88,97,180,226],S:[107,119,180,226]}:{")
rep("const CROSS={","const CROSS=SALA?{N:{x:38,z:203,n:'por trás da televisão'},B:{x:92.5,z:203,n:'entre o sofá e o pufe'},S:{x:113.5,z:203,n:'pelo lado da luminária'}}:{")
rep("/* ================= BICHOS DO QUINTAL ================= */","const CR0=scene.children.length,CO0=OBS.length;\n/* ================= BICHOS DO QUINTAL ================= */")
rep("/* ================= MUNDOS SALVOS ================= */","if(SALA){scene.children.slice(CR0).forEach(o=>scene.remove(o));OBS.splice(CO0)}\n/* ================= MUNDOS SALVOS ================= */")
rep("function updCritters(dt){","function updCritters(dt){if(SALA)return;")
rep("{let n=0,tries=0;while(n<9&&tries<900)","if(!SALA){let n=0,tries=0;while(n<9&&tries<900)")
rep("function updDoor(dt){","function updDoor(dt){updSala(dt);");rep("DOOR.piv.rotation.y=-DOOR.open*1.5","DOOR.piv.rotation.y=-DOOR.open*1.5*(DOOR.s||1)")
# chefão
rep("// base do super tanque: tabuleiro",DJ+"// base do super tanque: tabuleiro")
rep("const st=makeSuperTank();","const st=SALA?makeDino():makeSuperTank();")
rep("name:'Super tanque',mobile:true","name:SALA?'Dinossauro robô':'Super tanque',mobile:true")
rep("return BOSS.HP[Object.keys(DIFF).find(k=>DIFF[k]===DF)]||120}","return(BOSS.HP[Object.keys(DIFF).find(k=>DIFF[k]===DF)]||120)*(SALA?1.25:1)}")
rep("banner('SUPER TANQUE!'","banner(BN.toUpperCase()+'!'");rep("banner('SUPER TANQUE DERROTADO!'","banner(BN.toUpperCase()+' DERROTADO!'");rep("Falta o super tanque!'","Falta o '+BN+'!'")
rep("'Derrube o forte de almofadas e o super tanque'","'Derrube o forte de almofadas e o '+BN")
# vitória
rep("VICT.light.position.set(60,DECK.y+24,7)","VICT.light.position.set(SALA?118:60,DECK.y+24,SALA?157:7)")
rep("confetti(DECK.x0+3,26,1);confetti(DECK.x1-3,26,-1);","if(SALA){confetti(86,157,1);confetti(116,157,-1)}else{confetti(DECK.x0+3,26,1);confetti(DECK.x1-3,26,-1)}")
rep("firework(60+rnd(-26,26),DECK.y+rnd(16,28),rnd(14,34),VICT.fw)","firework((SALA?98:60)+rnd(-20,20),DECK.y+rnd(16,28),(SALA?146:14)+rnd(0,20),VICT.fw)")
rep("a=-.5+t*.06,R=56,tx=60,ty=DECK.y+16,tz=14,","a=(SALA?-1.05:-.5)+t*.06,R=SALA?48:56,tx=SALA?112:60,ty=DECK.y+(SALA?12:16),tz=SALA?157:14,")
rep("'A porta abriu: lá dentro da casa é a próxima fase'","SALA?'A porta da cozinha abriu!':'A porta abriu: vamos entrar na casa!'")
rep("$('#ovT').textContent='🏆 Vocês venceram o quintal! A porta abriu';","{const c=loadCamp()||{};c.done=Object.assign(c.done||{},{[SCN]:1});c.up={...UP};c.aup=ALLY.map(a=>({...a.up}));c.mbs=Math.min(12,mbs);try{localStorage.setItem('tq_camp',JSON.stringify(c))}catch(e){}}$('#ovT').textContent=SALA?'🏆 Vocês venceram a sala!':'🏆 Vocês venceram o quintal! A porta abriu';")
rep("""<p class="small">Próxima fase: dentro da casa. Ela vem na próxima versão!</p>'+endButtons();""","""<p class="small">'+(SALA?'A próxima fase é a cozinha. Ela ainda vai ser feita!':'O tanque e as armas entram na casa com todas as melhorias. O exército recomeça.')+'</p>'+(SALA?'':'<button class="btn" id="nextS">Entrar na sala</button> ')+endButtons();if($('#nextS'))$('#nextS').onclick=()=>goScn('sala',Object.keys(DIFF).find(k=>DIFF[k]===DF)+','+allyN);""")
# tela de início: escolher cenário
rep("<em>o quintal</em></div>'+","<em>'+SCNN[SCN]+'</em></div>'+")
rep("""'<div class="picks"><div class="pk"><span>Ajudantes</span>""","""'<div class="picks"><div class="pk"><span>Cenário</span><button class="scn'+(SALA?'':' on')+'" data-s="quintal">Quintal</button><button class="scn'+(SALA?' on':'')+'" data-s="sala">Sala</button></div><div class="pk"><span>Ajudantes</span>""")
rep("$('#ovB').addEventListener('click',e=>{const wv=","$('#ovB').addEventListener('click',e=>{const sc=e.target.closest('.scn');if(sc){if(sc.dataset.s!==SCN)goScn(sc.dataset.s);return}const wv=")
s=s.replace(".wav{height:42px",".scn,.wav{height:42px").replace(".wav.on{background:#ffc93c}",".scn.on,.wav.on{background:#ffc93c}\n@media (max-height:360px){.start .picks{gap:4px}.start .title{transform:scale(.8) rotate(-2deg);transform-origin:0 0;margin-bottom:-34px}.start .pk button:not(.dif){height:34px}.start .hlp{width:34px}}")
# começo da batalha: melhorias da campanha, inimigos mais fortes na casa
rep("function startGame(m){","function startGame(m){if(SALA&&m==='battle'&&!LOADW0){for(const k in DIFF){DIFF[k].hp+=1;DIFF[k].capM+=1}const c=loadCamp();if(c&&c.up){Object.assign(UP,c.up);PL.max=6+(UP.armor||0);VEH.tank.max=PL.max;mbs+=c.mbs||0;setTimeout(()=>{ALLY.forEach((a,i)=>{if(c.aup&&c.aup[i]){a.up={...c.aup[i]};a.max=6+(a.up.armor||0);a.mhp=a.max;a.hp=a.max}})},0)}updRes()}\n  ")
rep("let WAVES=false;","let LOADW0=false;let WAVES=false;")
rep("if(r){DF=DIFF[r.diff]||DIFF.normal;","if(r){LOADW0=true;DF=DIFF[r.diff]||DIFF.normal;")
rep("function openWorld(id){try{","function openWorld(id){try{const w=JSON.parse(localStorage.getItem('tq_w_'+id)||'{}');sessionStorage.setItem('tq_scn',w.scn||'quintal');")
rep("const r={v:1,mapv:MAPV,","const r={v:1,scn:SCN,mapv:MAPV,");rep("L.unshift({id,name:nm,mode:MODE,","L.unshift({id,name:nm,scn:SCN,mode:MODE,")
# minimapa
rep("mc.fillStyle='#3d7f2a';mc.fillRect(0,0,M,M);","mc.fillStyle=SALA?'#4a382b':'#3d7f2a';mc.fillRect(0,0,M,M);")
rep("const cx=mmFull?W/2:tank.x,cz=mmFull?D/2:tank.z;","const cx=mmFull?(SALA?75:W/2):tank.x,cz=mmFull?(SALA?192:D/2):tank.z;")
rep("reveal(tank.x,tank.z,16);updRes();","if(SALA){const c=mmB.getContext('2d');c.fillStyle='#4a382b';c.fillRect(0,0,W,D);c.fillStyle='#c89a63';c.fillRect(30,130,90,125);c.fillStyle='#a93b3b';c.fillRect(RU(16),RV(89),46,33);for(const o of OBS)if(o.fixed&&o.name!=='Parede'){c.fillStyle='#5b6f8a';if(o.c){c.beginPath();c.arc(o.x,o.z,o.r,0,7);c.fill()}else c.fillRect(o.x-o.hw,o.z-o.hd,o.hw*2,o.hd*2)}c.fillStyle='#4c7fb8';c.fillRect(RU(16),RV(62),42,22)}\nreveal(tank.x,tank.z,16);updRes();")
# cavar dentro de casa não
rep("function dumpAction(){","function dumpAction(){if(SALA){toast('Aqui dentro o chão é de madeira: não dá para cavar');return}")
rep("window.__dbg={","window.__dbg={SALAX,inRoom,goScn,startVictory,get SCN(){return SCN},")
rep("coletor(PTS[5],'e');coletor(PTS[6],'e');","(SALA?PTS.slice().sort((a,b)=>Math.hypot(a.x-B2.x,a.z-B2.z)-Math.hypot(b.x-B2.x,b.z-B2.z)).slice(0,2):[PTS[5],PTS[6]]).forEach(q=>coletor(q,'e'));")
# câmera sobe sozinha quando um móvel tapa o tanque
rep("const portrait=SH>SW,el=camEl,vf=","const portrait=SH>SW;if(SALA)SALAX.lift+=(camFree()-SALAX.lift)*Math.min(1,dt*7);const el=Math.min(1.3,camEl+(SALA?SALAX.lift:0)),vf=")
rep("function placeCam(dt){","""const CBX=[[46,192,88,199,24],[46,199,88,215,13.5],[30,216,41.5,251,13],[32,218,35.5,249,32],[96.5,196.5,107.5,207.5,8],[75,130,86,137,47],[109.5,244,118,252,14]];
function segBox(ax,ay,az,bx,by,bz,B){let t0=0,t1=1;const d=[bx-ax,by-ay,bz-az],o=[ax,ay,az],lo=[B[0],0,B[1]],hi=[B[2],B[4],B[3]];for(let k=0;k<3;k++){if(Math.abs(d[k])<1e-6){if(o[k]<lo[k]||o[k]>hi[k])return false;continue}let a=(lo[k]-o[k])/d[k],b=(hi[k]-o[k])/d[k];if(a>b){const q=a;a=b;b=q}t0=Math.max(t0,a);t1=Math.min(t1,b);if(t0>t1)return false}return true}
function camFree(){const tx=camT.x,ty=tank.y+1.6,tz=camT.z,vf=camera.fov*Math.PI/360,hf=Math.atan(Math.tan(vf)*camera.aspect);for(let e=camEl;e<1.3;e+=.09){const D0=Math.max(44*zoom/2/Math.tan(hf),14)*(e<.6?.8:1),h=Math.cos(e)*D0,x=tx+Math.sin(camYaw)*h,z=tz+Math.cos(camYaw)*h,y=tank.y+Math.sin(e)*D0;if(!CBX.some(B=>segBox(x,y,z,tx,ty,tz,B)))return e-camEl}return 1.3-camEl}
function placeCam(dt){""")
rep("function applyTOD(m){TOD=m;const c=TODS[m];","if(SALA){Object.assign(TODS.day,{si:.82,hi:.6,sun:'#ffefd8',gnd:'#8a7458'});TODS.dusk.si=.9}\nfunction applyTOD(m){TOD=m;const c=TODS[m];")
rep("#jh{position:fixed;","body.cine #jh{display:none}#jh{position:fixed;")
rep("e.src=I3[e.dataset.i]","e.src=I3[SALA&&e.dataset.i==='boss'&&I3.dino?'dino':e.dataset.i]")
import base64,os
if os.path.exists('/home/claude/icons/dino.webp'):rep('const I3={','const I3={"dino":"data:image/webp;base64,'+base64.b64encode(open('/home/claude/icons/dino.webp','rb').read()).decode()+'",')
# entrar na sala já começa a batalha
rep("{let id=null;try{id=sessionStorage.getItem('tq_load')","{let g=null;try{g=sessionStorage.getItem('tq_go');sessionStorage.removeItem('tq_go')}catch(e){}\n if(g&&!sessionStorage.getItem('tq_load')){const q=g.split(',');DF=DIFF[q[0]]||DIFF.normal;allyN=+q[1]||0;startGame('battle')}}\n{let id=null;try{id=sessionStorage.getItem('tq_load')")
# melhorias guardadas nunca diminuem
rep("c.up={...UP};c.aup=ALLY.map(a=>({...a.up}));","{const o=c.up||{};c.up={...UP};for(const k in o)if(typeof o[k]==='number'&&o[k]>(c.up[k]||0))c.up[k]=o[k]}if(ALLY.length)c.aup=ALLY.map(a=>({...a.up}));")
rep("Toque no chão do quintal","Toque no chão")
s=s.replace("reaparecem pelo quintal","reaparecem pelo chão").replace("Estão soltas pelo quintal","Estão soltas pelo chão").replace("toque para ver o quintal inteiro","toque para ver o mapa inteiro")
rep("'🐕 O cachorro caramelo saiu para o quintal! Cuidado","'🐕 O cachorro caramelo '+(SALA?'entrou na sala':'saiu para o quintal')+'! Cuidado")
rep("<title>Tanques de Brinquedo: o quintal</title>","<title>Tanques de Brinquedo</title>")
open('/home/claude/game/index.html','w').write(s);print(len(s))
