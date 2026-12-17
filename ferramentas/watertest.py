import sys, time, json
sys.argv=[sys.argv[0], '/home/claude/game/index.html', '1', 'battle', '0']
exec(open('/home/claude/tools/soak.py').read().split("    print('erros iniciais'")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif True:"))
time.sleep(2); print('erros', errs)
r=pg.evaluate("""()=>{const d=__dbg,out={};
 out.openStart=Object.keys(d.CROSS).map(k=>k+':'+d.crossOpen(k)).join(' ');
 // poça isolada num gramado plano
 const px=24,pz=200;const hs=[];for(let n=0;n<6;n++){d.crater(px,pz,1.8,.24);hs.push(+d.terrH(px,pz).toFixed(2)+'/'+['G','T','P','S','M','raso','FUNDO'][d.TYG[(pz|0)*d.W+(px|0)]])}out.poca=hs.join(' → ');
 // cortar o vau de pedras com tiros em linha (z=155, x de 81 a 91)
 const cut=[];let shots=0;for(const x of [86,84,88,82,90,85,87,83,89,81,91]){if(!d.crossOpen('B'))break;d.crater(x,155,1.8,.24);shots++;cut.push(x)}
 out.tirosParaCortarVau=shots+' ('+cut.join(',')+') aberta='+d.crossOpen('B');
 return out}""")
print(json.dumps(r,ensure_ascii=False,indent=1))
# afundar: tanque em cima de um ponto que vira fundo
r=pg.evaluate("""()=>{const d=__dbg;d.tank.x=20;d.tank.z=167.5;d.tank.y=d.ground(20,167.5).y;window.__simOn=true;return d.isDeep(20,167.5)}""")
pg.evaluate("()=>{const d=__dbg;for(const z of[165.5,167,168.5,169.5])d.crater(20,z,1.8,.24)}")
time.sleep(1.5)
print('afundando/morto:', pg.evaluate("()=>[__dbg.PLs.sink,__dbg.PLs.dead,__dbg.isDeep(20,167.5),__dbg.crossOpen('N')]"))
# destruir a régua → nenhuma travessia aberta → construtor faz ponte
pg.evaluate("()=>{const d=__dbg;d.SURF.filter(s=>s.kind===9&&!s.dead).forEach(br=>d.destroySurf(br));d.AI.money=200;d.AI.waveT=0.1}")
t0=time.time()
for i in range(60):
    st=pg.evaluate("()=>{const d=__dbg;return {t:+(performance.now()/1000).toFixed(0),open:Object.keys(d.CROSS).map(k=>k+(d.crossOpen(k)?'+':'-')).join(''),roles:d.AI.list.filter(o=>!o.dead).map(o=>o.role+'@'+o.x.toFixed(0)+','+o.z.toFixed(0)).join(' '),toast:document.querySelector('#toast').textContent,bridges:d.SURF.filter(s=>s.kind===9&&!s.dead).length}}")
    if i%4==0: print(st)
    if st['bridges']>0 and '+' in st['open']: print('PONTE FEITA', st); break
    time.sleep(2)
print('erros', errs)
