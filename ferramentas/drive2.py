import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
# Dirige o tanque contra os obstáculos de 8 direções e mede quanto o casco VISÍVEL (caixa 2,82 × 2,26) entra em cada um.
p,b,pg,errs=start(sys.argv[1],render_every=1000)
pg.wait_for_timeout(800)
src=open('/home/claude/game/index.html').read()
fs=src[src.index('const _fp={nx:0'):src.index('// um veículo visto como obstáculo-caixa')]
pg.evaluate("(s)=>{if(!__dbg.footPush){(0,eval)(s.replace('const _fp','var _fp').replace('function footPush','window.__fp=function'));__dbg.footPush=window.__fp}}",fs)
res=pg.evaluate("""()=>new Promise(res=>{const d=__dbg,K=d.keys,seen={},cases=[];
 for(const o of d.OBS){if(o.dead||o.tank||o.mobile||o.x<4||o.z<4||o.x>d.W-4||o.z>d.D-4)continue;const n=o.name||'?';seen[n]=(seen[n]||0)+1;if(seen[n]>3)continue;
  for(let k=0;k<8;k++){const a=k/8*6.2832,sx=o.x+Math.cos(a)*(o.ext+3.2),sz=o.z+Math.sin(a)*(o.ext+3.2);if(sx<3||sz<3||sx>d.W-3||sz>d.D-3)continue;
   if(d.OBS.some(q=>q!==o&&!q.dead&&d.obsHit(q,sx,sz,1.8)))continue;cases.push({o,sx,sz})}}
 const V={hl:1.41,hw:1.13,fo:0},worst={},jumps=[];let i=0,f=0,px=0,pz=0;
 function keysToward(c){const dx=c.o.x-d.tank.x,dz=c.o.z-d.tank.z;['w','a','s','d'].forEach(x=>K[x]=false);
   // a câmera padrão: w = -z? usa o mesmo mapeamento do jogo: tecla vira direção da câmera; aqui forçamos camYaw 0
   if(Math.abs(dx)>.3)K[dx>0?'d':'a']=true;if(Math.abs(dz)>.3)K[dz>0?'s':'w']=true}
 d.setCam(1,0);
 function step(){if(i>=cases.length){['w','a','s','d'].forEach(x=>K[x]=false);res({worst,jumps:jumps.slice(0,10),n:cases.length});return}
  const c=cases[i];if(f===0){d.tank.x=c.sx;d.tank.z=c.sz;d.tank.vx=d.tank.vz=0;d.tank.head=Math.atan2(-(c.o.z-c.sz),c.o.x-c.sx);d.tank.y=d.ground(c.sx,c.sz).y;px=c.sx;pz=c.sz}
  keysToward(c);f++;const jm=Math.hypot(d.tank.x-px,d.tank.z-pz);if(f>2&&jm>.8)jumps.push([c.o.name,+jm.toFixed(2)]);px=d.tank.x;pz=d.tank.z;
  if(f>60){let ov=0;const P=d.footPush(d.tank.x,d.tank.z,d.tank.head,V,c.o);if(P)ov=P.ov;const n=c.o.name;if(!worst[n]||ov>worst[n][0])worst[n]=[+ov.toFixed(3),Math.round(c.o.x),Math.round(c.o.z)];i++;f=0}
  setTimeout(step,0)}step()})""")
print('casos',res['n']);print('pior entrada do casco visível (unidades), por objeto:')
for k,v in sorted(res['worst'].items(),key=lambda kv:-kv[1][0]):print(f'  {k:22s} {v[0]:.3f}  em ({v[1]},{v[2]})')
print('saltos',res['jumps']);print('erros',errs[:3]);b.close();p.stop()
