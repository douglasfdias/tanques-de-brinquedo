import re
p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:110]); s=s.replace(a,b)
# ---------- desfoque: só nas faixas de cima e de baixo, foco fixo, sem mexer nas cores do centro ----------
rep("float f=smoothstep(.16,.5,abs(vUv.y-focus));float r=f*5.;","float f=smoothstep(.3,.5,abs(vUv.y-.5));float r=f*3.2;")
rep("vec3 c=acc/n;vec3 bl=vec3(0.);for(int i=0;i<8;i++){float a=float(i)*.785+.39;bl+=max(texture2D(tC,vUv+vec2(cos(a),sin(a))*9.*px).rgb-vec3(.8),0.);}c+=bl*.3;float L=dot(c,vec3(.299,.587,.114));c=mix(vec3(L),c,.9);c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),.12);c*=vec3(1.02,1.,.97);float v=smoothstep(1.,.3,length((vUv-.5)*vec2(1.,.8)));c*=.82+.18*v;",
    "vec3 c=acc/n;float v=smoothstep(1.05,.45,length((vUv-.5)*vec2(1.,.8)));c*=.9+.1*v;")
rep("V.set(tank.x,tank.y+.8,tank.z).project(camera);const fy=clamp((V.y+1)/2,.2,.8);post.uniforms.focus.value+=(fy-post.uniforms.focus.value)*Math.min(1,dt*6);","")
s=s.replace("Desfoque de miniatura (o foco acompanha o tanque)","Desfoque de miniatura (bordas de cima e de baixo)")

# ---------- caixa de sapato em grupos: corpo, mastro, blocos ----------
L=s.index("function shoeBox(){");E=s.index("shoeBox();",L)
blk=s[L:E]
blk=blk.replace("g.position.set(B1.x,y,B1.z);scene.add(g);","g.position.set(B1.x,y,B1.z);scene.add(g);const core=new THREE.Group(),pole=new THREE.Group(),blocks=new THREE.Group();g.add(core);g.add(pole);g.add(blocks);base.core=core;base.pole=pole;base.blocks=blocks;base.bobs=[];",1)
lines=blk.split('\n')
for i,l in enumerate(lines):
    if l.startswith("  mesh(BX(5,2.4,3.8)") or l.startswith("  const door=mesh(BX(.05,1.4,1.2)") or l.startswith("  for(const zz of[-1.2,1.2])"):
        lines[i]=l.replace(",g)",",core)").replace(",g);",",core);")
    if l.startswith("  mesh(CY(.08,.08,4.6,8)"):
        lines[i]=l.replace(",g)",",pole)").replace("g.add(st)","pole.add(st)")
blk='\n'.join(lines)
s=s[:L]+blk+s[E:]
rep("const add=(x,z,w,h,d,c,stripe)=>{mesh(rbox(w,h,d,.08),c,x,h/2,z,g,{shininess:80,specular:0x444444});if(stripe)mesh(BX(w+.02,h*.25,d+.02),stripe,x,h*.6,z,g);for(let a=-1;a<=1;a+=2)for(let b2=-1;b2<=1;b2+=2)mesh(CY(.22,.22,.2,14),c,x+a*w/4,h+.1,z+b2*d/4,g,{shininess:80});addObs(",
    "const bg=base.blocks,add=(x,z,w,h,d,c,stripe)=>{mesh(rbox(w,h,d,.08),c,x,h/2,z,bg,{shininess:80,specular:0x444444});if(stripe)mesh(BX(w+.02,h*.25,d+.02),stripe,x,h*.6,z,bg);for(let a=-1;a<=1;a+=2)for(let b2=-1;b2<=1;b2+=2)mesh(CY(.22,.22,.2,14),c,x+a*w/4,h+.1,z+b2*d/4,bg,{shininess:80});base.bobs.push(addObs(")
