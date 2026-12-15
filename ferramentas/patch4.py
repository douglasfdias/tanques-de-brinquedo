p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:100]); s=s.replace(a,b)

# ================= água: mapa de profundidade lido pelo shader da água =================
rep("water.rotation.x=-Math.PI/2;water.position.set(W/2,0,D/2);scene.add(water);",
"""water.rotation.x=-Math.PI/2;water.position.set(W/2,0,D/2);scene.add(water);
// profundidade por ponto do quintal (0 = seco, 255 = fundo do rio). A água fica clara e transparente no raso e azul-escura no fundo, com espuma na beirada
const DEPW=W+1,DEPD=D+1,DEPA=new Uint8Array(DEPW*DEPD*4),depTex=new THREE.DataTexture(DEPA,DEPW,DEPD,THREE.RGBAFormat);
depTex.magFilter=depTex.minFilter=THREE.LinearFilter;depTex.wrapS=depTex.wrapT=THREE.ClampToEdgeWrapping;depTex.generateMipmaps=false;
function depthPaint(i0,j0,i1,j1){i0=Math.max(0,i0);j0=Math.max(0,j0);i1=Math.min(W,i1);j1=Math.min(D,j1);for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const h=GH[gi(i,j)],k=(j*DEPW+i)*4;DEPA[k]=h>=0?0:Math.min(255,Math.round(-h/1.3*255));DEPA[k+3]=255}depTex.needsUpdate=true}
water.material.onBeforeCompile=sh=>{sh.uniforms.depT={value:depTex};
  sh.vertexShader='varying vec2 vWxz;\\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\nvWxz=(modelMatrix*vec4(transformed,1.)).xz;');
  sh.fragmentShader='uniform sampler2D depT;varying vec2 vWxz;\\n'+sh.fragmentShader.replace('#include <color_fragment>',
   '#include <color_fragment>\\nfloat dp=texture2D(depT,(vWxz+.5)/vec2('+DEPW+'.,'+DEPD+'.)).r;float deep=smoothstep(.34,.52,dp);\\n'+
   'vec3 shallowC=diffuse*vec3(.95,1.12,1.08)+vec3(.12,.16,.1);vec3 deepC=vec3(.06,.22,.5);\\n'+
   'diffuseColor.rgb=mix(shallowC,deepC,deep);diffuseColor.a=mix(.42,.9,smoothstep(.02,.5,dp));\\n'+
   'float foam=(1.-smoothstep(.0,.07,dp))*step(.003,dp);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.),foam*.75);diffuseColor.a=max(diffuseColor.a,foam*.85);')};""")

# ================= crateras: raso, fundo e água que invade =================
rep("""function crater(x,z,r,dep,col){markDirty(x-r-1,z-r-1,x+r+1,z+r+1);const i0=Math.max(0,Math.floor(x-r)),i1=Math.min(W,Math.ceil(x+r)),j0=Math.max(0,Math.floor(z-r)),j1=Math.min(D,Math.ceil(z+r));
  for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const d=Math.hypot(i-x,j-z);if(d>r)continue;const k=gi(i,j),f=1-(d/r)**2;const old=GH[k];GH[k]=Math.max(old-dep*f,Math.min(old,-.35))}""",
"""const DEEP_H=-.55;// abaixo disso a água é funda: ninguém passa
// um buraco que encosta em água funda (rio, lagoa ou outro buraco fundo) é invadido por ela
function touchesDeep(x,z,r){const a=Math.max(0,Math.floor(x-r)),b=Math.min(W,Math.ceil(x+r)),c=Math.max(0,Math.floor(z-r)),d=Math.min(D,Math.ceil(z+r));
  for(let j=c;j<=d;j++)for(let i=a;i<=b;i++)if(GH[gi(i,j)]<DEEP_H-.05&&Math.hypot(i-x,j-z)<=r)return true;return false}
function crater(x,z,r,dep,col){markDirty(x-r-1,z-r-1,x+r+1,z+r+1);const i0=Math.max(0,Math.floor(x-r)),i1=Math.min(W,Math.ceil(x+r)),j0=Math.max(0,Math.floor(z-r)),j1=Math.min(D,Math.ceil(z+r));
  const wet=!col&&touchesDeep(x,z,r+1.3);
  for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const d=Math.hypot(i-x,j-z);if(d>r)continue;const k=gi(i,j),f=1-(d/r)**2;const old=GH[k];
    // chão seco cava devagar; onde já tem água cava mais (a 2ª vez na poça deixa funda)
    let nh=old-dep*f*(old<0&&!col?2.6:1);if(wet){nh=Math.min(nh,lerp(old,-1.05,f));if(nh<0)nh=Math.min(nh,DEEP_H-.07)}
    GH[k]=Math.min(old,Math.max(nh,-1.3))}
  depthPaint(i0,j0,i1,j1);""")
