p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:110]); s=s.replace(a,b)
rep("const PL={hp:6,max:6,dead:0,inv:0};","const PL={hp:6,max:6,dead:0,inv:0};\n"+open('/home/claude/tools/veh.js').read())
# HTML: botão de contexto, medidor de carga, janela da garagem
rep('<button class="cb pe" id="camZ"','<button class="cb pe" id="vehB" hidden aria-label="Garagem ou entrar no veículo"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#2B1A0E" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-6 9 6v9H3z"/><path d="M7 20v-6h10v6"/></svg><em>Garagem</em></button>\n    <button class="cb pe" id="camZ"')
rep("#camZ{right:72px;bottom:118px;","#vehB{right:6px;bottom:122px;width:46px;height:46px;background:radial-gradient(circle at 35% 30%,#FFD0A0,#FF9A3D 60%,#C45F10)}\n#camZ{right:72px;bottom:118px;")
rep('<span class="res" id="baseC" hidden','<span class="res" id="loadC" hidden title="Terra no balde (e no caminhão)"><svg width="22" height="18" viewBox="0 0 22 18" aria-hidden="true"><path d="M2 8h18l-3 8H5z" fill="#b8bcc6" stroke="#2B1A0E" stroke-width="2"/><path d="M4 8c2-5 12-5 14 0" fill="#7a5030" stroke="#2B1A0E" stroke-width="2"/></svg><b id="loadv">0/3</b></span>\n      <span class="res" id="baseC" hidden')
rep('<div class="modal" id="upM" hidden>','<div class="modal" id="garM" hidden>\n  <div class="sheet">\n    <h1>Garagem</h1>\n    <p class="small">Escolha o veículo. O que você deixar fica guardado aqui. Se a garagem cair, os veículos saem com pouca vida.</p>\n    <div id="garL"></div>\n    <button class="btn" id="garX">Fechar</button>\n  </div>\n</div>\n<div class="modal" id="upM" hidden>')
# construção da garagem
rep("  {id:'lvl',i:'⬆️',n:'Subir a base',c:0,d:'mais área'}];","  {id:'garage',i:'🚗',n:'Garagem',c:30,d:'troca de veículo',lv:3},\n  {id:'lvl',i:'⬆️',n:'Subir a base',c:0,d:'mais área'}];")
rep("  if(piece==='bridge'){if(terrH(c.x,c.z)>0)return'A ponte vai sobre a água';",
    "  if(piece==='garage'){if(GAR&&!GAR.dead)return'Vocês já têm uma garagem';if(!inTerr(c.x,c.z))return'Fora da sua área: construa perto da base';if(ground(c.x,c.z).y<0)return'Não dá para construir na água';if(Math.hypot(c.x-tank.x,c.z-tank.z)<4.5)return'Saia de perto: a garagem é grande';if(overlaps(c.x,c.z,3.6))return'Não cabe aqui: precisa de um lugar livre maior';return''}\n  if(piece==='bridge'){if(terrH(c.x,c.z)>0)return'A ponte vai sobre a água';")
rep("  else if(piece==='bino'){","  else if(piece==='garage'){const rot=Math.atan2(-(z-B1.z),x-B1.x),t=garageMesh(x,z,rot);GAR=addObs({x,z,hw:2.7,hd:2.35,rot:-rot,top:t.y+3.8,team:'p',g:t.g,name:'Garagem',hp:30,maxhp:30,isGar:true,rot,debris:['#c9a26b','#e8463a','#f2ede2'],dsize:.6,onDestroy:()=>garageLost()});\n    banner('GARAGEM!','Chegue na porta e toque em Garagem','good');setTimeout(openGar,900)}\n  else if(piece==='bino'){")
rep("hint={repair:","hint={garage:'Toque num lugar livre e grande, dentro da sua área',repair:")
# controles: cavar no lugar de atirar, despejar no lugar do botão Tanque
rep("  if(fire&&tank.cd<=0&&!building){tank.cd=fireCd();","  if(PL.veh==='dig'){digRam(dt);animDig(dt);if(fire&&tank.cd<=0&&!building){tank.cd=.6;digAction(tank.head+tank.tg.rotation.y,rng)}fire=false}\n  if(fire&&tank.cd<=0&&!building){tank.cd=fireCd();")
rep("let sp=maxSp()*TI[ty][2]*Math.max(.6,1-.07*(ANT.biters||0));","let sp=maxSp()*TI[ty][2]*Math.max(.6,1-.07*(ANT.biters||0))*(PL.veh==='dig'?.82:1);")
rep("aimDot.visible=(sticks.a||mouse.down)&&!building&&aim!=null;if(aimDot.visible){const a2=tank.head+tank.tg.rotation.y,ax=tank.x+Math.cos(a2)*rng,az=tank.z-Math.sin(a2)*rng;",
    "aimDot.visible=(sticks.a||mouse.down)&&!building&&aim!=null;if(aimDot.visible){const a2=tank.head+tank.tg.rotation.y,rr=PL.veh==='dig'?clamp(rng*.32,2.6,4.6):rng,ax=tank.x+Math.cos(a2)*rr,az=tank.z-Math.sin(a2)*rr;")
