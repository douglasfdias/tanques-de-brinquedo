p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:110]); s=s.replace(a,b)

n=s.count("$('#ov').hidden=false"); s=s.replace("$('#ov').hidden=false","showOv()"); print('showOv x',n)
s=s.replace("'▶ Continuar'","'Continuar'")

# ---------- botão construir, chão ----------
rep("$('#bb').textContent=building?'✓ Pronto':'🔨 Construir';","$('#bb').querySelector('em').textContent=building?'Pronto':'Construir';")
rep("$('#ter').textContent=ti[0]+' '+ti[1]+(ti[3]?' · '+ti[3]:'');$('#ter').className='chip ter'+","$('#ter').textContent=ti[1]+(ti[3]?' · '+ti[3]:'');$('#ter').className='ter'+")
rep("$('#baseBar').style.background=BASEO&&BASEO.hp<BASEO.maxhp*.35?'#ff5a4e':'#5ccb3a'}","$('#baseBar').style.background=BASEO&&BASEO.hp<BASEO.maxhp*.35?'linear-gradient(#FF9A8C,#E63B2E)':''}")

# ---------- avisos: balão (dicas) e faixa grande (momentos importantes) ----------
rep("let toastT=0;function toast(m){",
"""let bannerT=0;function banner(t,sub,cls){$('#bnT').textContent=t;$('#bnS').textContent=sub||'';const b=$('#banner');b.className='on'+(cls?' '+cls:'');bannerT=2.2}
let toastT=0;function toast(m){""")
rep("const FT=[];function ft(txt,x,z,col){const e=document.createElement('div');e.className='ft';e.textContent=txt;e.style.color=col||'#fff';",
    "const FT=[];function ft(txt,x,z,col,cls){const e=document.createElement('div');e.className='ft'+(cls?' '+cls:'');e.textContent=txt;if(col)e.style.color=col;")
rep("  if(toastT>0){toastT-=dt;if(toastT<=0)$('#toast').classList.remove('on')}",
    "  if(toastT>0){toastT-=dt;if(toastT<=0)$('#toast').classList.remove('on')}\n  if(bannerT>0){bannerT-=Math.min(rdt,.1);if(bannerT<=0)$('#banner').className=''}")
# POW! quando algo grande explode
rep("boom(o.x,y,o.z,12);debris(","boom(o.x,y,o.z,12);if(Math.hypot(o.x-camT.x,o.z-camT.z)<26)ft(['POW!','BUM!','CABUM!','CRASH!'][(Math.random()*4)|0],o.x,o.z,null,'pow');debris(")
# faixas grandes
rep("AI.arrow=CROSS[r];AI.arrowT=8;AI.warn10=false;","AI.arrow=CROSS[r];AI.arrowT=8;AI.warn10=false;banner('ONDA '+AI.waveN+'!',size+' tanques '+CROSS[r].n);")
rep("toast(op?'🌉 Dá para passar '+CROSS[k].n+' de novo':'🌊 Agora não dá mais para passar '+CROSS[k].n)","banner(op?'PASSAGEM ABERTA':'PASSAGEM CORTADA',(op?'Dá para passar ':'Não dá mais para passar ')+CROSS[k].n,op?'good':'blue')")
rep("toast('🏰 Base nível 2! Área maior, Máquina e Binóculo liberados');","banner('BASE NÍVEL 2!','Área maior, Máquina e Binóculo liberados','good');")

# ---------- ribbon da onda ----------
rep("  mmT-=dt;if(mmT<=0){mmT=.15;drawMM()}",
"""  mmT-=dt;if(mmT<=0){mmT=.15;drawMM();
    const wv=$('#wave');if(MODE==='battle'&&!won){wv.hidden=false;const s2=Math.max(0,Math.ceil(AI.waveT)),en=AI.list.filter(o=>!o.dead&&o.role==='attack').length;
      $('#wvN').textContent=en?'ONDA '+AI.waveN:'ONDA '+(AI.waveN+1);$('#wvT').textContent=en?'':(Math.floor(s2/60)+':'+String(s2%60).padStart(2,'0'));$('#wvE').textContent=en?en+(en>1?' inimigos':' inimigo'):'próximo ataque'}else wv.hidden=true}""")

