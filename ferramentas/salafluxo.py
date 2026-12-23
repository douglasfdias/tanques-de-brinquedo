import sys;sys.path.insert(0,'/home/claude/tools')
from harness import start
# vence o quintal -> botão Entrar na sala -> sala começa sozinha com as melhorias -> vence a sala; e telas de início
H=sys.argv[1]
p,b,pg,errs=start(H,mode=None,w=667,h=320,render_every=1)
pg.add_style_tag(content=open('/home/claude/tools/fonts.css').read());pg.wait_for_timeout(1200);pg.screenshot(path='/home/claude/shots/f1.png')
pg.evaluate("()=>{document.querySelector('.hlp[data-h=\"2\"]').click();document.querySelector('.dif[data-d=\"facil\"]').click();document.querySelector('.mode[data-m=\"battle\"]').click()}");pg.wait_for_timeout(1500)
print('quintal',pg.evaluate("()=>[__dbg.SCN,__dbg.ALLY?__dbg.ALLY.length:'?',document.body.className]"))
pg.evaluate("()=>{__dbg.startVictory()}")
for i in range(60):
  pg.wait_for_timeout(1000)
  if pg.evaluate("()=>!!document.querySelector('#nextS')"):break
print('botão em',i,'s');pg.screenshot(path='/home/claude/shots/f2.png')
if pg.evaluate("()=>!!document.querySelector('#nextS')"):
  print('camp',pg.evaluate("()=>localStorage.getItem('tq_camp')"))
  pg.evaluate("()=>document.querySelector('#nextS').click()");pg.wait_for_timeout(9000)
  pg.add_style_tag(content=open('/home/claude/tools/fonts.css').read());pg.wait_for_timeout(1500)
  print('sala',pg.evaluate("()=>[__dbg.SCN,__dbg.AI.list.length,!!__dbg.AI.c,document.querySelector('#ov').hidden,sessionStorage.getItem('tq_go')]"));pg.screenshot(path='/home/claude/shots/f3.png')
  pg.evaluate("()=>__dbg.startVictory()")
  for i in range(60):
    pg.wait_for_timeout(1000)
    if pg.evaluate("()=>/venceram a sala/.test(document.querySelector('#ovT').textContent)&&!document.querySelector('#ov').hidden"):break
  print('fim da sala',i,'s');pg.screenshot(path='/home/claude/shots/f4.png')
print('erros',errs[:5]);b.close();p.stop()