rep("top:terrH(B1.x,B1.z)+h,team:'p',name:'Base'})};\n  add(-3.8","top:terrH(B1.x,B1.z)+h,team:'p',name:'Base'}))};\n  add(-3.8")
# ---------- níveis 3 e 4: vira caixa de brinquedo e cresce ----------
rep("function upgradeBaseMesh(lv){const g=base.g;if(lv===3){baseTower(-5.8,.2,5.2,'#3a7bd5');return}if(lv===4){baseTower(-1.2,-5.8,4.2,'#e8463a');bunting();base.star.visible=true;base.flag.scale.set(1.9,1.9,.12);return}",
    "function upgradeBaseMesh(lv){const g=base.g;if(lv===3){toyTub(1);baseTower(-6.6,.2,5.2,'#3a7bd5');return}if(lv===4){toyTub(1.22);baseTower(-1.2,-6.4,4.2,'#e8463a');bunting();base.star.visible=true;base.flag.scale.set(1.9,1.9,.12);return}")
rep("// torre de rolo de papelão:",r"""// caixa de brinquedo (nível 3 e 4): balde cinza com tampa laranja, travas azuis, adesivo de ferramentas, porta em arco,
// blocos de montar, chave de fenda e parafuso saindo por cima; no nível 4 ela cresce e ganha martelo, régua de nível e mais blocos
const tubTex=()=>ctex('tub',256,128,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#a3a8b1');g.addColorStop(1,'#7d828c');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='rgba(255,255,255,.12)';for(let x=0;x<w;x+=32)c.fillRect(x,0,3,h)},true);
const stickerTex=()=>ctex('sticker',256,160,(c,w,h)=>{c.fillStyle='#dfe9f5';c.beginPath();c.roundRect?c.roundRect(4,4,w-8,h-8,18):c.rect(4,4,w-8,h-8);c.fill();c.strokeStyle='#2b1a0e';c.lineWidth=5;c.stroke();
  c.fillStyle='#ffd23f';c.beginPath();c.ellipse(70,52,40,20,0,0,7);c.fill();c.stroke();c.fillStyle='#9fd6ff';c.beginPath();c.ellipse(55,52,12,10,0,0,7);c.ellipse(85,52,12,10,0,0,7);c.fill();
  c.fillStyle='#e8463a';c.fillRect(150,30,60,26);c.strokeRect(150,30,60,26);c.fillRect(176,56,14,50);c.strokeRect(176,56,14,50);c.fillStyle='#3a7bd5';c.fillRect(40,96,90,30);c.strokeRect(40,96,90,30);c.fillStyle='#ffd23f';c.beginPath();c.arc(64,111,8,0,7);c.fill()});
function brick(p,x,y,z,w,d,h,col){mesh(rbox(w,h,d,.08),col,x,y+h/2,z,p,{shininess:90,specular:0x555555});const nx=Math.max(1,Math.round(w/1.1)),nz=Math.max(1,Math.round(d/1.1));for(let i=0;i<nx;i++)for(let k=0;k<nz;k++)mesh(CY(.28,.28,.32,16),col,x+(i-(nx-1)/2)*w/nx,y+h+.14,z+(k-(nz-1)/2)*d/nz,p,{shininess:90})}
function toyTub(sc){const g=base.g;base.core.visible=false;base.blocks.visible=false;base.bobs.forEach(o=>o.dead=true);if(base.tub){base.g.remove(base.tub);disposeObj(base.tub)}
  const t=new THREE.Group();t.scale.setScalar(sc);g.add(t);base.tub=t;const grey=tmat('tub',tubTex(),{shininess:50,specular:0x333333}),OR='#ff8a1e',BL='#2d6fd6',RD='#e8463a',YL='#ffd23f',GY='#9aa0aa';
  mesh(rbox(8,3.6,6.4,.5),grey,0,1.8,0,t);mesh(rbox(8.2,.35,6.6,.15),'#7d828c',0,.18,0,t);
  mesh(rbox(8.7,.7,7.1,.3),OR,0,3.85,0,t,{shininess:70,specular:0x664422});mesh(rbox(7.6,.3,4.6,.2),OR,-.4,4.3,0,t,{shininess:70});for(const s2 of[-1,1])mesh(rbox(1.2,.45,2.2,.18),OR,s2*4.25,3.9,0,t,{shininess:70});
  for(const s2 of[-1,1])for(const x of[-2.6,2.6]){mesh(rbox(.9,1.1,.3,.1),BL,x,3.3,s2*3.28,t,{shininess:80});mesh(BX(.5,.12,.32),'#1a4a9a',x,3.65,s2*3.3,t)}
  const st=new THREE.Mesh(geo('stk',()=>new THREE.PlaneGeometry(4.2,2.6)),new THREE.MeshPhongMaterial({map:stickerTex(),shininess:40}));st.position.set(4.02,1.9,-.9);st.rotation.y=Math.PI/2;t.add(st);
  mesh(BX(.08,1.9,1.5),'#3a2a1a',4.0,.95,2.1,t);mesh(geo('arch3',()=>new THREE.CylinderGeometry(.75,.75,.08,16,1,false,0,Math.PI)),'#3a2a1a',4.0,1.9,2.1,t).rotation.set(0,0,Math.PI/2);mesh(SP(.1),YL,4.06,.95,2.6,t);
  // brinquedos saindo por cima
  brick(t,-2.6,4.4,-1.6,1.1,1.1,2.2,GY);brick(t,-2.6,6.6,-1.6,1.1,1.1,.9,GY);brick(t,-1.4,4.4,-1.8,1.1,2.2,1.6,BL);brick(t,-3.0,4.4,.6,1.1,1.1,1.8,GY);brick(t,1.2,4.4,-1.3,1.1,1.1,1.6,RD);brick(t,2.4,4.4,-.4,1.1,2.2,.9,BL);brick(t,.2,4.4,1.4,1.1,1.1,1.1,YL);
  const sd=new THREE.Group();sd.position.set(-.3,4.4,-.2);sd.rotation.z=.08;t.add(sd);mesh(CY(.38,.42,2.3,14),RD,0,2.6,0,sd,{shininess:90});for(let k=0;k<5;k++)mesh(BX(.1,2,.86),'#c4302a',Math.cos(k*1.25)*.38,2.6,Math.sin(k*1.25)*.38,sd).rotation.y=-k*1.25;mesh(CY(.5,.5,.25,14),RD,0,1.45,0,sd);
  for(let k=0;k<7;k++)mesh(geo('thr',()=>new THREE.TorusGeometry(.26,.07,6,14)),YL,0,.2+k*.17,0,sd,{shininess:90}).rotation.x=Math.PI/2;mesh(CY(.2,.2,1.3,10),YL,0,.7,0,sd);
  const bolt=new THREE.Group();bolt.position.set(1.4,4.4,.9);t.add(bolt);mesh(CY(.22,.22,1.4,10),YL,0,.7,0,bolt,{shininess:90});mesh(CY(.42,.42,.35,6),YL,0,1.5,0,bolt,{shininess:90});
  if(sc>1){const hm=new THREE.Group();hm.position.set(2.2,4.55,1.6);hm.rotation.set(0,.5,Math.PI/2-.2);t.add(hm);mesh(CY(.22,.22,2.4,10),RD,0,0,0,hm,{shininess:90});mesh(rbox(.7,.6,1.6,.15),BL,0,1.3,0,hm,{shininess:90});
    brick(t,-2.6,7.5,-1.6,1.1,1.1,.9,RD);brick(t,-1.4,6.0,-1.8,1.1,1.1,1.0,YL);
    const lv=new THREE.Group();lv.position.set(5.3,.35,0);lv.rotation.y=Math.PI/2;t.add(lv);mesh(rbox(6,.7,.9,.2),OR,0,0,0,lv,{shininess:80});for(const x of[-1.8,0,1.8]){mesh(rbox(.9,.4,.1,.08),'#2a6fb0',x,.05,.46,lv);mesh(CY(.12,.12,.11,10),'#7ae86a',x,.05,.5,lv,{emissive:'#1a5a1a'}).rotation.x=Math.PI/2}for(const x of[-2.8,2.8])mesh(CY(.32,.32,.3,12),OR,x,.5,0,lv)}
  mergeGroup(t);const y=terrH(B1.x,B1.z);BASEO.hw=4.4*sc;BASEO.hd=3.6*sc;BASEO.ext=Math.hypot(BASEO.hw,BASEO.hd);BASEO.top=y+4.4*sc+1;NAV.dirty=true;
  base.pole.position.set(-.8*sc,4.45*sc-2.6+(sc>1?.6:0),0);for(let q=0;q<40;q++)part(B1.x+rnd(-4,4)*sc,y+3,B1.z+rnd(-3,3)*sc,BRIGHT[q%6],rnd(-4,4),rnd(3,7),rnd(-4,4),1.1,9);shk=Math.max(shk,.5)}
// torre de rolo de papelão:""")
rep("line([-1.8,7,-1.4],[-5.8,7.6,.2]);line([-1.8,7,-1.4],[-1.2,6.6,-5.8])}",
    "const P=base.pole.position,top=[-1.8+P.x,7+P.y,-1.4+P.z];line(top,[-6.6,7.6,.2]);line(top,[-1.2,6.6,-6.4])}")

