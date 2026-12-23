import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
import json
p,b,pg,errs=start(sys.argv[1],mode=None);pg.click('.scn[data-s=sala]');pg.wait_for_timeout(1500);pg.wait_for_function('window.__dbg',timeout=90000);pg.wait_for_timeout(800);pg.screenshot(path='/home/claude/shots/inicio_sala.png');pg.click('.mode[data-m=battle]');pg.wait_for_timeout(1500)
before=pg.evaluate("""()=>new Promise(res=>{const d=__dbg;d.pcs=500;d.mbs=40;d.levelUp();d.levelUp();d.UP.armor=2;
 const B=d.B1;let i=0;const kinds=['wall','wall','tower','ramp','wall','repair'];
 (function step(){if(i>=kinds.length){
   
   const v=d.OBS.findIndex(o=>/Bloco|Copo|Pilha/i.test(o.name)&&!o.dead);d.damage?0:0;d.obsHit?0:0;
   try{d.destroySurf}catch(e){}
   d.tank.x=92;d.tank.z=222;res({lvl:d.base.lvl,pcs:d.pcs,obs:d.OBS.length,deadV:v,gh:d.terrH(30,200).toFixed(2),gh2:d.terrH(50,80).toFixed(2)});return}
  d.setPiece(kinds[i]);if(!d.building)d.toggleBuild();const a=i*1.1,x=B.x+Math.cos(a)*7,z=B.z+Math.sin(a)*7;d.tank.x=x-2.5;d.tank.z=z;
  setTimeout(()=>{const[sx,sy]=d.w2s(x,z);d.tryPlace(sx,sy);i++;setTimeout(step,0)},40)})()})""")
print('antes',before)
# salvar pelo menu de pausa
pg.evaluate("()=>{if(__dbg.building)__dbg.toggleBuild()}")
pg.click('#helpB');pg.wait_for_timeout(300)
pg.click('[data-v=save]');pg.wait_for_timeout(200)
pg.fill('#wname','Quintal da Iza');pg.click('#wsaveB');pg.wait_for_timeout(300)
info=pg.evaluate("()=>({list:localStorage.getItem('tq_worlds'),size:Object.keys(localStorage).filter(k=>k.startsWith('tq_w_')).map(k=>[k,localStorage.getItem(k).length])})")
print('salvo',info)
pg.screenshot(path='/home/claude/work/pause.png')
# voltar à tela inicial e abrir Meus mundos
pg.click('[data-v=menu]');pg.wait_for_function('window.__dbg',timeout=90000);pg.wait_for_timeout(800)
pg.click('.scn[data-s=quintal]');pg.wait_for_timeout(1500);pg.wait_for_function('window.__dbg',timeout=90000);pg.wait_for_timeout(800);print('agora em',pg.evaluate('()=>__dbg.SCN'));pg.click('[data-v=worlds]');pg.wait_for_timeout(300);pg.screenshot(path='/home/claude/work/worlds.png')
pg.click('.wplay');pg.wait_for_function('window.__dbg',timeout=90000);pg.wait_for_timeout(1500)
after=pg.evaluate("""()=>{const d=__dbg;let walls=0,tw=0,rep=0;d.OBS.forEach(o=>{if(o.dead)return;if(o.name==='Muro')walls++;if(o.name==='Torre')tw++;if(o.name==='Oficina')rep++});
 return{scn:d.SCN,mode:d.MODE,lvl:d.base.lvl,pcs:d.pcs,mbs:d.mbs,armor:d.UP.armor,max:d.PL.max,walls,tw,rep,ramps:d.SURF.filter(s=>!s.dead&&s.kind!==undefined).length,gh:d.terrH(30,200).toFixed(2),gh2:d.terrH(50,80).toFixed(2),tank:[d.tank.x,d.tank.z],ov:document.getElementById('ov').hidden}}""")
print('depois',after)
pg.screenshot(path='/home/claude/work/loaded.png')
print('erros',errs[:5]);b.close();p.stop()
