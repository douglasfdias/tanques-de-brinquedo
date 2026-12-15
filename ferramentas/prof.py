# perfil de CPU dos primeiros N minutos de jogo (batalha), top funções por tempo próprio
import sys, json, time
sys.argv=[sys.argv[0], sys.argv[1], sys.argv[2], sys.argv[3], '1']
exec(open('/home/claude/tools/soak.py').read().split("    print('erros iniciais'")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif True:"))
cdp = pg.context.new_cdp_session(pg)
cdp.send('Profiler.enable'); cdp.send('Profiler.setSamplingInterval', {'interval': 1000}); cdp.send('Profiler.start')
k=0
while pg.evaluate("performance.now()")/60000 < float(sys.argv[2]):
    pg.evaluate("k=>{const K=__dbg.keys;['w','a','s','d',' '].forEach(x=>K[x]=false);K[['w','a','s','d'][k%4]]=true;K[' ']=true}", k); k+=1; time.sleep(1.5)
prof = cdp.send('Profiler.stop')['profile']
nodes={n['id']:n for n in prof['nodes']}
self_t={}
dts=prof['timeDeltas']; samples=prof['samples']
for sid,dt in zip(samples,dts):
    n=nodes[sid]; cf=n['callFrame']; key=f"{cf['functionName'] or '(anon)'}:{cf['lineNumber']+1}:{cf['url'].split('/')[-1][:20]}"
    self_t[key]=self_t.get(key,0)+dt
tot=sum(self_t.values())
for k_,v in sorted(self_t.items(), key=lambda x:-x[1])[:30]: print(f"{v/1000:9.0f} ms {100*v/tot:5.1f}%  {k_}")