# ---------- minimapa redondo: perto do tanque, girando com a câmera; toque = quintal inteiro ----------
rep("const mm=$('#mm'),mc=mm.getContext('2d');\nfunction drawMM(){const s=mm.width/W;mc.imageSmoothingEnabled=false;mc.drawImage(mmB,0,0,mm.width,mm.height);mc.globalAlpha=.85;mc.drawImage(fogC,0,0,mm.width,mm.height);mc.globalAlpha=1;",
"""const mm=$('#mm'),mc=mm.getContext('2d');let mmFull=false;
$('#mmw').addEventListener('click',e=>{if(e.target.closest('.gb'))return;mmFull=!mmFull;drawMM()});
const CMP=[['cN',0,-1],['cL',1,0],['cS',0,1],['cO',-1,0]];let cmpYaw=null;
function drawCmp(){if(cmpYaw!==null&&Math.abs(cmpYaw-camYaw)<.002)return;cmpYaw=camYaw;const c=Math.cos(camYaw),sn=Math.sin(camYaw),R2=$('#mmw').offsetWidth/2-8;
  for(const[id,x,y]of CMP){const el=$('#'+id);el.style.transform='translate('+(x*c-y*sn)*R2+'px,'+(x*sn+y*c)*R2+'px)'}}
function drawMM(){const M=mm.width,VR=mmFull?100:44,sc=M/2/VR;mc.setTransform(1,0,0,1,0,0);mc.fillStyle='#3d7f2a';mc.fillRect(0,0,M,M);
  // centro: o tanque (ou o meio do quintal); gira junto com a câmera, então "para cima" no minimapa é para a frente na tela
  const cx=mmFull?W/2:tank.x,cz=mmFull?D/2:tank.z;mc.setTransform(sc,0,0,sc,M/2,M/2);mc.rotate(camYaw);mc.translate(-cx,-cz);const s=1;
  mc.imageSmoothingEnabled=false;mc.drawImage(mmB,0,0,W,D);mc.globalAlpha=.85;mc.drawImage(fogC,0,0,W,D);mc.globalAlpha=1;mc.lineWidth=1.6/sc*2;
  const dot=(x,y,r,f,st)=>{mc.beginPath();mc.arc(x,y,r/sc*2,0,7);mc.fillStyle=f;mc.fill();if(st){mc.strokeStyle=st;mc.lineWidth=1.4/sc*2;mc.stroke()}};""")
s=s.replace("mc.strokeStyle='rgba(255,255,255,.5)';mc.lineWidth=1.5;territories()","mc.strokeStyle='rgba(255,255,255,.55)';territories()")
rep("if(p.newT>0){p.newT-=.15;mc.strokeStyle='#7fe8ff';mc.lineWidth=2;mc.beginPath();mc.arc(p.x*s,p.z*s,5+(performance.now()/90%10),0,7);mc.stroke()}if(p.newT>0||EXP[(p.z|0)*W+(p.x|0)]){mc.fillStyle='#7fe8ff';mc.beginPath();mc.arc(p.x*s,p.z*s,3.5,0,7);mc.fill()}",
    "if(p.newT>0){p.newT-=.15;mc.strokeStyle='#7fe8ff';mc.beginPath();mc.arc(p.x,p.z,(5+(performance.now()/90%10))/sc*2,0,7);mc.stroke()}if(p.newT>0||EXP[(p.z|0)*W+(p.x|0)])dot(p.x,p.z,3.5,'#7fe8ff','#2B1A0E')")
rep("ALLY.forEach(a=>{if(a.dead)return;mc.fillStyle=a.idx?'#b48bff':'#4fe0b0';mc.strokeStyle='#0f1530';mc.lineWidth=2;mc.beginPath();mc.arc(a.x*s,a.z*s,4.5,0,7);mc.fill();mc.stroke()});",
    "ALLY.forEach(a=>{if(!a.dead)dot(a.x,a.z,4.5,a.idx?'#b48bff':'#3fe0b0','#2B1A0E')});")
rep("PTS.forEach(p=>{mc.fillStyle=p.owner==='p'?'#3a7bd5':p.owner==='e'?'#ff3a3a':'#ffd23f';mc.strokeStyle='#0f1530';mc.lineWidth=2;mc.beginPath();mc.arc(p.x*s,p.z*s,5,0,7);mc.fill();mc.stroke()});",
    "PTS.forEach(p=>dot(p.x,p.z,5,p.owner==='p'?'#1E6FD9':p.owner==='e'?'#ff3a3a':'#ffd23f','#2B1A0E'));")