# ---------- painel da base e acesso ----------
rep('<div class="modal" id="garM" hidden>','<div class="modal" id="baseM" hidden>\n  <div class="sheet">\n    <h1 id="bmT">Base</h1>\n    <div id="bmB"></div>\n    <button class="btn" id="bmX">Fechar</button>\n  </div>\n</div>\n<div class="modal" id="garM" hidden>')
rep("<span class=\"bar\"><i id=\"baseBar\" style=\"width:100%\"></i></span></span>","<b id=\"blv\" style=\"font-size:15px\">1</b><span class=\"bar\"><i id=\"baseBar\" style=\"width:100%\"></i></span></span>")
rep('<span class="res" id="baseC" hidden title="Vida da caixa de sapato">','<span class="res pe" id="baseC" hidden title="Base: nível e vida (toque para abrir)" style="cursor:pointer">')
rep("function updBase(){if(BASEO)$('#baseBar')","function updBase(){$('#blv').textContent='Nv'+base.lvl;if(BASEO)$('#baseBar')")
rep("function openGar(){",r"""const STARS=n=>'<span style="letter-spacing:2px">'+'★'.repeat(n)+'<span style="opacity:.3">'+'★'.repeat(BMAX-n)+'</span></span>';
function openBase(){paused=true;renderBase();$('#baseM').hidden=false}
function renderBase(){const lv=base.lvl,L=BLV[lv+1],hp=BASEO?Math.round(BASEO.hp):0,mx=BASEO?BASEO.maxhp:0;$('#bmT').innerHTML=(lv>=3?'Caixa de brinquedo':'Caixa de sapato')+' <span style="color:#fff;font-size:20px">'+STARS(lv)+'</span>';
  let h='<div class="up"><div><b>Nível '+lv+' de '+BMAX+'</b><p>Vida '+hp+'/'+mx+' · área de construção '+BLV[lv].r+' passos em volta</p></div></div>';
  if(L)h+='<div class="up" style="background:#FFF6D0"><div><b>Próximo: nível '+(lv+1)+'</b><p>Área '+L.r+', vida +'+L.hp+'. Libera: '+L.un+'.</p><p><i>'+(lv+1===3?'A caixa de sapato vira uma caixa de brinquedo!':lv+1===4?'A caixa de brinquedo cresce e ganha mais brinquedos!':'Ganha blocos de montar e uma bandeira maior.')+'</i></p></div><button class="btn" id="bmUp"'+(pcs<L.c||mbs<L.m?' style="opacity:.55"':'')+'>'+L.c+' '+PCI+' + '+L.m+' 🔮</button></div>';
  else h+='<div class="up"><div><b>Nível máximo!</b><p>Sua base está completa.</p></div></div>';
  h+='<div class="up"><div><b>Garagem</b><p>'+(GAR&&!GAR.dead?'Construída. Chegue perto dela e toque no botão laranja <b>Garagem</b> (ou toque na própria garagem).':base.lvl<3?'Libera no nível 3.':'Ainda não construída: Construir → Garagem.')+'</p></div></div>';
  $('#bmB').innerHTML=h}
$('#bmX').addEventListener('click',()=>{$('#baseM').hidden=true;paused=false;last=performance.now()});
$('#bmB').addEventListener('click',e=>{if(e.target.closest('#bmUp')){levelUp();renderBase()}});
$('#baseC').addEventListener('click',()=>{if(startT&&!won)openBase()});
// tocar na base ou na garagem abre a janela delas (o raio da câmera passa perto do centro do objeto)
function rayNear(sx,sy,x,y,z,r){ndc.set(sx/SW*2-1,-(sy/SH)*2+1);ray.setFromCamera(ndc,camera);return ray.ray.distanceSqToPoint(new THREE.Vector3(x,y,z))<r*r}
function tapObject(sx,sy){const by=terrH(B1.x,B1.z);if(rayNear(sx,sy,B1.x,by+2.5,B1.z,base.lvl>=3?4.6:3.2)){openBase();return true}if(GAR&&!GAR.dead&&rayNear(sx,sy,GAR.x,GAR.top-2,GAR.z,3.2)){openGar();return true}return false}
function openGar(){""")
rep("  else if(tp&&!building&&tp.x>=SW/2&&performance.now()-tp.t<260&&Math.hypot(e.clientX-tp.x,e.clientY-tp.y)<14)tapFire=true;",
    "  else if(tp&&!building&&performance.now()-tp.t<300&&Math.hypot(e.clientX-tp.x,e.clientY-tp.y)<14){if(!tapObject(e.clientX,e.clientY)&&tp.x>=SW/2)tapFire=true}")