# tipo de chão e minimapa: raso e fundo
rep("""    if(h<0&&TYG[k]!==T.DEEP){TYG[k]=T.SHALLOW;mmPix(i,j)}else if(col==='#5a3c22'&&h>=0){TYG[k]=T.MUD;mmPix(i,j)}}""",
"""    if(h<DEEP_H){if(TYG[k]!==T.DEEP){TYG[k]=T.DEEP;mmPix(i,j);NAV.dirty=true}}else if(h<0){if(TYG[k]!==T.SHALLOW){TYG[k]=T.SHALLOW;mmPix(i,j)}}else if(col==='#5a3c22'){TYG[k]=T.MUD;mmPix(i,j)}}""")
rep("if(!col)paintTerr(x,z,r*.55,'#241c16',.9,true);normDirty=true;surfDirty=true;mow(x,z,r);antsCrater(x,z,r)}",
    "if(!col)paintTerr(x,z,r*.55,'#241c16',.9,true);waterTint(x,z,r+.5);normDirty=true;surfDirty=true;mow(x,z,r);antsCrater(x,z,r);sinkCheck(x,z,r+.5)}\n"
    "// o fundo debaixo d'água: areia clara no raso, escuro no fundo\n"
    "const _wS=new THREE.Color('#cdb27a'),_wD=new THREE.Color('#24465a');\n"
    "function waterTint(x,z,r){const i0=Math.max(0,Math.floor((x-r)*RS)),i1=Math.min(W*RS,Math.ceil((x+r)*RS)),j0=Math.max(0,Math.floor((z-r)*RS)),j1=Math.min(D*RS,Math.ceil((z+r)*RS));\n"
    "  for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const h=terrH(i/RS,j/RS);if(h>.08)continue;const k=(j*VW+i)*3,a=(1-ss(-.12,.08,h))*.8,b=1-ss(-.8,-.45,h);\n"
    "    tcol[k]=lerp(lerp(tcol[k],_wS.r,a),_wD.r,b);tcol[k+1]=lerp(lerp(tcol[k+1],_wS.g,a),_wD.g,b);tcol[k+2]=lerp(lerp(tcol[k+2],_wS.b,a),_wD.b,b)}markDirty(x-r,z-r,x+r,z+r)}")
rep("const MM={2:'#a8784a',4:'#6b4a2a',5:'#7cc7ee',0:'#62b83c'};","const MM={2:'#a8784a',4:'#6b4a2a',5:'#8fd3f0',6:'#2a64b8',0:'#62b83c'};")
rep("5:[124,199,238],6:[58,143,216]};","5:[143,211,240],6:[42,100,184]};")

# tiro na poça rasa também cava (antes a água só espirrava); na água funda só espirra
rep("else if(terrH(b.x,b.z)<0){for(let q=0;q<8;q++)part(b.x,0,b.z,'#cfeeff',rnd(-1.5,1.5),rnd(2,5),rnd(-1.5,1.5),.6,9)}",
    "else if(terrH(b.x,b.z)<0){for(let q=0;q<8;q++)part(b.x,0,b.z,'#cfeeff',rnd(-1.5,1.5),rnd(2,5),rnd(-1.5,1.5),.6,9);if(terrH(b.x,b.z)>DEEP_H)crater(b.x,b.z,1.8,.24)}")