rep("OBS.forEach(o=>{if(!o.dead&&o.team==='e'&&o.hp&&EXP[(o.z|0)*W+(o.x|0)]){mc.fillStyle='#ff3a3a';mc.fillRect(o.x*s-3,o.z*s-3,6,6)}});",
    "OBS.forEach(o=>{if(!o.dead&&o.team==='e'&&o.hp&&!o.mobile&&EXP[(o.z|0)*W+(o.x|0)]){const r=3/sc*2;mc.fillStyle='#ff3a3a';mc.fillRect(o.x-r,o.z-r,2*r,2*r)}});")
rep("mc.fillStyle=o.role==='builder'||o.role==='bridge'?'#ff9a3d':'#ff2a2a';mc.strokeStyle='#ffffff';mc.lineWidth=1.5;mc.beginPath();mc.arc(o.x*s,o.z*s,4,0,7);mc.fill();mc.stroke()});if(AI.arrowT>0&&Math.floor(performance.now()/250)%2){const a=AI.arrow;mc.strokeStyle='#ff2a2a';mc.lineWidth=4;mc.beginPath();mc.arc(a.x*s,a.z*s,14,0,7);mc.stroke()}}",
    "dot(o.x,o.z,4.5,o.role==='builder'||o.role==='bridge'?'#ff9a3d':'#ff2a2a','#fff')});if(AI.arrowT>0&&Math.floor(performance.now()/250)%2){const a=AI.arrow;mc.strokeStyle='#ff2a2a';mc.lineWidth=3.5/sc*2;mc.beginPath();mc.arc(a.x,a.z,14/sc*2,0,7);mc.stroke()}}")
rep("mc.fillStyle='#ffffff';mc.fillRect(B1.x*s-5,B1.z*s-4,10,8);mc.fillStyle='#ff3a3a';mc.beginPath();mc.arc(B2.x*s,B2.z*s,7,0,7);mc.fill();mc.strokeStyle='#fff';mc.lineWidth=2;mc.stroke();\n  mc.save();mc.translate(tank.x*s,tank.z*s);mc.rotate(-tank.head);mc.fillStyle='#ffd23f';mc.strokeStyle='#0f1530';mc.lineWidth=2;mc.beginPath();mc.moveTo(9,0);mc.lineTo(-6,-6);mc.lineTo(-3,0);mc.lineTo(-6,6);mc.closePath();mc.fill();mc.stroke();mc.restore()}",
    "{const u=2/sc;mc.fillStyle='#E8C792';mc.strokeStyle='#2B1A0E';mc.lineWidth=1.6*u;mc.fillRect(B1.x-5*u,B1.z-4*u,10*u,8*u);mc.strokeRect(B1.x-5*u,B1.z-4*u,10*u,8*u);dot(B2.x,B2.z,7,'#ff3a3a','#fff');\n  mc.save();mc.translate(tank.x,tank.z);mc.rotate(-tank.head);mc.scale(u*1.15,u*1.15);mc.fillStyle='#FFD23F';mc.strokeStyle='#2B1A0E';mc.lineWidth=2;mc.beginPath();mc.moveTo(9,0);mc.lineTo(-6,-6);mc.lineTo(-3,0);mc.lineTo(-6,6);mc.closePath();mc.fill();mc.stroke();mc.restore()}mc.setTransform(1,0,0,1,0,0)}")
rep("  showJoy($('#jm'),sticks.m);showJoy($('#ja'),sticks.a);updBars();",
    "  showJoy($('#jm'),sticks.m);showJoy($('#ja'),sticks.a);$('#fireB').classList.toggle('off',!!sticks.a||building);drawCmp();updBars();")

# ---------- toque rápido no lado direito: atira para onde o canhão aponta ----------
rep("  if(tp&&building&&performance.now()-tp.t<350&&Math.hypot(e.clientX-tp.x,e.clientY-tp.y)<14)tryPlace(e.clientX,e.clientY);",
    "  if(tp&&building&&performance.now()-tp.t<350&&Math.hypot(e.clientX-tp.x,e.clientY-tp.y)<14)tryPlace(e.clientX,e.clientY);\n  else if(tp&&!building&&tp.x>=SW/2&&performance.now()-tp.t<260&&Math.hypot(e.clientX-tp.x,e.clientY-tp.y)<14)tapFire=true;")
