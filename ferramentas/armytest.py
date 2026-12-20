import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
# exército: constrói quartel e fábrica, treina, testa os 4 comandos, briga com inimigos e confere colisões
html=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '/tmp/army'
p,b,pg,errs=start(html,mode='battle',helpers=0,render_every=1000)
pg.wait_for_timeout(800)
def sim(sec):
  pg.evaluate("(s)=>new Promise(r=>{const t0=performance.now();const f=()=>{if(performance.now()-t0>=s*1000)r();else setTimeout(f,20)};f()})",sec)
def shot(name):
  pg.evaluate("()=>{window.__renderEvery=1}");pg.wait_for_timeout(500);pg.screenshot(path=f"{out}_{name}.jpg",quality=85);pg.evaluate("()=>{window.__renderEvery=1000}")
R={}
import time
def P(k):print(k,json.dumps(R.get(k),ensure_ascii=False),'cpu/q',pg.evaluate('()=>{const r=(window.__cpu/Math.max(1,window.__frames)).toFixed(2);window.__cpu=0;window.__frames=0;return r}'),flush=True)
# sem ondas durante a montagem
pg.evaluate("()=>{const d=__dbg;d.AI.waveT=999;d.AI.planT=999;d.pcs=400}")
# lugares livres perto da base: procura em espiral
R['lugares']=pg.evaluate("""()=>{const d=__dbg,B=d.B1,res=[];const free=(x,z)=>!d.OBS.some(q=>!q.dead&&Math.hypot(q.x-x,q.z-z)<q.ext+3.4)&&Math.hypot(d.tank.x-x,d.tank.z-z)>5&&d.terrH(x,z)>.1;
 for(const [ax,az] of [[B.x-11,B.z-6],[B.x+12,B.z-7]]){let f=null;for(let k=0;k<80&&!f;k++){const a=k*2.4,r=k*.25,x=ax+Math.cos(a)*r,z=az+Math.sin(a)*r;if(free(x,z))f=[x,z]}res.push(f)}
 d.placeArmyB('barr',res[0][0],res[0][1]);d.placeArmyB('fact',res[1][0],res[1][1]);return res.map(r=>r.map(v=>+v.toFixed(1)))}""")
