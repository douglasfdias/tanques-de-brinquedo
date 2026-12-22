# Monta a versão de TESTE em teste/ sem mexer no jogo principal. Uso: python3 build_teste.py /caminho/do/index.html
# Mundos salvos e ajustes do teste ficam separados (chaves tqt_ em vez de tq_).
import sys,os,subprocess
r=os.path.dirname(os.path.abspath(__file__));t=os.path.join(r,'teste');os.makedirs(t,exist_ok=True)
subprocess.check_call([sys.executable,os.path.join(r,'build.py'),os.path.abspath(sys.argv[1])],cwd=t)
f=os.path.join(t,'index.html');s=open(f).read()
def rep(a,b):
    global s
    assert a in s,a;s=s.replace(a,b)
rep("'tq_","'tqt_")
rep('<link rel="manifest" href="manifest.webmanifest">\n','')
rep(" if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});\n",'')
for a in ('href="apple-touch-icon.png"','href="icon-192.png"','href="splash.jpg"'):rep(a,a.replace('="','="../'))
rep('url(splash.jpg)','url(../splash.jpg)');rep('<em>o quintal</em></div>','<em>versão de teste</em></div>')
open(f,'w').write(s)