# ================= afundar: quem está em cima do chão que vira água funda =================
rep("var colDirty=false;",
"""var colDirty=false;
const isDeep=(x,z)=>{const g=ground(x,z);return g.k<0&&terrH(x,z)<DEEP_H};
const SINK=[];
function bubbles(x,z,n){for(let q=0;q<n;q++)part(x+rnd(-.8,.8),.05,z+rnd(-.8,.8),q%2?'#e8f8ff':'#bfe6ff',rnd(-.4,.4),rnd(1,2.4),rnd(-.4,.4),.7,2,.6)}
function sinkCheck(x,z,r){
  if(PL.dead<=0&&!(PL.sink>0)&&tank.g.visible&&Math.hypot(tank.x-x,tank.z-z)<r+1.5&&isDeep(tank.x,tank.z)){PL.sink=1.4;snd(300,80,.8,'sine',.06);vib(120)}
  for(const o of OBS){if(o.dead||o.sinking||o.ball||o.ext>5||!o.g||Math.hypot(o.x-x,o.z-z)>r+o.ext+.5)continue;if(!isDeep(o.x,o.z))continue;o.sinking=1.4;SINK.push(o)}
  PICK.forEach(p=>{if(!p.got&&!p.carried&&Math.hypot(p.x-x,p.z-z)<r+.5&&isDeep(p.x,p.z)){p.got=true;scene.remove(p.g);disposeObj(p.g);bubbles(p.x,p.z,4)}})}
function updSink(dt){for(let n=SINK.length-1;n>=0;n--){const o=SINK[n];o.sinking-=dt;o.g.position.y-=dt*1.7;o.g.rotation.z+=dt*.35;if(Math.random()<dt*14)bubbles(o.x,o.z,1);
    if(o.sinking<=0){SINK.splice(n,1);o.sinking=0;if(o.keep&&!o.tank&&!o.isBase){o.dead=true;o.g.visible=false;NAV.dirty=true;toast('🌊 '+(o.name||'Algo')+' afundou!')}else{o.sunk=true;destroy(o);o.sunk=false}}}}""")
# destruir afundado: sem explosão nem destroços, e sem prêmio
rep("function destroy(o){o.dead=true;if(!o.mobile&&o.team!=='n')NAV.dirty=true;const y=o.top-1;",
    "function destroy(o){o.dead=true;if(!o.mobile&&o.team!=='n')NAV.dirty=true;const y=o.top-1;if(o.sunk){NAV.dirty=true;if(o.g&&!o.keep){scene.remove(o.g);disposeObj(o.g);o.gone=true}if(o.onDestroy)o.onDestroy(o);bubbles(o.x,o.z,10);if(o.isCol&&o.pt){o.pt.owner=null;o.pt.col=null;setRing(o.pt)}toast('🌊 '+(o.name||'Algo')+' afundou!');return}")
rep("function damage(o,d){if(o.dead||!o.hp)return;","function damage(o,d){if(o.dead||!o.hp||o.sinking)return;")
# tanque do jogador afundando
rep("function updTank(dt){\n  if(PL.inv>0)PL.inv-=dt;",
"""function updTank(dt){
  if(PL.inv>0)PL.inv-=dt;
  if(PL.sink>0){PL.sink-=dt;tank.y-=dt*1.7;tank.g.position.y=tank.y;tank.tilt.rotation.x+=dt*.5;aimDot.visible=false;if(Math.random()<dt*14)bubbles(tank.x,tank.z,1);
    if(PL.sink<=0){PL.sink=0;tank.g.visible=false;tank.tilt.rotation.x=0;PL.dead=4;PL.hp=0;if(MODE==='battle')updHP();bubbles(tank.x,tank.z,12);toast('🌊 Seu tanque afundou! Volta para a base em 4 s')}return}""")
