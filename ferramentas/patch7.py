p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:110]); s=s.replace(a,b)

# ---------- céu em degradê + luz de contorno ----------
rep("const scene=new THREE.Scene();scene.background=new THREE.Color('#bfe3ff');",
    "const scene=new THREE.Scene();const skyCv=document.createElement('canvas');skyCv.width=4;skyCv.height=256;const skyTex=new THREE.CanvasTexture(skyCv);scene.background=skyTex;\n"
    "function paintSky(top,hor){const c=skyCv.getContext('2d'),g=c.createLinearGradient(0,0,0,256);g.addColorStop(0,top);g.addColorStop(.62,hor);g.addColorStop(1,hor);c.fillStyle=g;c.fillRect(0,0,4,256);skyTex.needsUpdate=true}paintSky('#6fb6f2','#bfe3ff');\n")
rep("scene.add(sun);scene.add(sun.target);","scene.add(sun);scene.add(sun.target);\n// luz de contorno: fraca, do lado oposto ao sol, deixa as bordas dos brinquedos destacadas\nconst rimL=new THREE.DirectionalLight('#a8d0ff',.3);scene.add(rimL);scene.add(rimL.target);")
rep("hl:0,fl:false},\n  dusk:","hl:0,fl:false,top:'#6fb6f2',rim:'#a8d0ff',ri:.3},\n  dusk:")
rep("hl:0,fl:false},\n  night:","hl:0,fl:false,top:'#6a78c8',rim:'#9fb8ff',ri:.38},\n  night:")
rep("hl:1.4,fl:true}};","hl:1.4,fl:true,top:'#060a22',rim:'#7a96ff',ri:.22}};")
rep("scene.background.set(c.bg);scene.fog.color.set(c.bg);","paintSky(c.top,c.bg);scene.fog.color.set(c.bg);rimL.color.set(c.rim);rimL.intensity=c.ri;")
rep("function updTOD(t){const c=TODS[TOD];sun.position.set(camT.x+c.off[0],camT.y+c.off[1],camT.z+c.off[2]);",
    "function updTOD(t){const c=TODS[TOD];sun.position.set(camT.x+c.off[0],camT.y+c.off[1],camT.z+c.off[2]);rimL.position.set(camT.x-c.off[0],camT.y+c.off[1]*.45,camT.z-c.off[2]);rimL.target.position.set(camT.x,camT.y,camT.z);")

# ---------- desfoque com foco no tanque + cor de cinema (ACES) opcional ----------
rep("uniforms:{tC:{value:null},res:{value:new THREE.Vector2(1,1)}}","uniforms:{tC:{value:null},res:{value:new THREE.Vector2(1,1)},focus:{value:.45},aces:{value:0}}")
rep("uniform sampler2D tC;uniform vec2 res;","uniform sampler2D tC;uniform vec2 res;uniform float focus;uniform float aces;")
rep("abs(vUv.y-.45)","abs(vUv.y-focus)")
rep("c+=bl*.3;","c+=bl*.3;if(aces>.5){vec3 x=c*1.08;c=clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}")
rep("  if(blurOn){renderer.setRenderTarget(rt);",
    "  if(blurOn){V.set(tank.x,tank.y+.8,tank.z).project(camera);const fy=clamp((V.y+1)/2,.2,.8);post.uniforms.focus.value+=(fy-post.uniforms.focus.value)*Math.min(1,dt*6);renderer.setRenderTarget(rt);")
rep("let blurOn=true;","let acesOn=false;try{acesOn=localStorage.getItem('tq_aces')==='1'}catch(e){}$('#acesC').checked=acesOn;post.uniforms.aces.value=acesOn?1:0;\n$('#acesC').addEventListener('change',e=>{acesOn=e.target.checked;post.uniforms.aces.value=acesOn?1:0;try{localStorage.setItem('tq_aces',acesOn?'1':'0')}catch(_){}});\nlet blurOn=true;")

