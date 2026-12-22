import sys,json;sys.path.insert(0,'/home/claude/tools')
from harness import start
# beira da água: tanque colado na água funda (0,75 a 1,5), virado para qualquer lado; anda 1 s em 8 direções.
# "travou" = a direção pedida corre ao longo da margem ou para fora da água e mesmo assim andou menos de 45% do esperado
html=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 60;veh=sys.argv[3] if len(sys.argv)>3 else 'tank'
p,b,pg,errs=start(html,mode='explore',helpers=0,render_every=1000);pg.wait_for_timeout(600)
if veh!='tank': pg.evaluate("(v)=>{const d=__dbg;d.VEH[v].st='driven';d.drive(v)}",veh)
pts=pg.evaluate("""N=>{const d=__dbg,out=[];let seed=11;const R=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
 for(let t=0;t<300000&&out.length<N;t++){const x=4+R()*(d.W-8),z=140+R()*40;if(d.isDeep(x,z))continue;let m=9,nx=0,nz=0;for(let a=0;a<6.28;a+=.2)for(let r=.4;r<3;r+=.2)if(d.isDeep(x+Math.cos(a)*r,z+Math.sin(a)*r)){m=Math.min(m,r);nx-=Math.cos(a)/r;nz-=Math.sin(a)/r;break}
  if(m<.7||m>1.5)continue;if(d.OBS.some(q=>!q.dead&&Math.hypot(q.x-x,q.z-z)<(q.ext||1)+4))continue;const l=Math.hypot(nx,nz)||1;if(out.some(o=>Math.hypot(o[0]-x,o[1]-z)<2))continue;out.push([x,z,nx/l,nz/l,R()*6.28,m])}return out}""",N)
D={'w':(0,-1),'s':(0,1),'a':(-1,0),'d':(1,0)};DIRS=['w','wd','d','sd','s','sa','a','wa']
tot=bad=0;R=[]
for x,z,nx,nz,h,m in pts:
  for dk in DIRS:
    dx=sum(D[k][0] for k in dk);dz=sum(D[k][1] for k in dk);l=(dx*dx+dz*dz)**.5;dx/=l;dz/=l
    n=dx*nx+dz*nz;tan=(max(0,1-n*n))**.5;exp=1 if n>=0 else tan
    if exp<.6: continue
    pg.evaluate("([x,z,h])=>{const d=__dbg,t=d.tank;d.PL.sink=0;d.PL.dead=0;t.g.visible=true;t.x=x;t.z=z;t.vx=0;t.vz=0;t.stuck=0;t.head=h;t.y=d.ground(x,z).y;window.__t0=performance.now()}",[x,z,h])
    for k in dk: pg.keyboard.down(k)
    pg.evaluate("()=>new Promise(r=>{const f=()=>{if(performance.now()-__t0>=1000)r();else setTimeout(f,15)};f()})")
    for k in dk: pg.keyboard.up(k)
    r=pg.evaluate("([x,z])=>{const d=__dbg,t=d.tank;return[Math.hypot(t.x-x,t.z-z)/d.maxSp(),d.isDeep(t.x,t.z)||d.PL.sink>0]}",[x,z])
    tot+=1;f=r[0]/exp;R.append(f)
    if f<.45: bad+=1
    if f<.45 and bad<=8: print('travou',round(x,1),round(z,1),'dist',round(m,2),dk,'n',round(n,2),'andou',round(f,2),flush=True)
    if r[1]: print('NA FUNDA',round(x,1),round(z,1),dk)
print(veh,'beirada: travou',bad,'de',tot,'media',round(sum(R)/max(1,len(R)),2),'erros',errs[:3]);b.close();p.stop()
