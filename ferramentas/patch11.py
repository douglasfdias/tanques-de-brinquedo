p='/home/claude/game/index.html'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a); assert n==cnt,(n,a[:110]); s=s.replace(a,b)
# ---------- gaveta de construção: cartas grandes numa fileira que rola ----------
rep(".pal{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}\n@media (min-aspect-ratio:3/2) and (min-width:780px){.pal{grid-template-columns:repeat(11,minmax(0,1fr))}}",
""".pal{position:relative;display:flex;gap:8px;overflow-x:auto;overscroll-behavior:contain;scroll-snap-type:x proximity;padding:16px 10px 9px;background:linear-gradient(#E3A764,#C47F3E);border:3px solid var(--ink);border-radius:14px;box-shadow:0 4px 0 var(--ink),inset 0 2px 0 rgba(255,255,255,.35);scrollbar-width:none}
.pal::-webkit-scrollbar{display:none}
.pal:before{content:"CONSTRUIR";position:sticky;left:0;flex:none;align-self:flex-start;margin:-26px -60px 0 -4px;width:56px;font:400 13px/1 var(--toy);color:var(--sun);-webkit-text-stroke:1px var(--ink);paint-order:stroke fill;text-shadow:0 2px 0 var(--ink);z-index:2}""")
rep(".opt{background:var(--cream);color:var(--ink);border:3px solid var(--ink);border-radius:11px;padding:2px 2px 3px;box-shadow:0 3px 0 var(--ink);font:700 10.5px/1.1 var(--body);text-align:center;min-width:0}",
    ".opt{position:relative;flex:none;width:72px;scroll-snap-align:start;background:linear-gradient(#FFB45A,#F08A1E);color:var(--ink);border:3px solid var(--ink);border-radius:12px;padding:3px 3px 0;box-shadow:0 4px 0 var(--ink);font:700 10.5px/1.1 var(--body);text-align:center;transition:transform .12s}")
rep(".opt i{display:flex;justify-content:center;font-style:normal;font-size:16px;line-height:1.15;height:22px;align-items:center}.opt b{display:block;font:800 11.5px/1.1 var(--body);color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.opt small{display:block;font:700 10px/1.15 var(--body);color:#5a3a1a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}",
    ".opt i{display:flex;justify-content:center;align-items:center;height:44px;border-radius:8px;background:radial-gradient(circle at 50% 40%,#fff,#F3E7D2);border:2px solid rgba(43,26,14,.5);font-style:normal}.opt i svg{width:34px;height:34px;filter:drop-shadow(0 2px 0 rgba(43,26,14,.3))}\n.opt b{display:block;margin:3px 0 1px;font:400 11px/1.1 var(--toy);letter-spacing:.3px;color:#fff;-webkit-text-stroke:.8px var(--ink);paint-order:stroke fill;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.opt small{position:relative;display:inline-flex;align-items:center;gap:2px;margin:0 0 -11px;padding:0 6px;background:var(--sun);border:2px solid var(--ink);border-radius:9px;font:800 11px/1.35 var(--body);color:var(--ink);white-space:nowrap}\n.opt{margin-bottom:9px}.opt.on{transform:translateY(-6px);background:linear-gradient(#FFF07A,#FFC72C)}.opt.on i{box-shadow:0 0 0 3px #fff}\n.opt.lock{filter:grayscale(.85) brightness(.9)}.opt.lock small{background:#ddd}")