# ajudantes e inimigos parados enquanto afundam
rep("  ALLY.forEach((o,i)=>{\n  if(o.dead){","  ALLY.forEach((o,i)=>{if(o.sinking)return;\n  if(o.dead){")
rep("function updEnemies(dt){for(let n=AI.list.length-1;n>=0;n--){const o=AI.list[n];if(o.dead){AI.list.splice(n,1);continue}",
    "function updEnemies(dt){for(let n=AI.list.length-1;n>=0;n--){const o=AI.list[n];if(o.dead){AI.list.splice(n,1);continue}if(o.sinking)continue;")
rep("if(!paused){t+=dt;updTank(dt);","if(!paused){t+=dt;updSink(dt);updTank(dt);")
# a rede de caminhos usa o mesmo limite de água funda
rep("if(i<2||j<2||i>=W-2||j>=D-2||(g.k<0&&terrH(x,z)<-.5))B[k]=1}","if(i<2||j<2||i>=W-2||j>=D-2||(g.k<0&&terrH(x,z)<DEEP_H))B[k]=1}")

# ================= computador: passagem cortada → outra rota; nenhuma aberta → constrói ponte =================
rep("function chooseRoute(){let best=null,bs=1e9;for(const k in CROSS){const c=CROSS[k],F=field('X'+k,c.x,c.z,2.2),sp=SPAWN[k];if(fval(F,sp[0],sp[1])>=1e9)continue;",
"""// caixa em volta de cada travessia: dá para ir do lado oeste ao leste por dentro dela?
const CBOX={N:[70,90,22,38],B:[72,98,75,85],S:[70,90,89,105]};
function crossOpen(k){if(NAV.dirty)navBuild();const[x0,x1,z0,z1]=CBOX[k],w=x1-x0,h=z1-z0,B=NAV.blocked,seen=new Uint8Array(w*h),q=[];
  for(let j=0;j<h;j++){const c=(z0+j)*W+x0;if(!B[c]){seen[j*w]=1;q.push(j*w)}}
  while(q.length){const c=q.pop(),i=c%w,j=(c/w)|0;if(i===w-1)return true;for(const[di,dj]of[[1,0],[-1,0],[0,1],[0,-1]]){const ni=i+di,nj=j+dj;if(ni<0||nj<0||ni>=w||nj>=h)continue;const n=nj*w+ni;if(seen[n]||B[(z0+nj)*W+x0+ni])continue;seen[n]=1;q.push(n)}}return false}
// onde pôr uma ponte numa travessia cortada: a linha (mesmo z) com o trecho de água funda mais curto
function bridgeSpot(k){const c=CROSS[k];let best=null;for(let z=c.z-3;z<=c.z+3;z+=.5){let xe=-1,xw=-1;
    for(let x=c.x-12;x<=c.x+12;x+=.5){if(isDeep(x,z)){if(xw<0)xw=x;xe=x}}if(xw<0)continue;
    if(terrH(xw-1.5,z)<0||terrH(xe+1.5,z)<0)continue;const L=xe-xw;if(L<18&&(!best||L<best.L))best={z,xw,xe,L}}return best}
function enemyBridge(k){const b=bridgeSpot(k);if(!b)return false;const y=Math.max(.42,ground(b.xe+1.6,b.z).y-.05,ground(b.xw-1.6,b.z).y-.05);ruler(b.xe+1.6,b.z,b.xw-1.6,b.z,y);NAV.dirty=true;navBuild();toast('🔴 O computador construiu uma ponte '+CROSS[k].n.replace('pela ','na ').replace('pelo ','no '));return true}
function chooseRoute(){let best=null,bs=1e9;for(const k in CROSS){const c=CROSS[k],F=field('X'+k,c.x,c.z,2.2),sp=SPAWN[k];if(fval(F,sp[0],sp[1])>=1e9||!crossOpen(k))continue;""")
rep("const sc=def+AI.deaths[k]*1.1+AI.camp[k]*.06+(k===AI.last?1.6:0)+Math.random()*2.4;if(sc<bs){bs=sc;best=k}}return best||'N'}",
    "const sc=def+AI.deaths[k]*1.1+AI.camp[k]*.06+(k===AI.last?1.6:0)+Math.random()*2.4;if(sc<bs){bs=sc;best=k}}return best}")
