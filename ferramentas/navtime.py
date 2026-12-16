import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
p,b,pg,errs=start(sys.argv[1],mode='battle');pg.wait_for_timeout(800)
print(pg.evaluate("""()=>{const d=__dbg,now=()=>window.__realNow();let t=now();for(let i=0;i<5;i++)d.navBuild();const nb=(now()-t)/5;
 t=now();for(let i=0;i<5;i++){delete d.NAV.fields['tst'+i];d.field('tst'+i,d.B1.x,d.B1.z,6)}const fb=(now()-t)/5;return {navBuildMs:+nb.toFixed(1),fieldMs:+fb.toFixed(1)}}"""))
b.close();p.stop()
