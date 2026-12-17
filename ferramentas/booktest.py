import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
# Dirige contra livros altos (degrau) de 8 direções e mede quanto o casco visível entra na lateral do livro.
p,b,pg,errs=start(sys.argv[1],render_every=1000)
pg.wait_for_timeout(800)
res=pg.evaluate("""()=>new Promise(res=>{const d=__dbg,K=d.keys,cases=[];
 for(const s of d.SURF){if(s.dead||s.kind!==7)continue;const top=s.y0,gr=d.terrH(s.cx,s.cz);if(top-gr<.7)continue;const o={x:s.cx,z:s.cz,hw:s.hl,hd:s.hw,rc:s.dx,rs:s.dz,s};
  for(let k=0;k<8;k++){const a=k/8*6.2832,R=Math.hypot(s.hl,s.hw)+3,sx=s.cx+Math.cos(a)*R,sz=s.cz+Math.sin(a)*R;if(sx<3||sz<3||sx>d.W-3||sz>d.D-3)continue;
   if(d.OBS.some(q=>!q.dead&&d.obsHit(q,sx,sz,2)))continue;if(d.SURF.some(q=>q!==s&&!q.dead&&Math.hypot(q.cx-sx,q.cz-sz)<q.r+1.5))continue;cases.push({o,sx,sz})}}
 const V={hl:1.41,hw:1.13,fo:0};let i=0,f=0;const worst=[];d.setCam(1,0);
 function step(){if(i>=cases.length||cases.length===0){['w','a','s','d'].forEach(x=>K[x]=false);worst.sort((a,b)=>b[0]-a[0]);res({n:cases.length,w:worst.slice(0,10),over:worst.filter(w=>w[0]>.1).length});return}
  const c=cases[i];if(f===0){d.tank.x=c.sx;d.tank.z=c.sz;d.tank.vx=d.tank.vz=0;d.tank.head=Math.atan2(-(c.o.z-c.sz),c.o.x-c.sx);d.tank.y=d.ground(c.sx,c.sz).y}
  const dx=c.o.x-d.tank.x,dz=c.o.z-d.tank.z;['w','a','s','d'].forEach(x=>K[x]=false);if(Math.abs(dx)>.3)K[dx>0?'d':'a']=true;if(Math.abs(dz)>.3)K[dz>0?'s':'w']=true;
  f++;if(f>90){let ov=0;if(d.tank.y<c.o.s.y0-.4){const P=d.footPush(d.tank.x,d.tank.z,d.tank.head,V,c.o);if(P)ov=P.ov}worst.push([+ov.toFixed(3),Math.round(c.o.x),Math.round(c.o.z),+d.tank.y.toFixed(2),c.o.s.y0]);i++;f=0}
  setTimeout(step,0)}step()})""")
print('casos',res['n'],'acima de 0,1:',res['over']);print(res['w']);print('erros',errs[:3]);b.close();p.stop()
