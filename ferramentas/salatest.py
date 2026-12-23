import sys,json,time;sys.path.insert(0,'/home/claude/tools')
from harness import start
# sala: caminhos abertos, batalha do computador, rampa do sofá, almofada, vitória, salvar
html=sys.argv[1];dif=sys.argv[2] if len(sys.argv)>2 else 'normal';ondas=sys.argv[3] if len(sys.argv)>3 else '0';mins=float(sys.argv[4]) if len(sys.argv)>4 else 6
p,b,pg,errs=start(html,mode=None,render_every=100000,scn='sala')
pg.evaluate("([k,w])=>{document.querySelector('.hlp[data-h=\"0\"]').click();document.querySelector('.dif[data-d=\"'+k+'\"]').click();document.querySelector('.wav[data-w=\"'+w+'\"]').click();document.querySelector('.mode[data-m=\"battle\"]').click();window.__simOn=true;window.__L=[];window.__out=0;const seen=new Set();setInterval(()=>{const d=__dbg,C=d.AI.c;if(!C)return;for(const q of C.sq)if(!seen.has(q)){seen.add(q);__L.push([Math.round(C.T),q.tg.k,q.n,q.r])}for(const o of d.AI.list)if(!o.dead&&!d.inRoom(o.x,o.z,0))__out++},200)}",[dif,ondas])
print('caminhos',pg.evaluate("()=>{const d=__dbg;d.navBuild();const F=d.field('TT',d.B1.x,d.B1.z-14,3);return{forte:Math.round(F[(178|0)*150+53]),chefe:Math.round(F[180*150+100]),abertas:['N','B','S'].map(k=>d.crossOpen(k))}}"))
# rampa do sofá
r=pg.evaluate("()=>new Promise(res=>{const d=__dbg,t=d.tank;t.x=56;t.z=243;t.head=1.57;t.vx=t.vz=0;d.keys.w=true;let n=0;const f=()=>{n++;if(n>900||t.z<207){d.keys.w=false;res({z:+(t.z-130).toFixed(1),y:+t.y.toFixed(1)})}else setTimeout(f,5)};f()})");print('subiu no sofa',r)
pg.evaluate("()=>{const d=__dbg;d.tank.x=94;d.tank.z=236;d.tank.y=.6}")
t0=time.time()
while time.time()-t0<130:
  pg.wait_for_timeout(3000)
  r=pg.evaluate("()=>{const d=__dbg,A=d.AI;return{T:Math.round(A.c.T),pegou:A.got,din:Math.round(A.money),ond:A.waveN,papeis:A.list.filter(o=>!o.dead).map(o=>o.role[0]).join(''),base:Math.round(d.OBS.find(o=>o.isBase).hp),mortos:A.kills,presos:A.list.filter(o=>!o.dead&&o.stuck>1.5).length,fora:__out,almof:d.SALAX.ck,fim:d.won}}")
  if r['T']>=mins*60 or r['fim']: break
print(dif,ondas,json.dumps(r),'ataques',json.dumps(pg.evaluate("()=>__L")));print('erros',errs[:4]);b.close();p.stop()
