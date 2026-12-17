import sys,json,base64;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],w=900,h=600,render_every=1000)
pg.wait_for_timeout(800)
r=pg.evaluate("""()=>new Promise(res=>{const d=__dbg,D=d.DOG,V={hl:1.41,hw:1.13,fo:0};D.t=0;let f=0,mx=0,st={},placed=0;
 function step(){f++;if(D.st!=='in'&&D.path&&D.path[0]&&placed<3&&f%400===50){const t=D.path[0];d.tank.x=t[0]-3;d.tank.z=t[1]+.5;d.tank.vx=d.tank.vz=0;placed++}
  if(D.parts&&f%400>56){st[D.st]=(st[D.st]||0)+1;for(const q of D.parts){if(q.dead)continue;const P=d.footPush(d.tank.x,d.tank.z,d.tank.head,V,q);if(P&&P.ov>mx)mx=P.ov;if(P&&P.ov>.2)st.bad=(st.bad||0)+1}}
  if(f<1600)setTimeout(step,0);else res({mx:+mx.toFixed(3),st,parts:D.parts&&D.parts.length,obs:d.OBS.filter(o=>o.dog).length})}step()})""")
print(r);print('erros',errs[:3]);b.close();p.stop()