# botão de contexto: Garagem (perto dela, raio maior), Entrar (veículo parado), Base (perto da caixa)
rep("if(PL.dead<=0&&!(PL.sink>0)){if(GAR&&!GAR.dead){const d=doorPt();if(Math.hypot(d.x-tank.x,d.z-tank.z)<5)near={k:'gar'}}",
    "if(PL.dead<=0&&!(PL.sink>0)){if(GAR&&!GAR.dead){const d=doorPt();if(Math.hypot(d.x-tank.x,d.z-tank.z)<6||Math.hypot(GAR.x-tank.x,GAR.z-tank.z)<7)near={k:'gar'}}")
rep("vehNear=near;const b=$('#vehB');b.hidden=!near;if(near)b.querySelector('em').textContent=near.k==='gar'?'Garagem':'Entrar'}",
    "if(!near&&PL.dead<=0&&Math.hypot(B1.x-tank.x,B1.z-tank.z)<(base.lvl>=3?11:9))near={k:'base'};\n  if((near&&near.k)!==(vehNear&&vehNear.k)&&near&&near.k==='gar'&&!vehHint){vehHint=true;toast('Toque no botão laranja Garagem para trocar de veículo')}vehNear=near;const b=$('#vehB');b.hidden=!near;if(near){b.querySelector('em').textContent=near.k==='gar'?'Garagem':near.k==='base'?'Base':'Entrar';b.classList.toggle('pulse',near.k==='gar')}}\nlet vehHint=false;")
rep("$('#vehB').addEventListener('click',()=>{if(!vehNear)return;if(vehNear.k==='gar'){openGar();return}","$('#vehB').addEventListener('click',()=>{if(!vehNear)return;if(vehNear.k==='gar'){openGar();return}if(vehNear.k==='base'){openBase();return}")
rep("#vehB{right:6px;bottom:122px;","@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.12)}}#vehB.pulse{animation:pulse 1s infinite}\n#vehB{right:6px;bottom:122px;")
# garagem: não abre sozinha (pausava o jogo); aviso claro
rep("banner('GARAGEM!','Chegue na porta e toque em Garagem','good');setTimeout(openGar,900)}","banner('GARAGEM!','Chegue perto e toque no botão laranja Garagem','good')}")
# no subir de nível pela paleta, atualiza o painel e o HUD
rep("if(BASEO){BASEO.maxhp+=L.hp;BASEO.hp+=L.hp;updBase()}","if(BASEO){BASEO.maxhp+=L.hp;BASEO.hp+=L.hp}updBase();")
s=s.replace("window.__dbg={","window.__dbg={openBase,toyTub,",1)
open(p,'w').write(s);print('ok')
