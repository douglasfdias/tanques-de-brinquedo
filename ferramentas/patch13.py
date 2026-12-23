import re
s=open('/home/claude/game/v12.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c>=1 and (n==0 or c==n),(c,a[:110]);s=s.replace(a,b)
def cut(a,b,new=''):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rep('<title>Tanques de Brinquedo: teste do HUD novo</title>','<title>Tanques de Brinquedo: o quintal</title>')
# ===== sem aliança =====
cut("  if(MODE==='battle'&&!BOSS.bossDead&&!BOSS.fortDead)h+=PACT?","  $('#bmB').innerHTML=h}")
rep("if(e.target.closest('#bmPact')){makePact();renderBase()}","")
cut("function makePact(){","// atirar de uma arma do super tanque")
cut("  // dica da aliança na 2ª onda","  updBossBar()}")
rep("const wasPact=PACT;PACT=false;","");rep("wasPact&&!BOSS.fortDead?'A aliança acabou: agora é você contra o computador!':","")
cut("  if(wasPact&&!BOSS.fortDead)","checkWin()}\nfunction checkWin")
cut("function sendWave(){if(PACT","  let size=Math.min(DF.max+","function sendWave(){\n")
cut("function enemyTarget(o){if(PACT)","  let best=null,bd=1e9;if(PL.dead<=0)","function enemyTarget(o){\n")
cut("if(PACT&&((a==='p'","return true}\nfunction") if "if(PACT&&((a==='p'" in s and "return true}\nfunction" in s[s.index("if(PACT&&((a==='p'"):][:200] else rep("if(PACT&&((a==='p'&&b==='e')||(a==='e'&&b==='p')))return false;","")
s=re.sub(r"// aliança \(PACT\):[^\n]*\n","",s);rep("let PACT=false;const BSK","const BSK")
rep("tm:{pact:PACT,","tm:{");rep("PACT=!!r.tm.pact;","")
rep(" Na janela da base dá para fazer <b>aliança</b> com o computador contra o super tanque.","")
for a,b in (("if(e.dead||PACT)continue","if(e.dead)continue"),("if(!PACT)for(const e of AI.list)","for(const e of AI.list)"),("&&!PACT&&PL.dead<=0","&&PL.dead<=0"),("&&AI.money>=26&&!PACT","&&AI.money>=26"),("if(!PACT)applyPlan(dt)","applyPlan(dt)"),("if(!PACT&&Math.hypot","if(Math.hypot")):rep(a,b,0)
# ===== ondas: sim ou não =====
rep("  if(PACT){AI.waveT-=dt;if(AI.waveT<=0)sendWave()}else updCmd(dt);","  updEco(dt);if(WAVES){AI.waveT-=dt*(AI.plan==='atacar'?1.15:AI.plan==='defender'?.8:1);if(AI.waveT<=0)sendWave()}else updCmd(dt);")
rep("if(!PACT){o.px=B2.x","if(!WAVES){o.px=B2.x");rep("||!r||PACT)","||!r)")
rep("const newCmd=()=>","let WAVES=false;try{WAVES=localStorage.getItem('tq_wav')==='1'}catch(e){}\nconst newCmd=()=>")
rep("""<div class="pk"><span>Dificuldade</span>""","""<div class="pk"><span>Ataques</span><button class="wav" data-w="0">Livres</button><button class="wav" data-w="1">Em ondas</button></div>'+
 '<div class="pk"><span>Dificuldade</span>""")
rep("$('#ovB').addEventListener('click',e=>{","$('#ovB').addEventListener('click',e=>{const wv=e.target.closest('.wav');if(wv){WAVES=wv.dataset.w==='1';try{localStorage.setItem('tq_wav',WAVES?'1':'0')}catch(_){}markWav();return}")
rep("  document.querySelectorAll('.hlp').forEach(b=>b.classList.toggle('on',+b.dataset.h===allyN))}","  document.querySelectorAll('.hlp').forEach(b=>b.classList.toggle('on',+b.dataset.h===allyN));markWav()}\nfunction markWav(){document.querySelectorAll('.wav').forEach(b=>b.classList.toggle('on',(b.dataset.w==='1')===WAVES))}")
rep("||'normal',allyN,pcs,mbs","||'normal',wav:WAVES?1:0,allyN,pcs,mbs")
rep("if(r){DF=DIFF[r.diff]||DIFF.normal;","if(r){DF=DIFF[r.diff]||DIFF.normal;WAVES=!!r.wav;")
rep('<span class="sb en" id="sEnW">','<b id="sWv" hidden></b><span class="sb en" id="sEnW">')
rep("$('#score').hidden=!on;if(!on)return;","$('#score').hidden=!on;if(!on)return;{const w=$('#sWv'),v=WAVES&&!BOSS.fortDead&&AI.waveT<1e6;w.hidden=!v;if(v){const t=Math.max(0,Math.ceil(AI.waveT));w.textContent=(t/60|0)+':'+String(t%60).padStart(2,'0');w.classList.toggle('hot',t<=10)}}")
# ===== economia: o computador cata o que está no chão, gasta e melhora =====
i=s.index("  // dinheiro sobrando vira melhoria");j=s.index("  C.heal-=dt;if",i);s=s[:i]+s[j:]
rep("function updCmd(dt){","""// catadores: quem está livre busca pecinhas e bolinhas; no Fácil só perto do forte, no Difícil quase no mapa todo
function pickOK(q){return !q.got&&!q.carried&&!(q.skip>AI.c.T)&&!(isDeep(q.x,q.z)&&ground(q.x,q.z).k<0)}
function takePick(o,q){q.got=true;scene.remove(q.g);disposeObj(q.g);if(q.kind==='marble'){AI.mb=(AI.mb||0)+1;AI.got[1]++}else{AI.money+=1;AI.got[0]++}for(let k=0;k<4;k++)part(q.x,q.base,q.z,q.kind==='marble'?'#7fe8ff':'#ffd23f',rnd(-1,1),rnd(1,2.5),rnd(-1,1),.4,4)}
function bestPick(o,maxD){let b=null,bs=0;const thr=PL.dead<=0;for(const q of PICK){if(!pickOK(q)||q.by&&q.by!==o&&!q.by.dead&&q.by.pk===q)continue;const df=Math.hypot(q.x-B2.x,q.z-B2.z);if(df>maxD)continue;const d=Math.hypot(q.x-o.x,q.z-o.z);if(d>70)continue;
    if(DF.smart&&thr&&Math.hypot(q.x-tank.x,q.z-tank.z)<13)continue;let near=0;if(q.kind!=='marble')for(const w of PICK)if(w!==q&&!w.got&&Math.abs(w.x-q.x)<5&&Math.abs(w.z-q.z)<5)near++;const sc=(q.kind==='marble'?9:1.5+near)/(d+9);if(sc>bs){bs=sc;b=q}}return b}
function updEco(dt){const C=AI.c||(AI.c=newCmd());if(WAVES)C.T+=dt;AI.got=AI.got||[0,0];
  // qualquer tanque dele pega o que estiver no caminho
  C.pt=(C.pt||0)-dt;if(C.pt<=0){C.pt=.15;for(const o of AI.list)if(!o.dead)for(const q of PICK)if(!q.got&&!q.carried&&Math.abs(q.x-o.x)<2.1&&Math.abs(q.z-o.z)<2.1&&Math.abs(q.base-o.y)<3)takePick(o,q)}
  C.pk=(C.pk==null?6:C.pk)-dt;if(C.pk<=0){C.pk=[4,2.5,1.5][DF.smart];const live=AI.list.filter(o=>!o.dead),on=live.filter(o=>o.role==='pick').length,mx=[1,2,3][DF.smart],R=[38,75,120][DF.smart],danger=AI.fortHitT>4||PL.dead<=0&&Math.hypot(tank.x-B2.x,tank.z-B2.z)<34;
    if(on<mx&&!danger){const free=live.filter(o=>o.role==='guard');let o=null,q=null,bd=1e9;for(const f of free){const c=bestPick(f,R);if(!c)continue;const d=Math.hypot(c.x-f.x,c.z-f.z);if(d<bd){bd=d;o=f;q=c}}
      if(o){o.role='pick';o.pk=q;q.by=o;o.pT=0}else if(!free.length&&AI.money>=10&&live.length<DF.capM+4&&bestPick({x:B2.x,z:B2.z},R)){AI.money-=10;const n=spawnEnemy('B','guard',{resv:true});n.px=B2.x+rnd(-9,9);n.pz=B2.z+20}}}
  // bolinhas viram blindagem; sem bolinhas, ele paga em pecinhas, que é bem mais caro
  C.inv=(C.inv==null?45:C.inv)-dt;if(C.inv<=0){C.inv=12;const lv=AI.lv||0,m=(DF.smart?3:6)+2*lv,c=150+110*lv;if(lv<[1,3,5][DF.smart]){let ok=false;if((AI.mb||0)>=m){AI.mb-=m;ok=true}else if(AI.money>=c+40){AI.money-=c;ok=true}if(ok){AI.lv=lv+1;toast('🔴 O computador melhorou a blindagem dos tanques dele')}}}}
function updCmd(dt){""")
rep("  else if(o.role==='home'){const F=","""  else if(o.role==='pick'){let q=o.pk;o.pT+=dt;const R=[38,75,120][DF.smart],pn=PL.dead<=0&&Math.hypot(tank.x-o.x,tank.z-o.z)<(DF.smart?11:7),done=()=>{o.pk=null;o.resv=true;if(o.px==null){o.px=B2.x+rnd(-9,9);o.pz=B2.z+20}goHome(o)};
    if(pn&&DF.smart&&o.hp<o.mhp*.5||AI.fortHitT>8)done();
    else{if(!q||!pickOK(q)||o.pT>30){if(q&&!q.got)q.skip=AI.c.T+45;o.pT=0;q=o.pk=bestPick(o,R);if(q)q.by=o}
      if(!q)done();else{const dx=q.x-o.x,dz=q.z-o.z,l=Math.hypot(dx,dz)||1;if(l<4)dir={x:dx/l,z:dz/l};else{dir=fieldDir(field('K'+(q.x|0)+'_'+(q.z|0),q.x,q.z,2),o.x,o.z);if(!dir){q.skip=AI.c.T+60;o.pk=null}}}}}
  else if(o.role==='home'){const F=""")
rep("res=live.filter(o=>o.resv&&o.role==='guard'),army=live.filter(o=>o.resv||o.sq).length;","res=live.filter(o=>o.resv&&(o.role==='guard'||o.role==='pick')),army=live.filter(o=>o.resv||o.sq).length;")
# mais esperto na briga: não fica parado levando tiro e mira onde você vai estar
rep("  // tiro\n  o.cd-=dt;if(T){const a=Math.atan2(-(T.z-o.z),T.x-o.x);","""  if(DF.smart&&T&&T.pl&&hold&&o.role!=='bridge'&&o.role!=='eng'&&o.role!=='builder'){o.st=(o.st||0)-dt;if(o.st<=0){o.st=rnd(.8,1.9);o.sd=Math.random()<.5?1:-1}const l=T.d||1,k=T.d<5?-.8:T.d>10?.5:0,ux=(T.x-o.x)/l,uz=(T.z-o.z)/l;let vx=-uz*o.sd+ux*k,vz=ux*o.sd+uz*k;const v=Math.hypot(vx,vz)||1;const m=DF.smart===2?.8:.55;dir={x:vx/v*m,z:vz/v*m};hold=false}
  if(T&&T.pl&&DF.smart){const f=T.d/20*(DF.smart===2?.85:.45);T.x+=tank.vx*f;T.z+=tank.vz*f}
  // tiro
  o.cd-=dt;if(T){const a=Math.atan2(-(T.z-o.z),T.x-o.x);""")
rep("AI.c=newCmd();AI.lv=0;","AI.c=newCmd();AI.lv=0;AI.mb=0;AI.got=[0,0];")
rep("ai:{n:AI.waveN,k:AI.kills,m:AI.money}","ai:{n:AI.waveN,k:AI.kills,m:AI.money,lv:AI.lv||0,b:AI.mb||0}")
rep("AI.money=r.ai.m;","AI.money=r.ai.m;AI.lv=r.ai.lv||0;AI.mb=r.ai.b||0;")
# ===== toque: andar no canto de baixo à esquerda; o resto é câmera =====
rep("const fx=e.clientX/SW,side=fx<.36?'m':fx>.64?'a':'c';","const side=zoneOf(e.clientX,e.clientY);")
rep("const CAMD={};","const zoneOf=(x,y)=>x<Math.min(SW*.3,270)&&y>SH*.42?'m':x>SW*.68&&y>SH*.24?'a':'c';\nconst CAMD={};")
rep("&&tp.x>=SW*.64)tapFire=true","&&zoneOf(tp.x,tp.y)==='a')tapFire=true")
rep('<div class="joy" id="jm"><i></i></div>','<div id="jh" aria-hidden="true"></div>\n<div class="joy" id="jm"><i></i></div>')
rep("  let L='<div","  let L='<div") if s.count("  let L='<div")==1 else None
# ===== placar e escolha: estilo =====
rep('</style>\n<div class="modal shop" id="upM" hidden>','''#jh{position:fixed;left:calc(max(14px,env(safe-area-inset-left,0px)) + 18px);bottom:calc(env(safe-area-inset-bottom,0px) + 22px);width:92px;height:92px;border-radius:50%;border:2px solid rgba(255,255,255,.4);background:radial-gradient(circle,rgba(255,255,255,.5) 0 18px,rgba(20,16,10,.14) 19px);pointer-events:none;z-index:4}body.atstart #jh,body.bld #jh{display:none}
#sWv{font:400 17px/1 var(--toy);color:#fff;-webkit-text-stroke:3px rgba(20,14,8,.85);paint-order:stroke fill;min-width:36px;text-align:center}#sWv.hot{color:#ff8a6b}
.wav{height:42px;border-radius:21px;background:var(--cream);border:3px solid var(--ink);box-shadow:0 3px 0 var(--ink);font:800 14px var(--body);padding:0 12px;color:var(--ink)}.wav.on{background:#ffc93c}
</style>
<div class="modal shop" id="upM" hidden>''')
rep("<b>Esquerda:</b> dirigir. <b>Centro:</b> arraste","<b>Canto de baixo à esquerda:</b> dirigir. <b>Centro e alto da tela:</b> arraste")
rep("window.__dbg={shoreN,","window.__dbg={updEco,pickup,zoneOf,get WAVES(){return WAVES},set WAVES(v){WAVES=v},shoreN,")
rep('BOSS,makePact,hostile,get PACT(){return PACT},','BOSS,hostile,')
print('PACT restantes:',[m.start() for m in re.finditer('PACT',s)],[s[m.start()-60:m.start()+60] for m in re.finditer('PACT|lian[çc]a',s)][:8])
rep('<h2>Novidades</h2><ul>','<h2>Novidades</h2><ul><li><b>Tela nova:</b> botões com desenhos 3D, vida das três bases no alto e giro livre da câmera.</li><li><b>Ataques livres ou em ondas:</b> escolha na tela inicial.</li><li><b>Computador mais esperto:</b> ele junta pecinhas e bolinhas, melhora os tanques e escolhe quando atacar.</li>')
open('/home/claude/game/index.html','w').write(s)
