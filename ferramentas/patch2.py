p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:90]); s=s.replace(a,b)

# --- opções novas no menu: 30 quadros e painel de desempenho
rep('<p class="small" style="margin:2px 0 0">O jogo baixa a qualidade sozinho se o celular ficar lento.</p>',
    '<p class="small" style="margin:2px 0 0">O jogo baixa a qualidade sozinho se o celular ficar lento.</p><label class="tog"><input type="checkbox" id="capC"> Limitar a 30 quadros por segundo (o celular esquenta menos)</label><label class="tog"><input type="checkbox" id="perfC"> Mostrar painel de desempenho (para testes)</label>')
rep('<div id="toast" role="status"></div>',
    '<div id="toast" role="status"></div>\n  <div id="perf" hidden style="position:absolute;left:50%;bottom:calc(env(safe-area-inset-bottom,0px) + 64px);transform:translateX(-50%);background:rgba(15,21,48,.82);color:#fff;font:600 11px/1.3 ui-monospace,Menlo,monospace;padding:4px 8px;border-radius:8px;white-space:pre;pointer-events:none"></div>')

# --- sombras: tipo fixo desde o início; a qualidade nunca troca shaders no meio do jogo
rep("sun.shadow.mapSize.set(q===2?2048:1024,q===2?2048:1024);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}renderer.shadowMap.type=q===2?THREE.PCFSoftShadowMap:THREE.PCFShadowMap;\n  if(q===0&&shadOn){shadOn=false;sun.castShadow=false;$('#shadC').checked=false}",
    "const ms=q===2?2048:q===1?1024:512;if(sun.shadow.mapSize.x!==ms){sun.shadow.mapSize.set(ms,ms);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}")
rep("renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=true;",
    "renderer.shadowMap.type=isTouch?THREE.PCFShadowMap:THREE.PCFSoftShadowMap;renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=true;\n"
    "let cap30=false;try{cap30=localStorage.getItem('tq_cap')==='1'}catch(e){}\n"
    "const PERF={on:false,fr:0,acc:0,worst:0,hitch:0,hitchMax:0,upd:0,updN:0,t:0};try{PERF.on=localStorage.getItem('tq_perf')==='1'}catch(e){}")
# atualização das sombras: leve atualiza a cada 3 quadros
rep("function perfTick(dt){frameN++;if(frameN%2===0||QUAL===2)renderer.shadowMap.needsUpdate=true;if(paused)return;\n  fpsAcc+=dt;fpsN++;fpsT+=dt;if(fpsT<2.5)return;const fps=fpsN/fpsAcc;fpsAcc=fpsN=fpsT=0;if(qualHold>0){qualHold--;return}\n  if(fps<38&&QUAL>0){applyQual(QUAL-1);qualHold=2}}",
    "function perfTick(dt){frameN++;if(QUAL===2||cap30||frameN%(QUAL===0?3:2)===0)renderer.shadowMap.needsUpdate=true;if(paused)return;\n  fpsAcc+=dt;fpsN++;fpsT+=dt;if(fpsT<2.5)return;const fps=fpsN/fpsAcc;fpsAcc=fpsN=fpsT=0;if(qualHold>0){qualHold--;return}\n  if(fps<(cap30?25:38)&&QUAL>0){applyQual(QUAL-1);qualHold=2}}")
# --- desfoque: só calcula onde existe desfoque (faixas de cima e de baixo)
rep("float r=f*5.;vec3 acc=texture2D(tC,vUv).rgb;float n=1.;for(int i=0;i<10;i++){float a=float(i)*2.39996;float rr=r*sqrt((float(i)+.5)/10.);acc+=texture2D(tC,vUv+vec2(cos(a),sin(a))*rr*px).rgb;n+=1.;}vec3 c=acc/n;",
    "float r=f*5.;vec3 acc=texture2D(tC,vUv).rgb;float n=1.;if(r>.35){for(int i=0;i<10;i++){float a=float(i)*2.39996;float rr=r*sqrt((float(i)+.5)/10.);acc+=texture2D(tC,vUv+vec2(cos(a),sin(a))*rr*px).rgb;n+=1.;}}vec3 c=acc/n;")

