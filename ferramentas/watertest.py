import sys, time, json
sys.argv=[sys.argv[0], '/home/claude/game/index.html', '1', 'battle', '0']
exec(open('/home/claude/tools/soak.py').read().split("    print('erros iniciais'")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif True:"))
time.sleep(2); print('erros', errs)
r=pg.evaluate("""()=>{const d=__dbg,out={};
 out.openStart=Object.keys(d.CROSS).map(k=>k+':'+d.crossOpen(k)).join(' ');
 // poça isolada num gramado plano
 const px=60,pz=60;const hs=[];for(let n=0;n<6;n++){d.crater(px,pz,1.8,.24);hs.push(+d.terrH(px,pz).toFixed(2)+'/'+['G','T','P','S','M','raso','FUNDO'][d.TYG[(pz|0)*160+(px|0)]])}out.poca=hs.join(' → ');
 // cortar a passagem norte com tiros em linha (x=80, z de 27 a 33)
 const cut=[];let shots=0;for(const z of [27.5,29.5,31.5,33,28.5,30.5,32.5]){if(!d.crossOpen('N'))break;d.crater(80,z,1.8,.24);shots++;cut.push(z)}
 out.tirosParaCortarNorte=shots+' ('+cut.join(',')+') aberta='+d.crossOpen('N');
 return out}""")
print(json.dumps(r,ensure_ascii=False,indent=1))
# afundar: tanque em cima de um ponto que vira fundo
r=pg.evaluate("""()=>{const d=__dbg;d.tank.x=80;d.tank.z=97;d.tank.y=d.ground(80,97).y;window.__simOn=true;return d.isDeep(80,97)}""")
pg.evaluate("()=>{const d=__dbg;for(const z of[94.5,96.5,98.5,99.7])d.crater(80,z,1.8,.24)}")
time.sleep(1.5)
print('afundando/morto:', pg.evaluate("()=>[__dbg.PLs.sink,__dbg.PLs.dead,__dbg.isDeep(80,97),__dbg.crossOpen('S')]"))
# destruir a régua → nenhuma travessia aberta → construtor faz ponte
pg.evaluate("()=>{const d=__dbg;const br=d.SURF.find(s=>s.kind===9);d.destroySurf(br);d.AI.money=200;d.AI.waveT=0.1}")
t0=time.time()
for i in range(60):
    st=pg.evaluate("()=>{const d=__dbg;return {t:+(performance.now()/1000).toFixed(0),open:Object.keys(d.CROSS).map(k=>k+(d.crossOpen(k)?'+':'-')).join(''),roles:d.AI.list.filter(o=>!o.dead).map(o=>o.role+'@'+o.x.toFixed(0)+','+o.z.toFixed(0)).join(' '),toast:document.querySelector('#toast').textContent,bridges:d.SURF.filter(s=>s.kind===9&&!s.dead).length}}")
    if i%4==0: print(st)
    if st['bridges']>0 and '+' in st['open']: print('PONTE FEITA', st); break
    time.sleep(2)
print('erros', errs)
