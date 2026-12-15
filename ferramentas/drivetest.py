import sys, time, json
NAMES=sys.argv[2] if len(sys.argv)>2 else ''
sys.argv=[sys.argv[0], sys.argv[1], '1', 'explore', '0']
exec(open('/home/claude/tools/soak.py').read().split("    print('erros iniciais'")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif True:"))
time.sleep(1)
names=NAMES.split(',') if NAMES else ['Raiz','Árvore','Tênis','Carrinho','Mangueira','Balanço','Calha','Formigueiro','Vaso','Regador','Gnomo de jardim','Castelo de areia']
res=pg.evaluate("""(names)=>{const d=__dbg,K=d.keys,out={};window.__simOn=true;
  const cases=[];for(const o of d.OBS){if(o.dead||!names.includes(o.name))continue;for(const[k,dx,dz]of[['a',1,0],['d',-1,0],['w',0,1],['s',0,-1]]){const sx=o.x+dx*(o.ext+3),sz=o.z+dz*(o.ext+3);if(sx<3||sz<3||sx>157||sz>117)continue;cases.push({o,k,sx,sz})}}
  return new Promise(res=>{let i=0,f=0;const worst={};function step(){
    if(i>=cases.length){['w','a','s','d'].forEach(x=>K[x]=false);res(worst);return}
    const c=cases[i];if(f===0){['w','a','s','d'].forEach(x=>K[x]=false);d.tank.x=c.sx;d.tank.z=c.sz;d.tank.vx=d.tank.vz=0;d.tank.y=d.ground(c.sx,c.sz).y;K[c.k]=true}
    f++;if(f>70){// medir: a menor folga entre o casco (2 círculos) e a forma do objeto
      let pen=0;for(const sg of[1,-1]){const x=d.tank.x+Math.cos(d.tank.head)*.36*sg,z=d.tank.z-Math.sin(d.tank.head)*.36*sg;const P=d.obsPush(c.o,x,z,.9);if(P&&P.ov>pen)pen=P.ov}
      const n=c.o.name;worst[n]=Math.max(worst[n]||0,+pen.toFixed(3));i++;f=0}
    setTimeout(step,0)}step()})}""", names)
print('maior penetração do casco (unidades) depois de 2,3 s empurrando contra cada objeto:'); print(json.dumps(res,ensure_ascii=False))
print('erros',errs)
