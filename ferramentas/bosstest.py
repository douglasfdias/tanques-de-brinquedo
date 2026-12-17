import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],mode='battle',helpers=0);pg.wait_for_timeout(1500)
def step(js,ms):
  pg.evaluate(js);pg.wait_for_timeout(ms)
# 1) chegar perto do super tanque: ele e as torres atiram e o jogador perde vida
r=pg.evaluate("""()=>new Promise(res=>{const d=__dbg;d.PL.hp=d.PL.max=40;d.tank.x=d.B3.x+24;d.tank.z=d.B3.z;const hp0=d.PL.hp;let f=0;
 (function st(){f++;if(f<240){setTimeout(st,0);return}res({hp0,hp:d.PL.hp,bossHp:d.BOSS.o.hp,mhp:d.BOSS.o.mhp,bar:!document.getElementById('bossBar').hidden})})()})""")
print('perto do boss',r)
pg.screenshot(path='/home/claude/work/bt_near.png')
# 2) aliança: onda vai para o super tanque
r=pg.evaluate("""()=>new Promise(res=>{const d=__dbg;d.tank.x=d.B1.x+5;d.tank.z=d.B1.z;d.pcs=100;d.mbs=10;d.makePact();d.AI.money=200;d.AI.waveT=.1;let f=0,minD=1e9;
 (function st(){f++;d.AI.list.forEach(o=>{if(!o.dead)minD=Math.min(minD,Math.hypot(o.x-d.B3.x,o.z-d.B3.z))});if(f<1500){setTimeout(st,0);return}
 res({pact:d.PACT,units:d.AI.list.length,minDistBoss:Math.round(minD),bossHp:+d.BOSS.o.hp.toFixed(1),walls:d.OBS.filter(o=>o.team==='b'&&!o.dead&&o.name==='Muralha de blocos').length,playerHp:d.PL.hp})})()})""")
print('alianca',r)
# 3) derrubar forte e super tanque -> vitória
r=pg.evaluate("""()=>new Promise(res=>{const d=__dbg;const core=d.BOSS.core;d.damage(core,999);setTimeout(()=>{const a=d.BOSS.fortDead;d.damage(d.BOSS.o,999);setTimeout(()=>res({fortDead:a,bossDead:d.BOSS.bossDead,pact:d.PACT,title:document.getElementById('ovT').textContent,ov:!document.getElementById('ov').hidden}),2500)},4300)})""")
print('vitoria',r)
import time;time.sleep(6);print('depois',pg.evaluate("()=>[document.getElementById('ovT').textContent,!document.getElementById('ov').hidden,__dbg.DOOR.open.toFixed(2)]"))
print('erros',errs[:5]);b.close();p.stop()
