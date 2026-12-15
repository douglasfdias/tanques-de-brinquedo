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
assert '</head>' in src and '</body>' in src
out=src.replace('</head>',head+'</head>',1)
i=out.rindex('</body>');out=out[:i]+tail+out[i:]
open('index.html','w').write(out);json.dump({'v':v},open('version.json','w'))
print('versão',v)