# --- quadro: limite de 30, limpeza periódica, painel
rep("function frame(now){const rdt=(now-last)/1000,dt=Math.min(.05,rdt);last=now;perfTick(Math.min(rdt,.5));",
    "let lastDraw=0,cleanT=0;\n"
    "function cleanup(){let n=0;for(let i=OBS.length-1;i>=0;i--){const o=OBS[i];if(o.dead&&o.gone&&!o.keep){OBS.splice(i,1);n++}}for(let i=PICK.length-1;i>=0;i--){const q=PICK[i];if(q.got&&!q.carried){PICK.splice(i,1);n++}}return n}\n"
    "function perfShow(rdt,updMs){PERF.fr++;PERF.acc+=rdt;PERF.upd+=updMs;PERF.updN++;const ms=rdt*1000;if(ms>PERF.worst)PERF.worst=ms;if(!paused&&ms>250){PERF.hitch++;PERF.hitchMax=Math.max(PERF.hitchMax,ms)}\n"
    "  PERF.t+=rdt;if(PERF.t<1)return;const el=$('#perf');el.hidden=!PERF.on;if(PERF.on){const mi=renderer.info.memory,hm=performance.memory?(performance.memory.usedJSHeapSize/1048576).toFixed(0)+' MB':'—';\n"
    "    el.textContent=Math.round(PERF.fr/PERF.acc)+' FPS · pior '+Math.round(PERF.worst)+' ms · lógica '+(PERF.upd/PERF.updN).toFixed(1)+' ms\\nqualidade '+['leve','média','alta'][QUAL]+(cap30?' · 30 fps':'')+' · memória '+hm+' · geom '+mi.geometries+' · tex '+mi.textures+' · shaders '+renderer.info.programs.length+'\\ntravadas '+PERF.hitch+(PERF.hitch?' (maior '+Math.round(PERF.hitchMax)+' ms)':'')+' · tempo '+Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0')+' · objetos '+OBS.length}\n"
    "  PERF.fr=PERF.acc=PERF.worst=PERF.upd=PERF.updN=PERF.t=0}\n"
    "function frame(now){if(cap30&&now-lastDraw<30){requestAnimationFrame(frame);return}lastDraw=now;const rdt=(now-last)/1000,dt=Math.min(.05,rdt);last=now;perfTick(Math.min(rdt,.5));const u0=performance.now();cleanT-=dt;if(cleanT<=0){cleanT=3;cleanup()}")
rep("  if(blurOn){renderer.setRenderTarget(rt);renderer.render(scene,camera);renderer.setRenderTarget(null);renderer.render(pscene,pcam)}else renderer.render(scene,camera);\n  requestAnimationFrame(frame)}",
    "  const updMs=performance.now()-u0;\n  if(blurOn){renderer.setRenderTarget(rt);renderer.render(scene,camera);renderer.setRenderTarget(null);renderer.render(pscene,pcam)}else renderer.render(scene,camera);\n  perfShow(rdt,updMs);requestAnimationFrame(frame)}")

# --- ligar as opções
rep("$('#shadC').addEventListener('change',",
    "$('#capC').checked=cap30;$('#capC').addEventListener('change',e=>{cap30=e.target.checked;qualHold=4;try{localStorage.setItem('tq_cap',cap30?'1':'0')}catch(_){}});\n"
    "$('#perfC').checked=PERF.on;$('#perfC').addEventListener('change',e=>{PERF.on=e.target.checked;$('#perf').hidden=!PERF.on;try{localStorage.setItem('tq_perf',PERF.on?'1':'0')}catch(_){}});\n"
    "$('#shadC').addEventListener('change',")
open(p,'w').write(s); print('ok')