rep("const sticks={},taps={},keys={},mouse={on:false,down:false,x:0,y:0};","const sticks={},taps={},keys={},mouse={on:false,down:false,x:0,y:0};let tapFire=false;")
rep("  if(keys[' '])fire=true;","  if(keys[' '])fire=true;if(tapFire){tapFire=false;fire=true;if(aim==null)aim=tank.head+tank.tg.rotation.y}")

# ---------- tela inicial (embalagem), pausa, ajustes ----------
STAR='<svg width="40" height="40" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.5 7 .8-5.2 4.8 1.5 7L12 17.6 5.7 21.1l1.5-7L2 9.3l7-.8z" stroke="#2B1A0E" stroke-width="1.6" stroke-linejoin="round"/></svg>'
start_old_start=s.index("const START='")
start_old_end=s.index("\n",start_old_start)
s=s[:start_old_start]+("const STAR='"+STAR+"';\n"
 "const START='<div class=\"box\"><div><div class=\"title\"><span class=\"toy t1\">TANQUES</span><span class=\"toy t2\">DE BRINQUEDO</span><em>o quintal</em></div>'+\n"
 " '<div class=\"picks\"><div class=\"pk\"><span>Ajudantes</span><button class=\"hlp\" data-h=\"0\" aria-label=\"Nenhum ajudante\">0</button><button class=\"hlp on\" data-h=\"1\" aria-label=\"1 ajudante\">1</button><button class=\"hlp\" data-h=\"2\" aria-label=\"2 ajudantes\">2</button></div>'+\n"
 " '<div class=\"pk\"><span>Dificuldade</span><button class=\"dif\" data-d=\"facil\" aria-label=\"Fácil\">'+STAR+'</button><button class=\"dif on\" data-d=\"normal\" aria-label=\"Normal\">'+STAR+'</button><button class=\"dif\" data-d=\"dificil\" aria-label=\"Difícil\">'+STAR+'</button><b class=\"dname\" id=\"dname\">Normal</b></div></div></div>'+\n"
 " '<div class=\"tags\"><button class=\"mode bt\" data-m=\"battle\"><svg width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"#fff\" stroke-width=\"2.4\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M14.5 17.5L3 6V3h3l11.5 11.5\"/><path d=\"M13 19l6-6M16 16l4 4M19 21l2-2\"/></svg><span class=\"toy\">BATALHA</span>Defenda a caixa e pegue a bandeira</button>'+\n"
 " '<button class=\"mode ex\" data-m=\"explore\"><svg width=\"24\" height=\"24\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"#2B1A0E\" stroke-width=\"2.4\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M15.5 8.5l-2 5-5 2 2-5z\"/></svg><span class=\"toy\">EXPLORAR</span>Passeie, junte e construa à vontade</button>'+\n"
 " '<div class=\"small2\"><button class=\"pill\" data-v=\"help\">Como jogar</button><button class=\"pill\" data-v=\"set\" aria-label=\"Ajustes\">Ajustes</button></div></div></div>';\n"
 "let ovView='start';\n"
 "function showOv(){$('#ov').classList.remove('start');$('#ov').hidden=false}\n"
 "function showStart(){ovView='start';$('#ov').classList.add('start');$('#ov').hidden=false;$('#ovB').innerHTML=START;$('#blurT').hidden=true;$('#go').hidden=true;markDiff()}\n"
 "function showSub(v){$('#ov').classList.remove('start');$('#ovT').textContent=v==='help'?'Como jogar':v==='set'?'Ajustes':'Pausa';\n"
 "  $('#ovB').innerHTML=v==='help'?HELP:v==='pause'?'<div class=\"small2\" style=\"justify-content:flex-start;margin:4px 0 8px\"><button class=\"pill\" data-v=\"help\">Como jogar</button><button class=\"pill\" data-v=\"menu\">Menu inicial</button></div>':'';\n"
 "  $('#blurT').hidden=!(v==='set'||v==='pause');$('#go').hidden=false;$('#go').textContent=startT?'Continuar':'Voltar';ovView=v;$('#ov').hidden=false}\n"
 "function markDiff(){const k=['facil','normal','dificil'],i=k.indexOf(Object.keys(DIFF).find(q=>DIFF[q]===DF));document.querySelectorAll('.dif').forEach((b,j)=>{b.classList.toggle('lit',j<=i);b.classList.toggle('on',j===i)});const dn=$('#dname');if(dn)dn.textContent=DF.n;\n"
 "  document.querySelectorAll('.hlp').forEach(b=>b.classList.toggle('on',+b.dataset.h===allyN))}")+s[start_old_end:]