# ---------- câmera mais afastada e que se adianta na direção da mira e do movimento ----------
rep("Wv=(portrait?22:36)*zoom","Wv=(portrait?26:44)*zoom")
rep("camT.x+=(tank.x-camT.x)*Math.min(1,dt*5);camT.z+=(tank.z-camT.z)*Math.min(1,dt*5);",
    "{const a=tank.aimOn?tank.head+tank.tg.rotation.y:0,ar=tank.aimOn?clamp(tank.aimR*.3,2.5,6):0;let lx=Math.cos(a)*ar+tank.vx*.4,lz=-Math.sin(a)*ar+tank.vz*.4;const ll=Math.hypot(lx,lz);if(ll>7){lx*=7/ll;lz*=7/ll}if(PL.dead>0||PL.sink>0){lx=lz=0}\n"
    "   LOOK.x+=(lx-LOOK.x)*Math.min(1,dt*2.2);LOOK.z+=(lz-LOOK.z)*Math.min(1,dt*2.2)}\n"
    "  camT.x+=(tank.x+LOOK.x-camT.x)*Math.min(1,dt*5);camT.z+=(tank.z+LOOK.z-camT.z)*Math.min(1,dt*5);")
rep("const camT=new THREE.Vector3(tank.x,tank.y,tank.z);","const camT=new THREE.Vector3(tank.x,tank.y,tank.z),LOOK={x:0,z:0};")
rep("  if(aim!=null)tank.aim=aim;else if(spd>.5)tank.aim=tank.head;","  tank.aimOn=aim!=null&&!building;tank.aimR=rng;\n  if(aim!=null)tank.aim=aim;else if(spd>.5)tank.aim=tank.head;")

# ---------- tiro sai da ponta do canhão; faíscas na direção do tiro ----------
rep("function muzzle(x,y,z){fx('f',x,y,z,1.1,'#fff0a0',.09);",
    "function muzzle(x,y,z,a){if(a!=null){const c=Math.cos(a),sn=-Math.sin(a);for(let q=0;q<6;q++){const v=rnd(5,10),sp=rnd(-.35,.35);part(x,y,z,q%2?'#fff3a0':'#ffc860',(c-sn*sp)*v,rnd(.3,1.6),(sn+c*sp)*v,rnd(.12,.22),3,.55)}smoke(x+c*.4,y,z+sn*.4,1)}fx('f',x,y,z,1.1,'#fff0a0',.09);")
rep("shoot(tank.x+Math.cos(a)*1.2,muz,tank.z-Math.sin(a)*1.2,a,Math.max(2,rng-1.2),","shoot(tank.x+Math.cos(a)*1.75,muz,tank.z-Math.sin(a)*1.75,a,Math.max(2,rng-1.75),")
rep("muzzle(tank.x+Math.cos(a)*1.45,muz,tank.z-Math.sin(a)*1.45)","muzzle(tank.x+Math.cos(a)*1.9,muz,tank.z-Math.sin(a)*1.9,a)")
rep("part(tank.x+Math.cos(a)*1.3,muz,tank.z-Math.sin(a)*1.3,'#ffffff',0,0,0,.08,0,1.6)","part(tank.x+Math.cos(a)*1.9,muz,tank.z-Math.sin(a)*1.9,'#ffffff',Math.cos(a)*3,0,-Math.sin(a)*3,.08,0,1.6)")
n=s.count("shoot(o.x+Math.cos(sa)*1.2,o.y+1,o.z-Math.sin(sa)*1.2,sa,");s=s.replace("shoot(o.x+Math.cos(sa)*1.2,o.y+1,o.z-Math.sin(sa)*1.2,sa,","shoot(o.x+Math.cos(sa)*1.75,o.y+1,o.z-Math.sin(sa)*1.75,sa,");print('shoot units',n)
n=s.count("muzzle(o.x+Math.cos(sa)*1.4,o.y+1,o.z-Math.sin(sa)*1.4)");s=s.replace("muzzle(o.x+Math.cos(sa)*1.4,o.y+1,o.z-Math.sin(sa)*1.4)","muzzle(o.x+Math.cos(sa)*1.9,o.y+1,o.z-Math.sin(sa)*1.9,sa)");print('muzzle units',n)
# faíscas do impacto seguem a direção do tiro
rep("function impact(b,g){catNear(b.x,b.z);","function impact(b,g){catNear(b.x,b.z);for(let q=0;q<5;q++)part(b.x,b.y+.1,b.z,q%2?'#fff3a0':'#ffc860',b.vx*rnd(.1,.3)+rnd(-1.5,1.5),rnd(1,3.5),b.vz*rnd(.1,.3)+rnd(-1.5,1.5),rnd(.15,.3),6,.5);")
open(p,'w').write(s); print('ok')
