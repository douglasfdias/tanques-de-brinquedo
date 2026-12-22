import sys,json,time;sys.path.insert(0,'/home/claude/tools')
from harness import start
# batalha sem ondas: mede exército do computador, ataques, alvos e o que acontece com a base. uso: cmdtest.py html dif minutos defesa(0|1)
html,dif,mins,defesa=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4])
p,b,pg,errs=start(html,mode=None,render_every=100000)
pg.evaluate("k=>{document.querySelector('.hlp[data-h=\"0\"]').click();document.querySelector('.dif[data-d=\"'+k+'\"]').click();document.querySelector('.mode[data-m=\"battle\"]').click();window.__simOn=true}",dif)
pg.evaluate("""def=>{const d=__dbg;window.__T0=performance.now();window.__L=[];let seen=new Set(),last=0;
 if(def){d.pcs=400;d.setPiece('tower');for(const[a,r]of[[-1.57,10],[-.9,10],[-2.3,10]])d.tryPlace(0,0,{x:d.B1.x+Math.cos(a)*r,z:d.B1.z+Math.sin(a)*r,y:0});}
 {const o0=d.OBS.length;d.PTS.filter(q=>!q.owner).sort((a,b)=>Math.hypot(a.x-d.B1.x,a.z-d.B1.z)-Math.hypot(b.x-d.B1.x,b.z-d.B1.z)).slice(0,2).forEach(q=>d.coletor(q,'p'))}
 setInterval(()=>{const C=d.AI.c;if(!C)return;for(const q of C.sq)if(!seen.has(q)){seen.add(q);__L.push([Math.round(C.T),q.tg.k,q.n,q.r])}},100)}""",defesa)
t0=time.time()
while time.time()-t0<250:
  pg.wait_for_timeout(3000)
  r=pg.evaluate("()=>{const d=__dbg,C=d.AI.c;return{T:C?Math.round(C.T):0,din:Math.round(d.AI.money),exe:d.AI.list.filter(o=>!o.dead&&(o.resv||o.sq)).length,tot:d.AI.list.filter(o=>!o.dead).length,cap:d.armyCap(),papeis:d.AI.list.filter(o=>!o.dead).map(o=>o.role[0]).join(''),baus:d.PTS.filter(p=>p.owner==='e').length,meus:d.PTS.filter(p=>p.owner==='p').length,base:Math.round(d.OBS.find(o=>o.isBase).hp)+'/'+d.OBS.find(o=>o.isBase).maxhp,mortos:d.AI.kills,fim:d.won||!document.getElementById('ov').hidden}}")
  if r['T']>=mins*60 or r['fim']: break
print(dif,'defesa' if defesa else 'sem defesa',json.dumps(r));print('  ataques [seg,alvo,n,rota]:',json.dumps(pg.evaluate("()=>__L")),errs[:3]);b.close();p.stop()