rep("$('#ovB').innerHTML=START;$('#go').hidden=true;","showStart();")
rep("const d=e.target.closest('.dif');if(d){DF=DIFF[d.dataset.d];document.querySelectorAll('.dif').forEach(b=>b.classList.toggle('on',b===d));return}",
    "const d=e.target.closest('.dif');if(d){DF=DIFF[d.dataset.d];markDiff();return}const pv=e.target.closest('[data-v]');if(pv){const v=pv.dataset.v;if(v==='menu'){location.reload();return}showSub(v);return}")
rep("function startGame(m){initAudio();MODE=m;$('#ov').hidden=true;","function startGame(m){initAudio();MODE=m;$('#ov').hidden=true;$('#ov').classList.remove('start');")
rep("$('#helpB').addEventListener('click',()=>{if(won)return;$('#ovT').textContent='🧸 Como jogar';$('#ovB').innerHTML=HELP;$('#go').hidden=false;$('#go').textContent='Continuar';$('#blurT').hidden=false;showOv();paused=true});",
    "$('#helpB').addEventListener('click',()=>{if(won||!startT)return;showSub('pause');paused=true});")
rep("$('#go').addEventListener('click',()=>{initAudio();$('#ov').hidden=true;",
    "$('#go').addEventListener('click',()=>{initAudio();if(!startT){showStart();return}$('#ov').hidden=true;")
rep("if(m==='battle'){$('#hpC').hidden=false;$('#baseC').hidden=false;PL.hp=PL.max;updHP();updBase();AI.waveT=DF.first;navBuild();for(let i=0;i<allyN;i++)spawnAlly(i);if(allyN){$('#allyC').hidden=false;updAllyC()}toast('⚔️ Batalha ('+DF.n+')! O primeiro ataque vem em '+DF.first+' s. Preparem a defesa!')}}",
    "if(m==='battle'){$('#hpC').hidden=false;$('#baseC').hidden=false;PL.hp=PL.max;updHP();updBase();AI.waveT=DF.first;navBuild();for(let i=0;i<allyN;i++)spawnAlly(i);if(allyN){$('#allyC').hidden=false;updAllyC()}banner('BATALHA!','Dificuldade '+DF.n+'. O 1º ataque vem em '+DF.first+' s')}else banner('EXPLORAR','Passeie, junte pecinhas e construa','good')}")
# texto de ajuda: controles novos
s=s.replace("<li><b>Câmera:</b> ⟲ ⟳ giram a vista, 🔍 aproxima, afasta ou mostra a vista panorâmica. O controle acompanha a câmera.</li>",
 "<li><b>Câmera:</b> as setas verdes do minimapa giram a vista; o botão <b>Câmera</b> aproxima, afasta ou mostra a vista panorâmica. A bússola e o minimapa giram junto. Toque no minimapa para ver o quintal inteiro.</li><li><b>Tiro:</b> arraste o polegar direito para mirar (quanto mais puxa, mais longe) ou dê um toque rápido no lado direito para atirar para onde o canhão aponta.</li>")
s=s.replace("<li><b>Polegar esquerdo:</b> dirigir. <b>Direito:</b> mirar e atirar.</li>","<li><b>Polegar esquerdo:</b> dirigir. <b>Direito:</b> mirar e atirar.</li><li><b>Água:</b> rasa deixa lento; funda (azul-escura) ninguém atravessa. Tiro no chão abre buraco; tiro de novo na poça deixa funda. Buraco encostado no rio enche na hora: dá para cortar as passagens. Quem estiver em cima afunda!</li>")
s=s.replace("const CAML=[[1,0,'🔍 Câmera normal'],[.72,-.14,'🔍 Câmera perto'],[1.4,.06,'🔍 Câmera longe'],[1.25,-.6,'🎥 Panorâmica: olhe o quintal de lado (gire com ⟲ ⟳)']];",
            "const CAML=[[1,0,'Câmera normal'],[.72,-.14,'Câmera perto'],[1.4,.06,'Câmera longe'],[1.25,-.6,'Panorâmica: olhe o quintal de lado (gire com as setas verdes)']];")
open(p,'w').write(s); print('ok')
