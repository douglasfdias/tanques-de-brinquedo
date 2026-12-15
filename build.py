# Monta o site do GitHub a partir do jogo (o mesmo arquivo do artefato), acrescentando o que faz virar app instalável.
# Uso: python3 build.py /caminho/do/jogo/index.html
import sys, time, json, re
src=open(sys.argv[1]).read()
v=time.strftime('%Y%m%d-%H%M%S')
head='''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#3d8fd6">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Tanques">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" href="icon-192.png">
<style>html,body{background:#7fbfe8}</style>
<link rel="preload" as="image" href="splash.jpg">
<script>try{if(matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches||navigator.standalone)document.documentElement.classList.add('app')}catch(e){}</script>
<style>html.app #fsB{display:none!important}</style>
<style>
#splash{position:fixed;inset:0;z-index:100;background:#7fbfe8 url(splash.jpg) center/cover no-repeat;display:flex;flex-direction:column;align-items:center;justify-content:space-between;transition:opacity .5s ease}
#splash.out{opacity:0;pointer-events:none}
#splash .sT{margin-top:max(10px,env(safe-area-inset-top,0px));transform:rotate(-3deg);padding:8px 26px 10px;background:linear-gradient(#E8C792,#C99A5B);border:4px solid #2B1A0E;border-radius:10px;box-shadow:0 7px 0 #2B1A0E;text-align:center;position:relative;overflow:hidden}
#splash .sT:before{content:"";position:absolute;left:calc(50% - 22px);top:0;bottom:0;width:44px;background:#D9382B;opacity:.9}
#splash .sT span{position:relative;display:block;font-family:"Luckiest Guy","Arial Black",system-ui,sans-serif;-webkit-text-stroke:2px #2B1A0E;text-shadow:0 3px 0 #2B1A0E,0 5px 0 #2B1A0E}
#splash .sT .a{font-size:min(13vh,54px);line-height:.95;color:#FFC93C}
#splash .sT .b{font-size:min(8.5vh,36px);line-height:1.05;color:#fff}
#splash .sT em{position:relative;display:inline-block;margin-top:5px;padding:0 12px;background:#3d8fd6;color:#fff;border:2px solid #2B1A0E;border-radius:6px;font:800 15px/1.5 'Baloo 2',system-ui,sans-serif;font-style:normal}
#splash .sL{margin-bottom:max(12px,env(safe-area-inset-bottom,0px));padding:6px 18px 8px;background:rgba(43,26,14,.82);border:3px solid #2B1A0E;border-radius:14px;color:#fff;font:800 15px 'Baloo 2',system-ui,sans-serif;text-align:center}
#splash .sL i{display:block;width:150px;height:9px;margin:4px auto 0;background:#5a3a1f;border-radius:6px;overflow:hidden}
#splash .sL i:after{content:"";display:block;width:45%;height:100%;background:#4DB52E;border-radius:6px;animation:sload 1.1s ease-in-out infinite}
@keyframes sload{0%{transform:translateX(-100%)}100%{transform:translateX(230%)}}
</style>
'''
tail='''<div id="upd" hidden style="position:fixed;left:50%;bottom:12px;transform:translateX(-50%);z-index:99;background:#4DB52E;color:#fff;border:3px solid #2B1A0E;border-radius:16px;box-shadow:0 4px 0 #2B1A0E;padding:8px 16px;font:800 15px 'Baloo 2',system-ui,sans-serif;cursor:pointer">Versão nova do jogo! Toque para atualizar</div>
<script>
(()=>{const BUILD='__V__';
 if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
 const b=document.getElementById('upd');b.onclick=()=>location.reload();
 async function check(){try{const r=await fetch('version.json?'+Date.now(),{cache:'no-store'});const j=await r.json();if(j.v&&j.v!==BUILD)b.hidden=false}catch(e){}}
 setInterval(check,60000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)check()});setTimeout(check,5000);
})();
</script>
'''.replace('__V__',v)
splash='''<div id="splash"><div class="sT"><span class="a">TANQUES</span><span class="b">DE BRINQUEDO</span><em>o quintal</em></div><div class="sL">Carregando o quintal…<i></i></div></div>
<script>
(()=>{const s=document.getElementById('splash');if(!s)return;let t0=0,loaded=false,armed=false,done=false;
 function hide(){if(done)return;
   if(typeof THREE==='undefined'){const l=s.querySelector('.sL');if(l)l.innerHTML='Não consegui carregar o jogo.<br>Confira a internet.<br><button onclick="location.reload()" style="margin-top:6px;font:800 15px Baloo 2,system-ui,sans-serif;padding:4px 16px;border:3px solid #2B1A0E;border-radius:12px;background:#4DB52E;color:#fff">Tentar de novo</button>';return}
   done=true;s.classList.add('out');setTimeout(()=>s.remove(),600)}
 // a abertura fica pelo menos 3 s na tela, contados a partir do momento em que ela foi mesmo desenhada
 function check(){if(armed||!t0||!loaded)return;armed=true;setTimeout(hide,Math.max(0,3000-(performance.now()-t0)))}
 requestAnimationFrame(()=>requestAnimationFrame(()=>{t0=performance.now();check()}));
 if(document.readyState==='complete'){loaded=true;check()}else addEventListener('load',()=>{loaded=true;check()});
 setTimeout(()=>{if(!done)hide()},15000);
})();
</script>
'''
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Luckiest+Guy&family=Baloo+2:wght@600;700;800&display=swap">'
if FONT in src:
    src=src.replace(FONT,FONT.replace('rel="stylesheet"','rel="stylesheet" media="print" onload="this.media=\'all\'"')+'<noscript>'+FONT+'</noscript>',1)
assert '</head>' in src and '</body>' in src
out=src.replace('</head>',head+'</head>',1)
m=re.search(r'<body[^>]*>',out);out=out[:m.end()]+'\n'+splash+out[m.end():]
i=out.rindex('</body>');out=out[:i]+tail+out[i:]
open('index.html','w').write(out);json.dump({'v':v},open('version.json','w'))
print('versão',v)
