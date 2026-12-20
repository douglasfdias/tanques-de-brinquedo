import sys,json,time;sys.path.insert(0,'/home/claude/tools')
from harness import start
# batalha natural de alguns minutos: o jogador passeia (fica na ponte do oeste, depois perto do forte) e registramos os planos do computador
p,b,pg,errs=start(sys.argv[1],mode='battle',helpers=1,render_every=1000)
pg.wait_for_timeout(800)
pg.evaluate("()=>setInterval(()=>{const d=__dbg;d.PL.hp=d.PL.max;if(d.BASEO)d.BASEO.hp=d.BASEO.maxhp},30)")
log=[];t0=time.time();last=None
while time.time()-t0<float(sys.argv[2] if len(sys.argv)>2 else 150):
  pg.wait_for_timeout(2000)
  r=pg.evaluate("""()=>{const d=__dbg,A=d.AI,st=(performance.now()/1000)|0;const ph=(window.__ph=(window.__ph||0)+1);
   if(ph===20){d.tank.x=45;d.tank.z=172}if(ph===45){d.tank.x=124;d.tank.z=130}d.PL.hp=d.PL.max;d.AI.waveT=999;d.AI.list.forEach(o=>{if(o.role==='attack'&&!o.raid)o.dead=true,o.g&&(o.g.visible=false)});if(d.BASEO)d.BASEO.hp=d.BASEO.maxhp;if(ph>20&&ph<45){d.tank.x=45;d.tank.z=170}if(ph>=45){d.tank.x=124;d.tank.z=134}
   return {plan:A.plan,k:A.planK,money:Math.round(A.money),onda:A.waveN,muros:d.OBS.filter(o=>o.ewall&&!o.dead).length,postos:Object.keys(A.outpost).filter(k=>A.outpost[k]===true).join(''),
    torres:d.OBS.filter(o=>o.reinf&&!o.dead).length,baus_e:d.PTS.filter(p=>p.owner==='e').length,unid:A.list.filter(o=>!o.dead).map(o=>o.role[0]).join(''),core:Math.round(d.BOSS.core.hp),ph,campN:Math.round(A.camp.N),tx:Math.round(d.tank.x),tz:Math.round(d.tank.z),pt:Math.round(A.planT),ov:document.getElementById('ovT').textContent+(document.getElementById('ov').hidden?'':'*'),err:(window.__errs||[]).length}}""")
  log.append(r)
print(json.dumps(log,ensure_ascii=False));print('fim',json.dumps(r,ensure_ascii=False));print('erros',errs[:3]);b.close();p.stop()
