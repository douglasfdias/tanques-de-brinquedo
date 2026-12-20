import sys,json,time;sys.path.insert(0,'/home/claude/tools')
from harness import start
# exército pela tela, como as crianças: paleta, tocar no chão, botão Exército, mira "Atacar ali"
html=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '/tmp/aui'
W,H=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (667,320)
p,b,pg,errs=start(html,mode='battle',helpers=0,w=W,h=H,render_every=1)
pg.wait_for_timeout(1500)
pg.evaluate("()=>{const d=__dbg;d.AI.waveT=999;d.AI.planT=999;d.pcs=300}")
pg.click('#bb');pg.wait_for_timeout(400)
pg.evaluate("()=>{const p=document.getElementById('pal');p.scrollLeft=p.scrollWidth}");pg.wait_for_timeout(300)
pg.screenshot(path=out+'_paleta.jpg',quality=85)
pg.click('[data-p="barr"]');pg.wait_for_timeout(200)
ok=None
for (fx,fy) in [(.3,.3),(.42,.25),(.2,.35),(.55,.22),(.35,.45)]:
  pg.mouse.click(W*fx,H*fy);pg.wait_for_timeout(300)
  if pg.evaluate("()=>!!__dbg.BARR"):ok=(fx,fy);break
print('quartel pela paleta',ok,pg.evaluate("()=>document.getElementById('toast').textContent"))
pg.click('[data-p="fact"]');pg.wait_for_timeout(200)
print('fabrica nv1:',pg.evaluate("()=>document.getElementById('toast').textContent"))
pg.click('#bb');pg.wait_for_timeout(1500)
pg.screenshot(path=out+'_quartel.jpg',quality=85)
print('botão Exército visível',pg.evaluate("()=>!document.getElementById('armyB').hidden"),'contexto',pg.evaluate("()=>[!document.getElementById('vehB').hidden,document.querySelector('#vehB em').textContent]"))
pg.evaluate("()=>{const d=__dbg,t=d.tank;for(let i=0;i<5;i++)d.spawnUnit('sold',t.x-4+i*1.6,t.z+5,1.57);for(let i=0;i<2;i++)d.spawnUnit('mini',t.x-2+i*2.4,t.z+8,1.57)}")
pg.wait_for_timeout(1200)
pg.click('#armyB');pg.wait_for_timeout(400);pg.screenshot(path=out+'_painel.jpg',quality=85)
pg.click('[data-g="sold"]');pg.wait_for_timeout(150);pg.click('[data-c="attack"]');pg.wait_for_timeout(300)
pg.screenshot(path=out+'_mira.jpg',quality=85)
pg.touchscreen.tap(W*.45,H*.3) if False else pg.mouse.click(W*.45,H*.3)
pg.wait_for_timeout(2500);pg.screenshot(path=out+'_indo.jpg',quality=85)
print('depois da mira',pg.evaluate("()=>({aim:__dbg.ARMYC.aim,cmds:__dbg.ARMY.map(o=>o.unit[0]+':'+o.cmd)})"))
print('erros',errs[:5]);b.close();p.stop()
