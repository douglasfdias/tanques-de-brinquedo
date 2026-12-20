import sys,json,random;sys.path.insert(0,'/home/claude/tools')
from harness import start
# movimentação: o tanque (ou outro veículo) anda 1,2 s em 8 direções a partir de muitos pontos (morros, beira do rio, chão comum)
# mede quanto andou comparado ao que andaria no plano. Uso: movetest.py <html> [tank|dig] [pontos]
html=sys.argv[1];veh=sys.argv[2] if len(sys.argv)>2 else 'tank';N=int(sys.argv[3]) if len(sys.argv)>3 else 36
p,b,pg,errs=start(html,mode='explore',helpers=0,render_every=1000)
pg.wait_for_timeout(800)
if veh!='tank':
  pg.evaluate("(v)=>{const d=__dbg;d.VEH[v].st='driven';d.drive(v)}",veh)
pts=pg.evaluate("""(N)=>{const d=__dbg,out=[];let seed=7;const R=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
 const ok=(x,z)=>x>8&&z>8&&x<d.W-8&&z<d.D-8&&!(z<44&&x>18&&x<104)&&d.terrH(x,z)>-.3&&!d.OBS.some(q=>!q.dead&&Math.hypot(q.x-x,q.z-z)<(q.ext||1)+2.2)&&Math.hypot(x-d.B1.x,z-d.B1.z)>12;
 const slope=(x,z)=>Math.hypot(d.ground(x+.5,z).y-d.ground(x-.5,z).y,d.ground(x,z+.5).y-d.ground(x,z-.5).y);
 const nearW=(x,z)=>{for(let a=0;a<6.28;a+=.5)for(const r of[2.5,4,5.5])if(d.terrH(x+Math.cos(a)*r,z+Math.sin(a)*r)<-.3)return true;return false};
 const want={morro:Math.round(N*.4),rio:Math.round(N*.35),plano:N-Math.round(N*.4)-Math.round(N*.35)},got={morro:0,rio:0,plano:0};
 for(let t=0;t<40000&&out.length<N;t++){const x=8+R()*(d.W-16),z=8+R()*(d.D-16);if(!ok(x,z))continue;const s=slope(x,z),w=nearW(x,z);const k=w?'rio':s>.35?'morro':s<.12?'plano':null;if(!k||got[k]>=want[k])continue;got[k]++;out.push([+x.toFixed(1),+z.toFixed(1),k,+s.toFixed(2)])}
 return out}""",N)
DIRS=[['w'],['w','d'],['d'],['s','d'],['s'],['s','a'],['a'],['w','a']]
res=[]
for (x,z,k,s) in pts:
  for dk in DIRS:
    pg.evaluate("([x,z])=>{const d=__dbg,t=d.tank;t.x=x;t.z=z;t.vx=0;t.vz=0;t.stuck=0;t.y=d.ground(x,z).y;window.__t0=performance.now()}",[x,z])
    for kk in dk: pg.keyboard.down(kk)
    pg.evaluate("()=>new Promise(r=>{const f=()=>{if(performance.now()-__t0>=1200)r();else setTimeout(f,15)};f()})")
    for kk in dk: pg.keyboard.up(kk)
    r=pg.evaluate("([x,z])=>{const d=__dbg,t=d.tank;const dist=Math.hypot(t.x-x,t.z-z);let info=null;if(dist<d.maxSp()*1.2*.35){const h=t.head,dx=Math.cos(h),dz=-Math.sin(h);let no=null,nd=99;for(const q of d.OBS){if(q.dead)continue;const e=Math.hypot(q.x-t.x,q.z-t.z)-(q.ext||1);if(e<nd){nd=e;no=q.name||q.kind||(q.r?'r'+q.r:'box')}}info={at:[+t.x.toFixed(1),+t.z.toFixed(1)],ahead:d.ahead(t.x,t.z,Math.sign(t.vx)||dx,0),aheadZ:d.ahead(t.x,t.z,0,Math.sign(t.vz)||dz),obs:[no,+nd.toFixed(1)],stuck:+(t.stuck||0).toFixed(2),ty:d.cellType(t.x,t.z),h:+d.terrH(t.x,t.z).toFixed(2)}}return [dist,d.maxSp()*1.2,d.PL.sink>0||d.PL.dead>0,info]}",[x,z])
    if r[3]: print('preso',k,dk,json.dumps(r[3],ensure_ascii=False),flush=True)
    if r[2]:pg.evaluate("()=>{const d=__dbg;d.PL.sink=0;d.PL.dead=0;d.tank.g.visible=true}")
    res.append((k,r[0]/r[1],r[2]))
out={}
for k in ['plano','morro','rio']:
  L=[q for (kk,q,sk) in res if kk==k]
  if not L: continue
  out[k]={'media':round(sum(L)/len(L),2),'presos(<35%)':sum(1 for q in L if q<.35),'lentos(<60%)':sum(1 for q in L if q<.6),'total':len(L)}
out['afundou']=sum(1 for r in res if r[2])
print(veh,json.dumps(out,ensure_ascii=False));print('erros',errs[:3]);b.close();p.stop()