s=s.replace("$('#tb').addEventListener('click',()=>{","$('#tb').addEventListener('click',()=>{if(PL.veh==='dig'){dumpAction();return}",1)
assert "if(PL.veh==='dig'){dumpAction();return}" in s
rep("document.addEventListener('click',e=>{if(e.target.closest('button,.mode'))sfx('click')},true);",
    "document.addEventListener('click',e=>{if(e.target.closest('button,.mode'))sfx('click')},true);\n$('#vehB').addEventListener('click',()=>{if(!vehNear)return;if(vehNear.k==='gar'){openGar();return}const key=vehNear.k,v=VEH[key];if(!v.obs)return;const o=v.obs;leaveCur('parked');takeOver(key,o.x,o.z,o.head||0);toast('Você entrou: '+v.n.toLowerCase())});\n$('#garX').addEventListener('click',closeGar);$('#garL').addEventListener('click',e=>{const d=e.target.closest('[data-dv]'),b=e.target.closest('[data-bv]');if(d)drive(d.dataset.dv);else if(b)buildVeh(b.dataset.bv)});")
# a melhoria de blindagem do 'Seu tanque' vale para o tanque mesmo quando você está em outro veículo
rep("else{PL.max++;if(PL.dead<=0)PL.hp++;updHP()}}updRes();","else if(PL.veh==='tank'){PL.max++;if(PL.dead<=0)PL.hp++;updHP()}else{VEH.tank.max=(VEH.tank.max||PL.max)+1;VEH.tank.hp++}}updRes();")
# morrer em outro veículo: ele se perde e você volta no tanque
rep("if(PL.dead<=0){tank.x=B1.x+6;tank.z=B1.z+1;tank.vx=tank.vz=0;tank.g.visible=true;PL.hp=PL.max;PL.inv=2.5;updHP();toast('🔧 Tanque consertado na base!')}return}",
    "if(PL.dead<=0){if(PL.veh!=='tank'){const lost=VEH[PL.veh];lost.st='none';lost.mdl.g.visible=false;DIG.load=0;const vt=VEH.tank;if(vt.obs){vt.obs.dead=true;vt.obs.gone=true;vt.obs=null}vt.st='driven';setModel('tank');PL.max=vt.max||PL.max;if(TRUCK)TRUCK.home=true;toast('A '+lost.n.toLowerCase()+' foi destruída. Você voltou no tanque')}\n    tank.x=B1.x+6;tank.z=B1.z+1;tank.vx=tank.vz=0;tank.g.visible=true;PL.hp=PL.max;PL.inv=2.5;updHP();if(PL.veh==='tank'&&!VEH.tank.max)VEH.tank.max=PL.max;toast('🔧 Tanque consertado na base!')}return}")
rep("toast('💥 Seu tanque foi atingido! Volta para a base em 4 s')","toast(PL.veh==='tank'?'💥 Seu tanque foi atingido! Volta para a base em 4 s':'💥 A '+VEH[PL.veh].n.toLowerCase()+' foi destruída! Você volta no tanque em 4 s')")
rep("toast('🌊 Seu tanque afundou! Volta para a base em 4 s')","toast(PL.veh==='tank'?'🌊 Seu tanque afundou! Volta para a base em 4 s':'🌊 A '+VEH[PL.veh].n.toLowerCase()+' afundou! Você volta no tanque em 4 s')")
# laço: caminhão, conserto do tanque parado destruído, botão de contexto
rep("if(!paused){t+=dt;updSink(dt);","if(!paused){t+=dt;updSink(dt);updTruck(dt);{const vt=VEH.tank;if(vt.st==='resp'){vt.t-=dt;if(vt.t<=0){vt.hp=vt.max||PL.max;parkObs('tank',B1.x+6,B1.z-4,0);vt.st='parked';toast('🔧 O tanque está pronto ao lado da caixa de sapato')}}}vehT-=dt;if(vehT<=0){vehT=.25;vehScan();if(PL.veh==='dig')vehUI()}")
rep("let lastDraw=0,cleanT=0;","let lastDraw=0,cleanT=0,vehT=0;")
# o tanque do jogador ser estacionado não deve sumir na limpeza (keep:true); obs parado também conta para ajudantes atacarem? não.
s=s.replace("window.__dbg={","window.__dbg={VEH,DIG,get TRUCK(){return TRUCK},get GAR(){return GAR},drive,buildVeh,digAction,dumpAction,moundAt,openGar,closeGar,garageLost,vehScan,get vehNear(){return vehNear},tryPlace,setPiece(p){piece=p},",1)
open(p,'w').write(s); print('ok')
