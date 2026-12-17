import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
# Batalha: manda ondas e mede, em cada quadro, quanto os tanques (caixas visíveis) entram em obstáculos, uns nos outros e no jogador.
p,b,pg,errs=start(sys.argv[1],mode='battle',helpers=2,render_every=1000)
pg.wait_for_timeout(800)
res=pg.evaluate("""()=>new Promise(res=>{const d=__dbg;const fp=d.footPush;const VA={hl:1.23,hw:.98,fo:0},VP={hl:1.41,hw:1.13,fo:0};
 for(let k=0;k<4;k++)try{d.sendWave()}catch(e){}
 // o jogador fica parado no caminho das ondas
 const W={obs:[0],tt:[0],tp:[0]},C={obs:0,tt:0,tp:0,samp:0};let n=0,frames=0;const box=(u,F)=>({x:u.x,z:u.z,hw:F.hl,hd:F.hw,rc:Math.cos(u.head),rs:-Math.sin(u.head)});
 function step(){frames++;const T=d.OBS.filter(o=>o.tank&&!o.dead);n=Math.max(n,T.length);
  for(const a of T){a.__f=a.__f||frames;if(frames-a.__f<40)continue;for(const q of d.OBS){if(q.dead||q.tank||q.mobile||q===a||Math.abs(q.x-a.x)>q.ext+3||Math.abs(q.z-a.z)>q.ext+3)continue;const P=fp(a.x,a.z,a.head,VA,q);if(P&&P.ov>.15)C.obs++;if(P&&P.ov>W.obs[0])W.obs=[+P.ov.toFixed(3),q.name,Math.round(a.x),Math.round(a.z),a.ally?'aliado':a.role]}C.samp++;
   for(const q of T){if(q===a)continue;const P=fp(a.x,a.z,a.head,VA,box(q,VA));if(P&&P.ov>.15)C.tt++;if(P&&P.ov>W.tt[0])W.tt=[+P.ov.toFixed(3)]}
   const P=fp(a.x,a.z,a.head,VA,box(d.tank,VP));if(P&&P.ov>W.tp[0])W.tp=[+P.ov.toFixed(3)]}
  if(frames<2500)setTimeout(step,0);else res({W,C,n,frames})}step()})""")
print(json.dumps(res,ensure_ascii=False));print('erros',errs[:3]);b.close();p.stop()
