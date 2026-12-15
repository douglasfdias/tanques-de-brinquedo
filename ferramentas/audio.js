/* ================= SOM =================
   Efeitos: ZzFX v1.4.0 (licença MIT, Frank Force, github.com/KilledByAPixel/ZzFX), um sintetizador de 1 KB.
   Aqui o gerador devolve as amostras; nós tocamos pelo nosso mixer (efeitos e música com volumes separados). */
ZZFXG_HERE
let AC=null,MASTER=null,SFXG=null,MUSG=null;
const SND={sfx:true,mus:true};try{SND.sfx=localStorage.getItem('tq_sfx')!=='0';SND.mus=localStorage.getItem('tq_mus')!=='0'}catch(e){}
function initAudio(){if(AC){if(AC.state==='suspended')AC.resume();return}try{AC=new(window.AudioContext||window.webkitAudioContext)();MASTER=AC.createGain();MASTER.gain.value=.9;
  const comp=AC.createDynamicsCompressor();comp.threshold.value=-14;comp.ratio.value=4;MASTER.connect(comp);comp.connect(AC.destination);
  SFXG=AC.createGain();SFXG.gain.value=SND.sfx?.55:0;SFXG.connect(MASTER);MUSG=AC.createGain();MUSG.gain.value=SND.mus?.3:0;MUSG.connect(MASTER);MUS.t=AC.currentTime+.15}catch(e){AC=null}}
document.addEventListener('visibilitychange',()=>{if(!AC)return;if(document.hidden)AC.suspend();else AC.resume()});
const bufOf=s=>{const b=AC.createBuffer(1,s.length,44100);b.getChannelData(0).set(s);return b};
// parâmetros ZzFX: volume, aleatório, frequência, ataque, sustentação, saída, forma, curva, deslize, ..., salto, tempo do salto, repetição, ruído, modulação, bitcrush, eco, volume sust., decaimento, tremolo
const SFXD={
  shoot:[.7,.05,240,.005,.02,.09,3,1.4,-12,,,,,.4,,,,.7,.03],
  boom:[1.3,.1,70,.01,.12,.55,4,1.6,,,,,,1.5,,.4,.15,.5,.25],
  hit:[.7,.1,260,,.02,.12,4,1.2,-4,,,,,.8,,.2,,.6,.04],
  thud:[.6,.1,110,,.02,.14,4,1.4,-3,,,,,.6,,.2,,.6,.05],
  piece:[.45,0,900,,.03,.1,1,1.6,,,350,.04,,,,,,.8],
  marble:[.55,0,1400,,.05,.3,0,1.3,,,500,.06,,,,,.06,.8],
  build:[.8,.05,180,.01,.05,.18,1,1.4,,,,,,.4,,,.04,.7,.05],
  pling:[.5,0,1046,,.04,.25,0,1,,,523,.05,,,,,.05,.6],
  level:[.8,0,392,.02,.18,.4,1,1.2,,,196,.09,.09,,,,.06,.8],
  splash:[.6,.4,800,.01,.04,.25,4,.6,,,,,,,,,.05,.5,.06],
  sink:[.7,0,300,.02,.2,.55,0,1,-6,,,,.08,,,,,.8],
  horn:[.9,0,165,.05,.45,.25,2,1.2,,,,,,,,,.1,.8,,.3],
  hurt:[.9,.1,150,,.06,.25,3,2.4,-3,,,,,1,,.3,,.5,.05],
  spray:[.5,.5,1000,.02,.3,.3,4,0,,,,,,,,,,.6],
  robot:[.5,0,600,.02,.1,.2,2,1,,,200,.05,.06],
  cat:[.6,.05,700,.05,.15,.25,0,1,8,-1],
  ants:[.4,.5,2000,,.05,.05,4,.5,,,,,.02],
  steal:[.5,0,500,,.02,.08,1,1,-20],
  click:[.35,0,1100,,.005,.03,1,1.5],
  err:[.5,0,180,,.05,.1,2,1.5],
  dig:[.8,.2,90,.01,.1,.2,4,.8,-2,,,,,1.2,,.3,,.6,.05],
  dump:[.8,.2,140,.02,.2,.3,4,.5,,,,,,2,,.5,.06,.6,.1],
  clank:[.6,.05,500,,.01,.1,2,1,,,,,,.6,,.3,,.5,.02],
  engine:[.35,0,60,.05,.3,.2,2,1,,,,,,,8,,,1]};
