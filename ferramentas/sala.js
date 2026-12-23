/* ================= CENÁRIO 2: A SALA (3,6 × 5 m; 1 unidade = 4 cm) ================= */
// u,v = posição dentro da sala: u de oeste a leste (0–90), v da parede do fundo até a porta do deque (0–125)
const RU=u=>ROOM.x0+u,RV=v=>ROOM.z0+v;const SALAX={walls:[],cush:[],ct:28,ck:0,lift:0};
if(SALA){
  // tira o quintal inteiro e deixa o piso plano
  {const keep=new Set([water,sun,sun.target,hemi,rimL,rimL.target]);scene.children.slice().forEach(o=>{if(keep.has(o)||o.isLight||o.isCamera)return;scene.remove(o);disposeObj(o)})}
  water.visible=false;OBS.length=0;SURF.length=0;DECOR.length=0;BALLS.length=0;RES.length=0;GRASSCH.length=0;GH.fill(.6);GHO.fill(.6);TYG.fill(T.DECK);
  for(let k=0;k<tpos.count;k++)tpos.setY(k,.6);
  const G=(x,y,z,p)=>{const g=new THREE.Group();g.position.set(x,y,z);(p||scene).add(g);return g};
  const wall=(x,z,w,d,top)=>addObs({x,z,hw:w/2,hd:d/2,top:top||60,name:'Parede',fixed:true});
  // piso de tábuas, tapete e o chão dos cômodos vizinhos
  const planks=ctex('salaf',512,512,(c,w,h)=>{const C=['#c89a63','#bd8e58','#d0a46d','#c4955f','#b98a55'];for(let r=0;r<8;r++){const off=(r%2)*128+(r%3)*50;for(let k=-1;k<4;k++){c.fillStyle=C[(r*3+k*2+7)%5];c.fillRect(k*190+off%190,r*64,190,64);for(let i=0;i<7;i++){c.strokeStyle='rgba(100,60,25,.16)';c.lineWidth=1+Math.random();c.beginPath();const y=r*64+6+Math.random()*52,x=k*190+off%190;c.moveTo(x+4,y);c.bezierCurveTo(x+60,y+5,x+120,y-5,x+186,y+2);c.stroke()}c.fillStyle='rgba(70,40,15,.55)';c.fillRect(k*190+off%190,r*64,2,64)}c.fillStyle='rgba(70,40,15,.55)';c.fillRect(0,r*64,w,2)}},true);planks.repeat.set(3,4.2);
  const flat=(x,z,w,d,y,m)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(w,d),m);q.rotation.x=-Math.PI/2;q.position.set(x,y,z);q.receiveShadow=true;scene.add(q);return q};
  flat(RU(45),RV(62.5),90,125,.6,new THREE.MeshPhongMaterial({map:planks,color:'#dcd2c6',shininess:30,specular:0x2a221a}));
  flat(75,190,460,460,.1,new THREE.MeshBasicMaterial({color:'#4a382b'}));
  const tile=ctex('salat',128,128,(c,w,h)=>{c.fillStyle='#e9f0f3';c.fillRect(0,0,w,h);c.strokeStyle='#b9c8d0';c.lineWidth=4;c.strokeRect(0,0,w,h)},true);tile.repeat.set(5,4);
  flat(RU(118),RV(27),52,50,.58,new THREE.MeshPhongMaterial({map:tile,shininess:80}));// cozinha
  flat(RU(60),RV(152),120,50,.3,new THREE.MeshPhongMaterial({map:woodBoard(0).map,shininess:12}));// deque lá fora
  const rug=ctex('salar',512,400,(c,w,h)=>{c.fillStyle='#96403c';c.fillRect(0,0,w,h);const fr=(m,col,l)=>{c.strokeStyle=col;c.lineWidth=l;c.strokeRect(m,m,w-2*m,h-2*m)};fr(10,'#f0dcae',10);fr(30,'#2f4a6d',16);fr(48,'#f0dcae',5);
    for(let j=0;j<4;j++)for(let i=0;i<6;i++){const x=90+i*66,y=88+j*75;c.fillStyle=(i+j)%2?'#f0dcae':'#2f4a6d';c.beginPath();c.moveTo(x,y-26);c.lineTo(x+22,y);c.lineTo(x,y+26);c.lineTo(x-22,y);c.fill();c.fillStyle='#d9923b';c.beginPath();c.arc(x,y,8,0,7);c.fill()}speckle(c,w,h,5000,['rgba(255,255,255,.07)','rgba(0,0,0,.09)'],1,2.5)});
  {const r=mesh(BX(46,.18,33),new THREE.MeshPhongMaterial({map:rug,shininess:2}),RU(39),.64,RV(105.5));r.castShadow=false;const fm=mat('#f0dcae',{shininess:4});for(const s of[-1,1])for(let k=0;k<33;k++){const f=mesh(BX(1.5,.08,.35),fm,RU(39)+s*23.6,.64,RV(89.6+k));f.castShadow=false}}
  // paredes: só aparecem as que estão do outro lado da câmera, como numa casa de boneca
  const WH=58,paint=new THREE.MeshPhongMaterial({map:ctex('salaw',256,256,(c,w,h)=>{c.fillStyle='#f3e4c4';c.fillRect(0,0,w,h);for(let x=0;x<w;x+=32){c.fillStyle='rgba(214,178,120,.28)';c.fillRect(x,0,14,h)}speckle(c,w,h,700,['rgba(120,90,50,.05)','rgba(255,255,255,.12)'],1,3)},true),shininess:4});paint.map.repeat.set(3,1);
  const white=mat('#fbf8f0',{shininess:40}),mkW=(nx,nz,px,pz)=>{const g=G(0,0,0);SALAX.walls.push({g,nx,nz,px,pz});return g};
  const seg=(g,x,z,w,d,y0,y1)=>{const m=mesh(BX(w,y1-y0,d),paint,x,(y0+y1)/2,z,g);m.castShadow=false;if(y0<1){const b=mesh(BX(w+(w<d?.8:0),3,d+(d<w?.8:0)),white,x,2.1,z,g);b.castShadow=false}return m};
  const wN=mkW(0,1,75,RV(0)),wS=mkW(0,-1,75,RV(125)),wW=mkW(1,0,RU(0),190),wE=mkW(-1,0,RU(90),190);
  seg(wN,RU(45),RV(-1),94,2,0,WH);seg(wW,RU(-1),RV(62.5),2,125,0,WH);
  seg(wS,RU(22.5),RV(126),49,2,0,WH);seg(wS,RU(82),RV(126),20,2,0,WH);seg(wS,RU(59.5),RV(126),25,2,51,WH);
  seg(wE,RU(91),RV(7),2,16,0,WH);seg(wE,RU(91),RV(83),2,86,0,WH);seg(wE,RU(91),RV(27.5),2,25,51,WH);
  for(const v of[14.3,40.7])mesh(BX(3.4,52,1.6),white,RU(90.6),26,RV(v),wE);mesh(BX(3.4,2,28),white,RU(90.6),51.5,RV(27.5),wE);
  for(const u of[46.3,72.7])mesh(BX(1.6,52,3.4),white,RU(u),26,RV(125.6),wS);mesh(BX(28,2,3.4),white,RU(59.5),51.5,RV(125.6),wS);
  {const gl=new THREE.MeshPhongMaterial({color:'#bfe3ff',transparent:true,opacity:.4,shininess:140});for(const u of[53.2,65.8]){mesh(BX(12,48,.5),gl,RU(u),25.5,RV(126),wS).castShadow=false;for(const y of[2,26,50])mesh(BX(12.4,1.4,.9),white,RU(u),y,RV(126),wS)}mesh(BX(1.4,50,1),white,RU(59.5),25.5,RV(126),wS)}
  // janela com o quintal lá fora e quadros
  {const vw=new THREE.MeshBasicMaterial({map:ctex('salavw',256,160,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#7cc4f5');g.addColorStop(.6,'#cfeaff');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#fff';for(const[x,y,r]of[[60,40,16],[78,36,20],[98,42,14],[190,30,14],[206,34,16]]){c.beginPath();c.arc(x,y,r,0,7);c.fill()}c.fillStyle='#4f9e40';c.beginPath();c.arc(40,120,34,0,7);c.arc(210,118,40,0,7);c.fill();c.fillStyle='#6fbd52';c.fillRect(0,118,w,42)})});
   const g=G(RU(.2),33,RV(46),wW);mesh(BX(.3,24,34),vw,0,0,0,g).castShadow=false;for(const z of[-17.5,0,17.5])mesh(BX(1.4,26,1.4),white,.4,0,z,g);for(const y of[-12.5,12.5])mesh(BX(1.8,1.6,37),white,.5,y,0,g);
   const cur=mat('#e58a4a',{shininess:5});for(const s of[-1,1])for(let k=0;k<5;k++)mesh(CY(1.1,1.3,32,10),cur,1.2,-1,s*(19+k*1.9),g);mesh(CY(.5,.5,58,10),mat('#8a5a2e'),1.4,16,0,g).rotation.x=Math.PI/2;
   const pic=(u,y,w,h,c1,c2)=>{const q=G(RU(u),y,RV(.3),wN);mesh(BX(w+2,h+2,.8),mat('#7a4f2a'),0,0,0,q);mesh(BX(w,h,.3),mat(c1),0,0,.5,q);mesh(SP(h*.24,20,14),c2,w*.12,h*.05,.4,q).scale.z=.15;mesh(BX(w,h*.3,.2),mat(c2),0,-h*.35,.62,q)};pic(20,40,16,11,'#bfe3ff','#5fae4b');pic(68,42,20,13,'#ffd9a0','#e07a4a');pic(43,46,8,10,'#cfe8c4','#8a5bbf')}
  wall(RU(45),RV(-2),96,4);wall(RU(45),RV(127),96,4);wall(RU(-2),RV(62.5),4,130);wall(RU(92),RV(62.5),4,130);
  // porta da cozinha: abre quando o dinossauro cai
  {const g=G(RU(90.6),.6,RV(15.2));const dm=new THREE.MeshPhongMaterial({map:woodTex('sdoor','#d98b4a','#8a4a1c'),shininess:45});mesh(BX(1.6,49.5,24.4),dm,0,24.8,12.2,g);for(const[y,h]of[[12.5,19],[36,20]])for(const z of[6.7,17.7])mesh(BX(2,h,8.2),mat('#c4763a',{shininess:40}),0,y,z,g);for(const s of[-1,1])mesh(SP(1,16,12),mat('#f2c230',{shininess:140}),s*1.7,24,22,g);PROT.add(g);DOOR.piv=g;DOOR.s=-1;DOOR.open=DOOR.want=0}
  // ===== móveis =====
  const leg=(x,z,r,h,c)=>{mesh(CY(r,r*.75,h,14),c,x,.6+h/2,z)};const dkw='#7a4a26',wm=k=>tmat('sw'+k,woodTex('sala'+k,['#a4683a','#8a5a34','#c08a55'][k],'#4a2a12'),{shininess:40});
  // sofá: o encosto e os braços são muro; o assento é um platô onde dá para subir pela rampa de livro
  {const x=RU(37),z=RV(73),c=new THREE.MeshPhongMaterial({map:ctex('sofa',128,128,(c,w,h)=>{c.fillStyle='#4c7fb8';c.fillRect(0,0,w,h);speckle(c,w,h,2600,['rgba(255,255,255,.10)','rgba(10,30,70,.16)'],1,2.4)},true),shininess:6}),c2=c.clone();c2.color.set('#c9dcff');const g=G(x,.6,z);
   mesh(rbox(42,7.4,21.5,1.2),c,0,5.2,0,g);mesh(rbox(42,17,5.4,2),c,0,14.2,-8.4,g);for(const s of[-1,1]){mesh(rbox(4.4,13.4,21.8,1.9),c,s*19,8.4,0,g);mesh(rbox(16.4,3.2,15.8,1.3),c2,s*8.35,10.2,2.7,g);mesh(rbox(15.6,9.6,3.2,1.4),c2,s*8.3,16,-5,g).rotation.x=-.14}
   for(const a of[-18,18])for(const b of[-8,8])mesh(CY(.9,.6,2.2,12),dkw,a,.6,b,g);
   const p1=mesh(PILLOWG,FAB[2],-13,14.4,-1.2,g);p1.scale.set(8,7.4,3);p1.rotation.set(-.35,.3,.1);const p2=mesh(PILLOWG,FAB[4],13.4,14.2,-1.4,g);p2.scale.set(7.4,7,3);p2.rotation.set(-.35,-.35,-.1);
   addObs({x,z:z-8,hw:21,hd:3.4,top:23,name:'Encosto do sofá',g,fixed:true});for(const s of[-1,1])addObs({x:x+s*19,z:z+1,hw:2.2,hd:10,top:15.6,name:'Braço do sofá',fixed:true});
   const s=addSurf(x,z+2.6,1,0,16.9,8.3,12.4,12.4,T.BOOK);s.fixed=true;
   const rp=ramp(RU(26),RV(110),RU(26),RV(83.6),5.4,.6,12.4,BOOKCOL[0]);rp.hp=60;SALAX.seat=[x,z+3]}
  // pufe e luminária: formam as duas passagens do leste
  {const x=RU(72),z=RV(72),g=G(x,.6,z);mesh(lathe('pufe',[[0,0],[4.9,0],[5.4,1],[5.5,4.6],[5,6.6],[3,7.4],[0,7.5]],36),new THREE.MeshPhongMaterial({color:'#e8963a',shininess:14}),0,0,0,g);for(let k=0;k<12;k++){const a=k*.5236;const q=mesh(CY(.13,.13,6.2,6),'#c4722a',Math.cos(a)*5.45,3.4,Math.sin(a)*5.45,g);q.castShadow=false}mesh(SP(.7,14,10),'#c4722a',0,7.5,0,g).scale.y=.5;addObs({x,z,r:5.4,top:8,name:'Pufe',g,fixed:true})}
  {const x=RU(86),z=RV(58),g=G(x,.6,z);mesh(CY(2.6,3,.8,28),'#3a3f48',0,.4,0,g,{shininess:90});mesh(CY(.32,.32,44,12),'#3a3f48',0,22,0,g,{shininess:90});const sh=new THREE.MeshPhongMaterial({color:'#ffe9b8',emissive:'#ffcf7a',emissiveIntensity:.5,side:THREE.DoubleSide});mesh(CY(4.2,6.4,8,28,1),sh,0,45,0,g).castShadow=false;LAMPS.push(sh);addObs({x,z,r:2.8,top:46,name:'Luminária',g,fixed:true});lampLight0.push(x,46,z)}
  // rack com a televisão
  {const x=RU(5.6),z=RV(103),g=G(x,.6,z);mesh(rbox(10.6,1,33,.3),wm(1),0,11.4,0,g);mesh(rbox(10.6,1,33,.3),wm(1),0,1.6,0,g);for(const a of[-16,-5.4,5.4,16])mesh(BX(10,9,.9),wm(1),0,6.4,a,g);mesh(BX(.6,8.8,10),mat('#5e3a1f'),5,6.4,0,g);mesh(SP(.5,12,8),mat('#f2c230',{shininess:120}),5.5,6.4,3.8,g);
   mesh(BX(5,2.2,8),mat('#23252b',{shininess:80}),.6,3.4,-10.6,g);mesh(BX(5.2,.5,8.2),mat('#3b3f48'),.6,4.7,-10.6,g);[['#d9473f',0],['#3a7bd5',1.3],['#2f9a5a',2.6],['#e8a13a',3.9]].forEach(([c,o])=>mesh(BX(6,6.4,1.1),mat(c),.5,5.3,8+o,g));
   mesh(rbox(1.4,17.5,29,.4),mat('#15171c',{shininess:110,specular:0x777777}),-1.4,22.6,0,g);mesh(BX(.2,15.6,27),SALAX.tv=new THREE.MeshBasicMaterial({map:ctex('tv',256,150,(c,w,h)=>{const q=c.createLinearGradient(0,0,0,h);q.addColorStop(0,'#3a2a8a');q.addColorStop(1,'#e0609a');c.fillStyle=q;c.fillRect(0,0,w,h);c.fillStyle='#ffd23f';c.beginPath();c.arc(190,46,22,0,7);c.fill();c.fillStyle='#2b1a5e';c.beginPath();c.moveTo(0,150);for(let x=0;x<=w;x+=16)c.lineTo(x,104+Math.sin(x*.05)*18);c.lineTo(w,150);c.fill();c.fillStyle='#fff';c.fillRect(70,70,44,20);c.fillRect(84,58,20,14);c.fillRect(102,62,26,5);c.fillStyle='#15171c';for(let k=0;k<4;k++){c.beginPath();c.arc(76+k*11,92,5,0,7);c.fill()}})}),-.6,22.6,0,g).castShadow=false;mesh(BX(3,2.6,3),mat('#15171c'),-1.4,12.8,0,g);
   addObs({x,z,hw:5.4,hd:16.6,top:13,name:'Rack da TV',g,fixed:true})}
  // mesa de centro (passa por baixo) com controle remoto em cima
  const glass=new THREE.MeshPhongMaterial({color:'#cfeefa',transparent:true,opacity:.26,shininess:160,specular:0xffffff,depthWrite:false});
  {const x=RU(42),z=RV(101);for(const a of[-8.6,8.6])for(const b of[-5,5]){leg(x+a,z+b,.75,9.6,dkw);addObs({x:x+a,z:z+b,r:.75,top:10,name:'Pé da mesa de centro',fixed:true})}const g=G(x,10.4,z);for(const s of[-1,1]){mesh(BX(19.6,.9,1.1),wm(0),0,0,s*5.9,g);mesh(BX(1.1,.9,11.6),wm(0),s*9.3,0,0,g)}const q=mesh(BX(17.6,.3,10.8),glass,0,.1,0,g);q.castShadow=false}
  // mesa de jantar: o forte de almofadas do computador fica embaixo dela
  {const x=B2.x,z=B2.z;for(const a of[-20,20])for(const b of[-13.5,13.5]){leg(x+a,z+b,1.25,18,dkw);addObs({x:x+a,z:z+b,r:1.25,top:19,name:'Pé da mesa',fixed:true})}const g=G(x,19,z);for(const s of[-1,1]){mesh(BX(45,1.3,2),wm(1),0,0,s*15.4,g);mesh(BX(2,1.3,29),wm(1),s*21.5,0,0,g)}const q=mesh(BX(41.4,.35,29),glass,0,.2,0,g);q.castShadow=false}
  // estante cheia de livros na parede do fundo, entre o forte e o dinossauro
  {const x=RU(50.5),z=RV(3.4),g=G(x,.6,z);mesh(BX(.8,46,6),wm(2),-4.6,23,0,g);mesh(BX(.8,46,6),wm(2),4.6,23,0,g);mesh(BX(10,46,.5),wm(2),0,23,-2.8,g);for(let k=0;k<5;k++){mesh(BX(9.2,.8,6),wm(2),0,1+k*11,0,g);if(k<4){let a=-4;while(a<3.4){const w=.7+R()*.9,h=6+R()*3;mesh(BX(w,h,4.4),mat(BOOKCOL[(R()*5)|0]),a+w/2,1.4+k*11+h/2,.2,g);a+=w+.06}}}addObs({x,z,hw:5,hd:3.2,top:46,name:'Estante',g,fixed:true})}
  // planta no canto
  {const x=RU(83.5),z=RV(118),g=G(x,.6,z);mesh(lathe('vasoS',[[0,0],[3,0],[4.2,7],[4.5,7.4],[4,7.6],[3.6,6.8],[0,6.6]],28),'#e6e0d4',0,0,0,g,{shininess:70});const lm=tmat('plS',leafTex('#3f9a4a','#1f6a2e'),{side:THREE.DoubleSide,shininess:30});for(let k=0;k<16;k++){const l=new THREE.Mesh(leafGeo(15,3,'plS'),lm);l.position.y=6.6;l.rotation.order='YXZ';l.rotation.y=k*2.4;l.rotation.x=.25+(k%4)*.24;l.castShadow=true;g.add(l)}addObs({x,z,r:4.2,top:9,name:'Vaso de planta',g,fixed:true})}
  RES.push([RU(26),RV(98),13],[RU(42),RV(101),11],[RU(37),RV(73),24]);
  // brinquedos espalhados: cobertura que quebra
  [[10,58],[46,56],[84,78],[66,90],[8,46],[30,52]].forEach(([u,v])=>{const[a,b]=spot(RU(u),RV(v),2.6);blockPile(a,b)});
  [[60,52],[16,50],[78,100],[72,84],[14,82]].forEach(([u,v])=>{const[a,b]=spot(RU(u),RV(v),1.4);cup(a,b)});[[40,50],[80,88]].forEach(([u,v])=>{const[a,b]=spot(RU(u),RV(v),2.8);cardCastle(a,b)});
  {const[a,b]=spot(RU(70),RV(54),3);ball(a,b,2.2,'soccer');const[c,d]=spot(RU(10),RV(66),2);ball(c,d,1.3,'tennis')}
  [[78,64,5,7,1],[56,56,6,4,3],[6,72,4,6,2],[74,112,6,5,4]].forEach(([u,v,w,d,c])=>{const[a,b]=spot(RU(u),RV(v),3.6);book(a,b,w,d,.45,BOOKCOL[c])})
}
// almofadas caem do sofá e fecham uma passagem até alguém derrubar (ou até alguém da casa arrumar)
function updSala(dt){if(!SALA)return;const cp=camera.position;for(const w of SALAX.walls)w.g.visible=(cp.x-w.px)*w.nx+(cp.z-w.pz)*w.nz>0;if(paused)return;
  for(let i=SALAX.cush.length-1;i>=0;i--){const c=SALAX.cush[i];c.t+=dt;if(c.fall>0){c.fall=Math.max(0,c.fall-dt*1.5);c.g.position.y=.6+c.fall*c.fall*26;if(!c.fall){sfx('boom',c.o.x,c.o.z,.35);for(let k=0;k<12;k++){const a=k*.52;part(c.o.x+Math.cos(a)*3,1,c.o.z+Math.sin(a)*3,'#e8dcc4',Math.cos(a)*3,1,Math.sin(a)*3,.7,3,1.6)}}}
    if(!c.o.dead&&c.t>50){c.g.scale.multiplyScalar(Math.max(.01,1-dt*4));if(c.g.scale.x<.08){c.o.dead=true;c.o.gone=true;scene.remove(c.g)}}if(c.o.dead){SALAX.cush.splice(i,1);NAV.dirty=true}}
  if(MODE==='battle'&&startT&&!won){SALAX.ct-=dt;if(SALAX.ct<=0){SALAX.ct=34+Math.random()*22;if(SALAX.cush.length<2){const S=[[62.5,72],[83,70],[8,74],[62.5,80],[82,80]],k=SALAX.ck++%S.length,x=RU(S[k][0]),z=RV(S[k][1]);
      if(!OBS.some(o=>!o.dead&&obsHit(o,x,z,3))&&Math.hypot(tank.x-x,tank.z-z)>6&&!SURF.some(s=>!s.dead&&surfY(s,x,z)>-90)){const P=pillow(x,z,6.4,6.4,3,Math.random()*3,0,k,true);const o=addObs({x,z,r:3.1,top:3.6,hp:5,team:'n',g:P.g,debris:['#ffffff','#ffffff','#ffd27a','#9fb8ff'],dsize:.5,flat:true,reward:{pc:4},name:'Almofada do sofá'});SALAX.cush.push({o,g:P.g,t:0,fall:1});NAV.dirty=true;toast('Uma almofada caiu do sofá e fechou uma passagem!')}}}}}