rep(".opt.on{background:var(--sun)}.opt.lock{opacity:.5}.opt:active{transform:translateY(2px);box-shadow:0 1px 0 var(--ink)}",".opt:active{transform:translateY(2px);box-shadow:0 1px 0 var(--ink)}")
rep(".bcx{position:absolute;left:max(10px,env(safe-area-inset-left,0px));right:220px;",".bcx{position:absolute;left:max(10px,env(safe-area-inset-left,0px));right:200px;")
# ---------- oficina do tanque ----------
i=s.index('<div class="modal" id="upM" hidden>');j=s.index('</div>\n</div>',i)+len('</div>\n</div>')
s=s[:i]+'''<div class="modal shop" id="upM" hidden>
  <div class="ws">
    <div class="wsh"><span class="toy wst">OFICINA</span><div class="avs" id="upTabs"></div><span class="mbc" title="Bolinhas de gude"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="9.5" fill="#5AD1FF" stroke="#2B1A0E" stroke-width="2"/><path d="M4 12c3-4 6 3 9-1s4-3 5-1" stroke="#1E6FD9" stroke-width="2.5" fill="none"/><circle cx="8" cy="7" r="2.2" fill="#fff"/></svg><b id="upMb">0</b></span><button class="xb" id="upX" aria-label="Fechar">✕</button></div>
    <div class="wsb"><div class="wsl"><div class="pt"><img id="upImg" alt="Seu tanque"></div><div class="stats" id="upStats"></div></div><div class="cards" id="upL"></div></div>
    <p class="wsn">Sem limite de nível: cada nível custa um pouco mais. Bolinhas reaparecem pelo quintal; a Máquina troca pecinhas por bolinhas.</p>
  </div>
</div>'''+s[j:]
rep("#hurt{position:fixed;",""".shop{padding:0;background:rgba(43,26,14,.55)}
.ws{position:relative;margin:auto;width:min(860px,100%);min-height:min(100%,420px);box-sizing:border-box;padding:calc(env(safe-area-inset-top,0px) + 8px) max(12px,env(safe-area-inset-right,0px)) 10px max(12px,env(safe-area-inset-left,0px));background:radial-gradient(circle at 30% 40%,#3d8fd6,#1e5ea8 70%);border:4px solid var(--ink);border-radius:16px;box-shadow:0 7px 0 var(--ink);
  background-image:radial-gradient(circle at 30% 40%,rgba(255,255,255,.18),transparent 55%),repeating-linear-gradient(45deg,rgba(255,255,255,.04) 0 14px,transparent 14px 28px),linear-gradient(#3d8fd6,#1e5ea8)}
.wsh{display:flex;align-items:center;gap:10px;margin-bottom:8px}.wst{font-size:28px;color:var(--sun)}
.avs{display:flex;gap:6px;flex:1}.av{display:flex;align-items:center;gap:4px;height:38px;padding:0 10px 0 4px;border-radius:19px;background:#173f73;border:3px solid var(--ink);box-shadow:0 3px 0 var(--ink);color:#fff;font:800 13px var(--body)}
.av i{width:24px;height:24px;border-radius:50%;border:2px solid var(--ink)}.av.on{background:var(--sun);color:var(--ink)}
.mbc{display:flex;align-items:center;gap:5px;height:36px;padding:0 12px 0 6px;border-radius:18px;background:#173f73;border:3px solid var(--ink);box-shadow:0 3px 0 var(--ink)}.mbc b{font:400 20px var(--toy);color:var(--sun);-webkit-text-stroke:1.2px var(--ink);paint-order:stroke fill}
.xb{width:40px;height:40px;border-radius:50%;background:linear-gradient(#FF7A6E,#E63B2E);border:3px solid var(--ink);box-shadow:0 3px 0 var(--ink);color:#fff;font:800 18px var(--body);padding:0}
.wsb{display:flex;gap:12px;flex-wrap:wrap}.wsl{display:flex;gap:10px;align-items:stretch;flex:1 1 300px}
.pt{flex:1;min-width:140px;display:flex;align-items:center;justify-content:center;border-radius:14px;background:radial-gradient(ellipse at 50% 70%,rgba(255,255,255,.35),rgba(255,255,255,0) 65%)}.pt img{width:min(210px,100%);aspect-ratio:1;object-fit:contain}
.stats{display:flex;flex-direction:column;gap:4px;justify-content:center;padding:8px 10px;border-radius:12px;background:#173f73;border:3px solid var(--ink);min-width:118px}
.stats div{display:flex;align-items:center;gap:7px;font:400 17px var(--toy);color:#fff;-webkit-text-stroke:1px var(--ink);paint-order:stroke fill}.stats svg{width:22px;height:22px;flex:none}.stats small{font:800 10px var(--body);color:#bfe0ff;-webkit-text-stroke:0}
.cards{flex:1 1 330px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
.card{position:relative;display:flex;flex-direction:column;align-items:center;padding:6px 6px 7px;border-radius:14px;border:3px solid var(--ink);box-shadow:0 4px 0 var(--ink)}
.card.cannon{background:linear-gradient(#FF9A8C,#E63B2E)}.card.speed{background:linear-gradient(#B8F08F,#4DB52E)}.card.armor{background:linear-gradient(#8FC2FF,#1E6FD9)}.card.magnet{background:linear-gradient(#D9B8FF,#8a4fd0)}
.card .cin{width:100%;display:flex;align-items:center;gap:8px;padding:4px 8px;box-sizing:border-box;border-radius:9px;background:radial-gradient(circle at 30% 40%,#fff,#F3E7D2);border:2px solid rgba(43,26,14,.45)}
.card .cin svg{width:44px;height:44px;flex:none;filter:drop-shadow(0 2px 0 rgba(43,26,14,.3))}.card .cin b{display:block;font:400 17px/1 var(--toy);color:var(--ink)}.card .cin p{margin:2px 0 0;font:700 11px/1.2 var(--body);color:#5a3a1a}
.lvb{position:absolute;left:-8px;top:-8px;min-width:24px;height:24px;padding:0 4px;box-sizing:border-box;border-radius:12px;background:var(--sun);border:2.5px solid var(--ink);font:400 14px/19px var(--toy);text-align:center;color:var(--ink)}
.pips{display:flex;gap:3px;margin:5px 0 4px}.pips i{width:11px;height:11px;border-radius:50%;background:rgba(43,26,14,.35);border:2px solid var(--ink)}.pips i.on{background:var(--sun)}
.gbtn{width:100%;display:flex;align-items:center;justify-content:center;gap:5px;height:34px;border-radius:10px;background:linear-gradient(#7BE36A,#2FA52A);border:3px solid var(--ink);box-shadow:0 3px 0 var(--ink);font:400 17px var(--toy);color:#fff;-webkit-text-stroke:1px var(--ink);paint-order:stroke fill;padding:0}
.gbtn.no{background:linear-gradient(#bbb,#888)}.gbtn:active{transform:translateY(2px);box-shadow:0 1px 0 var(--ink)}
.wsn{margin:8px 0 0;font:700 12px var(--body);color:#dbeeff}
@media (max-height:420px){.pt img{width:150px}.card .cin svg{width:36px;height:36px}.wst{font-size:22px}}
#hurt{position:fixed;""")
rep("function renderUp(){const TT=upTargets();if(upSel>=TT.length)upSel=0;const cur=TT[upSel];$('#upMb').textContent=mbs;",
r"""const PR={rt:null,sc:new THREE.Scene(),cam:new THREE.PerspectiveCamera(28,1,.1,60),cache:{}};{PR.sc.add(new THREE.HemisphereLight('#ffffff','#8a7a66',.95));const dl=new THREE.DirectionalLight('#fff4e0',.9);dl.position.set(4,7,5);PR.sc.add(dl);const rl=new THREE.DirectionalLight('#9fd0ff',.35);rl.position.set(-5,3,-4);PR.sc.add(rl)}
// foto do tanque de verdade (o modelo 3D com as cores e melhorias de agora) para a oficina
function portrait(g){if(!PR.rt)PR.rt=new THREE.WebGLRenderTarget(256,256);const c=g.clone(true);c.position.set(0,0,0);c.rotation.set(0,-.75,0);c.visible=true;c.traverse(o=>{if(o.isMesh){o.castShadow=false}});PR.sc.add(c);
  PR.cam.position.set(4.6,3.4,4.6);PR.cam.lookAt(0,.7,0);const oc=renderer.getClearColor(new THREE.Color()),oa=renderer.getClearAlpha();renderer.setRenderTarget(PR.rt);renderer.setClearColor(0x000000,0);renderer.clear();renderer.render(PR.sc,PR.cam);
  const px=new Uint8Array(256*256*4);renderer.readRenderTargetPixels(PR.rt,0,0,256,256,px);renderer.setRenderTarget(null);renderer.setClearColor(oc,oa);PR.sc.remove(c);
  const cv=document.createElement('canvas');cv.width=cv.height=256;const cx=cv.getContext('2d'),id=cx.createImageData(256,256);for(let y=0;y<256;y++)id.data.set(px.subarray((255-y)*1024,(256-y)*1024),y*1024);cx.putImageData(id,0,0);return cv.toDataURL()}
const STI={dmg:ICO.cannon,cd:'<svg viewBox="0 0 24 24" stroke="#2B1A0E" stroke-width="1.8"><circle cx="12" cy="13" r="8" fill="#FFD23F"/><path d="M12 13V8M12 13l3 2" fill="none" stroke-linecap="round"/><rect x="10" y="2" width="4" height="3" fill="#FFD23F"/></svg>',
  sp:ICO.speed,hp:'<svg viewBox="0 0 20 18"><path d="M10 17 2 9a4.5 4.5 0 0 1 8-5 4.5 4.5 0 0 1 8 5z" fill="#E63B2E" stroke="#2B1A0E" stroke-width="2"/></svg>',mg:ICO.magnet};
function renderUp(){const TT=upTargets();if(upSel>=TT.length)upSel=0;const cur=TT[upSel];$('#upMb').textContent=mbs;
  $('#upTabs').innerHTML=TT.length>1?TT.map((q,i)=>'<button class="av'+(i===upSel?' on':'')+'" data-t="'+i+'"><i style="background:'+(q.a?(q.a.idx?'#b48bff':'#3fe0b0'):'#1E6FD9')+'"></i>'+q.n.replace(/^\S+\s/,'')+'</button>').join(''):'';
  const g=cur.a?cur.a.g:VEH.tank.mdl.g;try{$('#upImg').src=portrait(g)}catch(e){}
  const u=cur.u,hp=cur.a?cur.a.max:(PL.veh==='tank'?PL.max:(VEH.tank.max||PL.max));
  $('#upStats').innerHTML=[['dmg',dmU(u).toFixed(2),'dano'],['cd',(1/cdU(u)).toFixed(1),'tiros/s'],['sp',spU(u).toFixed(1),'velocidade'],['hp',hp,'vida']].concat(cur.a?[]:[['mg',mgU(u).toFixed(1),'ímã']]).map(([k,v,l])=>'<div>'+STI[k]+v+' <small>'+l+'</small></div>').join('');
  $('#upL').innerHTML=UPDEF.filter(d=>!cur.a||d[0]!=='magnet').map(([k,n,d])=>{const lv=u[k],c=upCost(lv),pips=Array.from({length:5},(_,i)=>'<i class="'+(i<lv%5||(lv>0&&lv%5===0)?'on':'')+'"></i>').join('');
    return'<div class="card '+k+'"><span class="lvb">'+lv+'</span><div class="cin">'+ICO[k]+'<div><b>'+n.replace(/^\S+\s/,'')+'</b><p>'+d+'</p></div></div><div class="pips">'+pips+'</div><button class="gbtn'+(mbs<c?' no':'')+'" data-u="'+k+'">⬆ '+c+' <svg width="16" height="16" viewBox="0 0 22 22"><circle cx="11" cy="11" r="9" fill="#5AD1FF" stroke="#2B1A0E" stroke-width="2.5"/></svg></button></div>'}).join('')}
function renderUpOld(){const TT=upTargets();if(upSel>=TT.length)upSel=0;const cur=TT[upSel];""")
rep("$('#upL').addEventListener('click',e=>{const tb=e.target.closest('[data-t]');","$('#upM').addEventListener('click',e=>{const tb=e.target.closest('[data-t]');")
# paleta: novo formato de carta
rep("'\" data-p=\"lvl\" title=\"Libera: '+L.un+'\"><i>'+ICO.lvl+'</i><b>Base nv.'+(base.lvl+1)+'</b><small>'+L.c+' '+PCI+' + '+L.m+' 🔮</small></button>'",
    "'\" data-p=\"lvl\" title=\"Libera: '+L.un+'\"><i>'+ICO.lvl+'</i><b>Base Nv'+(base.lvl+1)+'</b><small>'+L.c+PCI+'+'+L.m+'🔮</small></button>'")
rep("<small>'+(lock?'🔒 base nv.'+p.lv:(p.m?p.d:p.c+' '+PCI))+'</small></button>'","<small>'+(lock?'🔒 Nv'+p.lv:(p.m?p.d:p.c+' '+PCI))+'</small></button>'")
open(p,'w').write(s);print('ok')
