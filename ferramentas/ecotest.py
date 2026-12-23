import sys,json,time;sys.path.insert(0,'/home/claude/tools')
from harness import start
# o computador cata pecinhas e bolinhas? uso: ecotest.py html dif minutos ondas(0|1)
html,dif,mins,ondas=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]
p,b,pg,errs=start(html,mode=None,render_every=100000)
pg.evaluate("([k,w])=>{document.querySelector('.hlp[data-h=\"0\"]').click();document.querySelector('.dif[data-d=\"'+k+'\"]').click();document.querySelector('.wav[data-w=\"'+w+'\"]').click();document.querySelector('.mode[data-m=\"battle\"]').click();const d=__dbg;for(const[x,z,t]of[[-10,16,'marble'],[8,20,'marble'],[14,12,'marble'],[-15,8,'marble'],[4,24,'marble'],[0,28,'pc'],[2,29,'pc'],[-4,30,'pc']])d.pickup(t,d.B2.x+x,d.B2.z+z);setInterval(()=>{d.BASEO.hp=d.BASEO.maxhp},50);window.__mk=0;setInterval(()=>{window.__mk++},1000)}",[dif,ondas])
t0=time.time();L=[]
while time.time()-t0<110:
  pg.wait_for_timeout(4000)
  r=pg.evaluate("()=>{const d=__dbg,A=d.AI,n=(k,R)=>d.PICK.filter(q=>!q.got&&q.kind===k&&Math.hypot(q.x-d.B2.x,q.z-d.B2.z)<R).length;return{T:Math.round(A.c.T),pegou:A.got,bolinhas_perto:n('marble',38),pecinhas_perto:n('pc',38),dinheiro:Math.round(A.money),blind:A.lv||0,ondas:A.waveN,papeis:A.list.filter(o=>!o.dead).map(o=>o.role.slice(0,2)).join(' ')}}")
  if not L or r['T']-L[-1]['T']>=60: L.append(r)
  if r['T']>=mins*60: break
print(dif,'ondas' if ondas=='1' else 'livre');[print('  ',json.dumps(x)) for x in L+[r]];print(errs[:3]);b.close();p.stop()