P('lugares')
# câmera olhando o quartel
pg.evaluate("()=>{const d=__dbg,B=d.BARR;d.tank.x=B.x+7;d.tank.z=B.z+6;d.tank.y=d.ground(d.tank.x,d.tank.z).y}")
sim(1.5);shot('predios')
pg.evaluate("()=>__dbg.openArm(__dbg.BARR)");pg.wait_for_timeout(300)
pg.evaluate("()=>{__dbg.train('sold');__dbg.train('sold')}");shot('quartel_modal')
pg.evaluate("()=>{document.getElementById('armX').click();const d=__dbg;d.train('sold');d.train('sold');d.train('mini');d.train('mini');d.train('mini')}")
R['popFila']=pg.evaluate("()=>({fila:[__dbg.BARR.q.length,__dbg.FACT.q.length],pcs:__dbg.pcs})")
P('popFila')
sim(10);shot('saindo')
sim(16)
R['treinados']=pg.evaluate("()=>({sold:__dbg.ARMY.filter(o=>o.unit==='sold').length,mini:__dbg.ARMY.filter(o=>o.unit==='mini').length,fila:[__dbg.BARR.q.length,__dbg.FACT.q.length]})")
P('treinados')
# cheio: 4 soldados + 3 tanques = 10 lugares; mais um tanque passa de 12? 10+2=12 ok, depois 14 não
R['limite']=pg.evaluate("()=>{const d=__dbg;d.train('mini');const a=d.FACT.q.length;d.train('sold');return{filaF:a,filaB:d.BARR.q.length}}")
P('limite')
sim(9)
# seguir: o tanque anda para o norte e o exército vai atrás
pg.evaluate("()=>{const d=__dbg;d.ARMYC.grp='all';d.armyCmd('follow');d.tank.x=d.B1.x;d.tank.z=d.B1.z-30;d.tank.head=1.57;d.tank.y=d.ground(d.tank.x,d.tank.z).y}")
sim(14)
R['seguir']=pg.evaluate("()=>{const d=__dbg;return d.ARMY.map(o=>+Math.hypot(o.x-d.tank.x,o.z-d.tank.z).toFixed(1))}")
P('seguir')
shot('seguir')
# colisões entre eles e com o tanque
R['sobreposicao']=pg.evaluate("""()=>{const d=__dbg,L=d.ARMY.concat([d.tank]);let m=0;for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],c=L[j];const P=d.footPush(a.x,a.z,a.head,a===d.tank?d.FOOT.tank:a.foot,d.asBox(c,c===d.tank?d.FOOT.tank:c.foot));if(P&&P.ov>m)m=P.ov}return +m.toFixed(2)}""")
P('sobreposicao')
# defender aqui
pg.evaluate("()=>{const d=__dbg;d.armyCmd('hold');d.tank.x+=14;d.tank.y=d.ground(d.tank.x,d.tank.z).y}")
sim(8)
R['defender']=pg.evaluate("()=>{const d=__dbg;return d.ARMY.map(o=>[o.cmd,+Math.hypot(o.x-o.pt.x,o.z-o.pt.z).toFixed(1)])}")
P('defender')
# atacar ali: só os tanques, num ponto a leste
pg.evaluate("()=>{const d=__dbg;d.ARMYC.grp='mini';const t=d.tank;d.armyCmd('attack',{x:t.x+6,z:t.z-14,h:1.57,id:99})}")
sim(10)
R['atacar']=pg.evaluate("()=>{const d=__dbg;return d.ARMY.map(o=>[o.unit,o.cmd,o.pt?+Math.hypot(o.x-o.pt.x,o.z-o.pt.z).toFixed(1):null])}")
P('atacar')
shot('atacar')
# briga: 3 inimigos aparecem perto dos soldados
R['briga']=pg.evaluate("""()=>new Promise(res=>{const d=__dbg,A=d.AI;const k0=A.kills;const s=d.ARMY.find(o=>o.unit==='sold');const es=[];for(let i=0;i<3;i++){const e=d.spawnEnemy('B','attack',{wp:[{k:'base',x:d.B1.x,z:d.B1.z,sr:6}],route:null});e.x=s.x+(Math.random()*6-3);e.z=s.z-14+i*2;e.y=d.ground(e.x,e.z).y;es.push(e)}
 const t0=performance.now();const f=()=>{if(performance.now()-t0>15000||es.every(e=>e.dead))res({mortos:A.kills-k0,tempo:+((performance.now()-t0)/1000).toFixed(1),exercito:d.ARMY.length});else setTimeout(f,30)};f()})""")
P('briga')
shot('briga')
# recuar
pg.evaluate("()=>{const d=__dbg;d.ARMYC.grp='all';d.armyCmd('back')}")
sim(20)
R['recuar']=pg.evaluate("()=>{const d=__dbg;return d.ARMY.map(o=>+Math.hypot(o.x-d.B1.x,o.z-(d.B1.z-8)).toFixed(1))}")
P('recuar')
# painel de comandos na tela
pg.evaluate("()=>__dbg.armyPanel(true)");shot('painel')
pg.evaluate("()=>__dbg.armyPanel(false)")
# o quartel cai: a fila é devolvida
R['quartelCai']=pg.evaluate("()=>{const d=__dbg;d.train('sold');const p0=d.pcs;d.damage(d.BARR,999);return{devolvido:d.pcs-p0,barr:!!d.BARR}}")
P('quartelCai')
print(json.dumps(R,ensure_ascii=False));print('erros',errs[:5]);b.close();p.stop()
