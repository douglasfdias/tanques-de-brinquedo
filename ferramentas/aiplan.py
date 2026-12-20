import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
# oponente esperto: força cada plano e confere se o computador faz o que o plano diz
p,b,pg,errs=start(sys.argv[1],mode='battle',helpers=0,render_every=1000)
pg.wait_for_timeout(800)
def run(js,ms):return pg.evaluate("(ms)=>new Promise(res=>{"+js+";setTimeout(()=>res(window.__r()),ms)})",ms)
out={}
# 3) sabotar: vocês com 3 coletores
out['sabotar']=run("""const d=__dbg,A=d.AI;let n=0;for(const p of d.PTS){if(!p.owner&&n<3){d.coletor(p,'p');n++}}A.money=200;A.plan='sabotar';A.rdT=0;A.engT=0;d.applyPlan(.016);
 window.__r=()=>({raid:A.list.filter(o=>!o.dead&&o.raid).length,colsVoces:d.PTS.filter(p=>p.owner==='p').length})""",4000)
# 1) fortificar a ponte do oeste
out['fortificar']=run("""const d=__dbg,A=d.AI;d.tank.x=40;d.tank.z=200;A.money=200;A.camp.N=40;A.hits.N=3;A.waveT=999;A.planT=999;d.planAI();A.plan='fortificar';A.planK='N';A.engT=0;d.applyPlan(.016);
 window.__r=()=>({plan:A.plan,outpost:A.outpost.N,engs:A.list.filter(o=>!o.dead&&o.role==='eng').length,muros:d.OBS.filter(o=>o.ewall&&!o.dead).length,torres:d.OBS.filter(o=>o.outpost==='N'&&!o.dead).length,aberta:d.crossOpen('N'),money:Math.round(A.money)})""",60000)
# 2) consertar o forte
out['consertar']=run("""const d=__dbg,A=d.AI,c=d.BOSS.core;c.hp=c.mhp*.4;const h0=c.hp;A.plan='defender';A.engT=0;A.money=200;d.applyPlan(.016);
 window.__r=()=>({antes:Math.round(h0),depois:Math.round(c.hp),max:c.mhp})""",30000)
# 4) quais planos ele escolhe sozinho
out['escolhas']=run("""const d=__dbg,A=d.AI,seen={};for(let i=0;i<40;i++){d.planAI();seen[A.plan]=(seen[A.plan]||0)+1}window.__r=()=>seen""",100)
print(json.dumps(out,ensure_ascii=False,indent=1));print('erros',errs[:3]);b.close();p.stop()