rep("  if(AI.money<cost){AI.waveT=6;return}const r=chooseRoute(),ap=chooseApproach();",
"""  if(AI.money<cost){AI.waveT=6;return}const r=chooseRoute();
  if(!r){// todas as travessias cortadas: manda um construtor fazer uma ponte
    AI.waveT=8;if(!AI.list.some(o=>!o.dead&&o.role==='bridge')&&AI.money>=15){const ks=Object.keys(CROSS).filter(k=>bridgeSpot(k)).sort((a,b)=>Math.hypot(CROSS[a].x-B2.x,CROSS[a].z-B2.z)-Math.hypot(CROSS[b].x-B2.x,CROSS[b].z-B2.z));
      if(ks.length){AI.money-=15;spawnEnemy('B','bridge',{bk:ks[0],name:'Construtor inimigo',reward:{pc:5}});toast('🟠 As passagens foram cortadas! Um construtor inimigo vai fazer uma ponte')}}return}
  const ap=chooseApproach();""")
# construtor de ponte: vai até a margem leste da travessia e coloca a régua
rep("  else if(o.role==='builder'){",
"""  else if(o.role==='bridge'){const b=bridgeSpot(o.bk);if(!b||crossOpen(o.bk)){o.role='guard';o.px=B2.x-12+rnd(-3,3);o.pz=B2.z+rnd(-6,6)}else{const tx=b.xe+2.6,tz=b.z,F=field('Y'+o.bk+Math.round(tz),tx,tz,2.5);
      if(Math.hypot(tx-o.x,tz-o.z)<3.4){hold=true;o.bt+=dt;if(Math.random()<dt*6)part(o.x,o.y+1.4,o.z,'#ffd23f',rnd(-1,1),rnd(1,2),rnd(-1,1),.4,6);if(o.bt>3){o.bt=0;enemyBridge(o.bk);o.role='guard';o.px=B2.x-12+rnd(-3,3);o.pz=B2.z+rnd(-6,6)}}
      else{dir=fieldDir(F,o.x,o.z);if(!dir){const dx=tx-o.x,dz=tz-o.z,l=Math.hypot(dx,dz)||1;dir={x:dx/l,z:dz/l}}}}}
  else if(o.role==='builder'){""")
# inimigos a caminho de uma travessia que foi cortada trocam de rota
rep("  else{const w=o.wp[o.wi];const F=field(w.k,w.x,w.z,w.sr);",
    "  else{if(o.wi===0&&o.route&&(o.rchk=(o.rchk||0)-dt)<=0){o.rchk=2;if(!crossOpen(o.route)){const r2=chooseRoute();if(r2){o.route=r2;o.wp=[{k:'X'+r2,x:CROSS[r2].x,z:CROSS[r2].z,sr:2.2}].concat(o.wp.slice(1))}}}\n    const w=o.wp[o.wi];const F=field(w.k,w.x,w.z,w.sr);")
# aviso quando uma travessia é cortada ou reaberta (só na batalha)
rep("  if(NAV.dirty){NAV.t-=dt;if(NAV.t<=0){navBuild();NAV.t=4}}",
    "  if(NAV.dirty){NAV.t-=dt;if(NAV.t<=0){navBuild();NAV.t=4;for(const k in CROSS){const op=crossOpen(k);if(AI.open&&AI.open[k]!==op)toast(op?'🌉 Dá para passar '+CROSS[k].n+' de novo':'🌊 Agora não dá mais para passar '+CROSS[k].n);(AI.open=AI.open||{})[k]=op}}}")
open(p,'w').write(s); print('ok')