const SFXB={},SFXL={};
function sfx(n,x,z,v){if(!AC||!SND.sfx||!SFXD[n])return;let vol=v==null?1:v;if(x!=null){const d=Math.hypot(x-camT.x,z-camT.z);vol*=clamp(1-(d-18)/45,0,1);if(vol<.06)return}
  const now=AC.currentTime;if(SFXL[n]&&now-SFXL[n]<.06)return;SFXL[n]=now;
  if(!SFXB[n]){SFXB[n]=[];for(let i=0;i<3;i++)SFXB[n].push(bufOf(zzfxG(...SFXD[n])))}
  try{const s=AC.createBufferSource(),g=AC.createGain();s.buffer=SFXB[n][(Math.random()*3)|0];s.playbackRate.value=.95+Math.random()*.1;g.gain.value=vol;s.connect(g);g.connect(SFXG);s.start()}catch(e){}}
// compatibilidade: bipes antigos passam a sair pelo mesmo mixer
function snd(f1,f2,d,type,vol){if(!AC||!SND.sfx)return;try{const o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime;o.type=type||'square';o.frequency.setValueAtTime(f1,t);o.frequency.exponentialRampToValueAtTime(Math.max(20,f2),t+d);g.gain.setValueAtTime((vol||.04)*4,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(SFXG);o.start(t);o.stop(t+d)}catch(e){}}
/* ---- trilha sonora: marchinha de brinquedo em Dó maior, 16 compassos, tocada por um sequenciador próprio com instrumentos ZzFX ---- */
const MUS={t:0,step:0,bpm:104,mode:0,on:true};
const INST={lead:n=>zzfxG(.5,0,mf(n),.004,.03,.32,0,1,0,0,0,0,0,0,0,0,.04,.55,.08),
  bell:n=>zzfxG(.28,0,mf(n),.002,.02,.5,0,1,0,0,0,0,0,0,0,0,.08,.4,.1),
  bass:n=>zzfxG(.7,0,mf(n),.005,.06,.16,1,1.6,0,0,0,0,0,0,0,0,0,.7,.05),
  kick:()=>zzfxG(.9,0,110,0,.03,.12,0,1.2,-9),snare:()=>zzfxG(.45,0,180,0,.01,.1,4,1,0,0,0,0,0,.4),hat:()=>zzfxG(.16,0,6000,0,0,.035,4,1)};
const mf=n=>440*Math.pow(2,(n-69)/12),IB={};
function ibuf(k,n){const key=k+(n||'');return IB[key]||(IB[key]=bufOf(INST[k](n)))}
const MEL=[[76,0,79,0,76,0,72,0],[74,76,74,72,67,0,0,0],[72,0,76,0,72,0,69,0],[71,72,71,69,64,0,0,0],[69,0,72,0,77,0,72,0],[69,72,77,76,74,72,69,0],[67,0,71,0,74,0,79,0],[77,76,74,72,71,0,74,0],
  [72,76,79,76,72,76,79,0],[77,76,74,76,72,0,0,0],[69,72,76,72,69,72,76,0],[74,72,71,72,69,0,0,0],[65,69,72,77,76,74,72,69],[67,71,74,79,77,74,71,67],[72,0,76,0,79,0,84,0],[79,0,0,0,72,0,0,0]];
const ROOT=[48,48,45,45,41,41,43,43,48,48,45,45,41,43,48,43];
function play(k,n,t,v){const s=AC.createBufferSource(),g=AC.createGain();s.buffer=ibuf(k,n);g.gain.value=v;s.connect(g);g.connect(MUSG);s.start(t)}
function musTick(){if(!AC||!SND.mus||AC.state!=='running')return;const sp=60/MUS.bpm/2;if(MUS.t<AC.currentTime-.5)MUS.t=AC.currentTime+.05;
  // modo: 0 calmo (explorar, entre ondas), 1 ação (inimigos atacando), 2 noite (mais suave)
  const act=MODE==='battle'&&AI.list.some(o=>!o.dead&&o.role==='attack');MUS.mode=act?1:TOD==='night'?2:0;
  while(MUS.t<AC.currentTime+.3){const bar=(MUS.step>>3)%16,i=MUS.step&7,t=MUS.t,m=MUS.mode;
    const n=MEL[bar][i];if(n)play(m===2?'bell':'lead',m===2?n:n,t,m===1?.9:.75);
    const r=ROOT[bar],bp=[r,0,r+7,0,r+12,0,r+7,0][i];if(bp&&(m!==2||i%4===0))play('bass',bp,t,m===1?1:.8);
    if(m===1){if(i%4===0)play('kick',0,t,1);if(i%4===2)play('snare',0,t,.9);play('hat',0,t,i%2?.5:.8);if(i%2&&bar%2)play('bell',n?n+12:r+24,t,.35)}
    else if(m===0){if(i===0)play('kick',0,t,.55);if(i%2)play('hat',0,t,.45)}
    MUS.step++;MUS.t+=sp}}
function setSnd(k,on){SND[k]=on;try{localStorage.setItem('tq_'+k,on?'1':'0')}catch(e){}if(!AC)return;if(k==='sfx')SFXG.gain.value=on?.55:0;else{MUSG.gain.value=on?.3:0;MUS.t=AC.currentTime+.1}}
