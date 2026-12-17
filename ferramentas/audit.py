# vista de cima com os colisores desenhados. uso: audit.py arquivo.html saida_prefixo [x0 z0 x1 z1 px_por_unidade]...
import sys, time
from playwright.sync_api import sync_playwright
THREE=open('/home/claude/game/three.min.js').read()
html,out=sys.argv[1],sys.argv[2]
regions=[]
if len(sys.argv)>3:
    a=sys.argv[3:]
    for i in range(0,len(a),6):regions.append((a[i],float(a[i+1]),float(a[i+2]),float(a[i+3]),float(a[i+4]),float(a[i+5])))
else:
    for j in range(3):
        for i in range(3):regions.append((f't{j}{i}',i*75-1,j*56-1,i*75+76,j*56+57,13))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':1600,'height':1200})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    pg.add_init_script("(()=>{const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>r(t=>{if(!window.__stop)cb(t)})})()")
    pg.goto('file://'+html); pg.wait_for_function('window.__dbg',timeout=60000)
    pg.click('.mode[data-m="explore"]'); time.sleep(2)
    pg.evaluate("""()=>{const d=__dbg;window.__stop=true;d.scene.traverse(o=>{if(o.isMesh)o.castShadow=o.castShadow});document.querySelectorAll('.hud,.modal,#fts').forEach(e=>e.style.display='none');
      const g=new THREE.Group();d.scene.add(g);const M=new THREE.LineBasicMaterial({color:0xff0000,depthTest:false}),M2=new THREE.LineBasicMaterial({color:0xffff00,depthTest:false});
      const loop=(pts,m)=>{const geo=new THREE.BufferGeometry().setFromPoints(pts.map(([x,z])=>new THREE.Vector3(x,30,z)));const l=new THREE.LineLoop(geo,m);l.renderOrder=9999;g.add(l)};
      const shp=d.obsShape||null;
      for(const o of d.OBS){if(o.dead||o.x<-5)continue;const P=[];
        if(o.cap){const [ax,az,bx,bz]=o.cap,ang=Math.atan2(bz-az,bx-ax);for(let k=0;k<=12;k++){const a=ang+Math.PI/2+k/12*Math.PI;P.push([bx+Math.cos(a)*o.r,bz+Math.sin(a)*o.r])}for(let k=0;k<=12;k++){const a=ang-Math.PI/2+k/12*Math.PI;P.push([ax-Math.cos(a+0)*o.r*-1,az-Math.sin(a)*o.r*-1])}}
        else if(o.c){for(let k=0;k<24;k++){const a=k/24*6.283;P.push([o.x+Math.cos(a)*o.r,o.z+Math.sin(a)*o.r])}}
        else{const c=Math.cos(o.rot||0),s=Math.sin(o.rot||0);for(const[u,v]of[[-1,-1],[1,-1],[1,1],[-1,1]]){const lx=u*o.hw,lz=v*o.hd;P.push([o.x+lx*c-lz*s,o.z+lx*s+lz*c])}}
        loop(P,o.mobile?M2:M)}
      for(const s of d.SURF){if(s.dead)continue;const P=[];for(const[u,v]of[[-1,-1],[1,-1],[1,1],[-1,1]]){const lu=u*s.hl,lv=v*s.hw;P.push([s.cx+lu*s.dx-lv*s.dz,s.cz+lu*s.dz+lv*s.dx])}const geo=new THREE.BufferGeometry().setFromPoints(P.map(([x,z])=>new THREE.Vector3(x,30,z)));const l=new THREE.LineLoop(geo,new THREE.LineBasicMaterial({color:0x00ffff,depthTest:false}));l.renderOrder=9999;g.add(l)}
      d.scene.fog=null;}""")
    for name,x0,z0,x1,z1,ppu in regions:
        w,h=int((x1-x0)*ppu),int((z1-z0)*ppu)
        pg.set_viewport_size({'width':min(w,1600),'height':min(h,1200)})
        pg.evaluate("""([x0,z0,x1,z1,w,h])=>{const d=__dbg,r=d.renderer;r.setPixelRatio(1);r.setSize(w,h,false);const cam=new THREE.OrthographicCamera(x0,x1,-z0,-z1,1,400);cam.position.set(0,200,0);cam.up.set(0,0,-1);cam.lookAt(0,0,0);
           cam.position.set(0,200,0);cam.rotation.set(-Math.PI/2,0,0);cam.updateMatrixWorld();cam.updateProjectionMatrix();r.setRenderTarget(null);r.render(d.scene,cam)}""",[x0,z0,x1,z1,min(w,1600),min(h,1200)])
        pg.screenshot(path=f'{out}_{name}.png',clip={'x':0,'y':0,'width':min(w,1600),'height':min(h,1200)})
    print(errs)
    b.close()
