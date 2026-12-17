from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=str(Path('browser').resolve()) if Path('browser').exists() else None,args=['--no-sandbox','--disable-gpu'])
 p=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 p.set_default_timeout(3000)
 p.on('pageerror',lambda e:print('ERROR',e))
 ev=p.evaluate
 def click(sel):
  p.locator(sel).first.evaluate('e=>e.click()')
 def home(action):
  p.goto(Path('index.html' if len(sys.argv)==1 else 'live.html').resolve().as_uri()+'?refresh=72020261202')
  click('#screen [onclick="'+action+'()"]')
 def save():return ev("localStorage.pq2")
 def image():
  return ev("""async()=>{let i=document.querySelector('dialog[open] img');if(!i)return '';await i.decode();if(!i.alt||!i.naturalWidth||document.documentElement.scrollWidth>390)throw Error('image/layout '+document.documentElement.scrollWidth);return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(i.src)))).join()}""")
 def answer(j):
  before=save()
  click(':nth-match(#screen .option,'+str((j+1)%2+1)+')')
  assert not image() and before==save()
  click(':nth-match(#screen .option,'+str(j+1)+')')
  h=image()
  if h:click('dialog[open]>button')
  return h
 try:
  home('finance')
  for id,x in [('down','20'),('down',''),('down','-1'),('down','101'),('down','100'),('down','0'),('rate','0'),('rate',''),('price','')]:
   p.fill('#'+id,x);click('[onclick="calculate()"]');print(id,x,p.inner_text('#feedback')[:95])
  home('resumeCareer')
  keys=ev('fullReviewItems().map(q=>q.correct)')
  reg=[]
  for n,j in enumerate(keys[:40]):
   reg.append(answer(j))
   if n in (12,25):home('resumeCareer')
  home('office');print(p.inner_text('#screen')[-770:])
  if len(sys.argv)>1:
   home('startReview');hits=[]
   for j in keys:
    hits.append(answer(j))
    if not hits[-1]:click('#feedback .next-action')
   print('Baseline Review',sum(map(bool,hits)),'Academy',sum(map(bool,hits[40:64])))
   sys.exit()
  assert ev('state.revenue===46625&&state.careerLedger.length===3')
  home('academy');click('[onclick="nextAcademy()"]')
  for j in keys[40:64]:reg.append(answer(j))
  for start,end,action in [(64,72,'permits'),(72,75,'market')]:
   home(action)
   for n,j in enumerate(keys[start:end]):
    click(':nth-match(#screen .option,'+str(n+1)+')');reg.append(answer(j))
  print('regular',len(set(reg)))
  home('startReview');before=save()
  rev=[answer(j) for j in keys]
  assert before==save() and rev==reg and len(set(rev))==75 and all(rev)
  print('PASS',p.inner_text('#screen')[-160:])
  ev('state.careerLedger.push(state.careerLedger[0]);delete state.condoClosed;state.careerLedger.splice(2,1);save()')
  home('office');ev('closeCareer();closeCondo();closeSeller();save()');p.reload()
  assert ev('state.revenue===46625&&state.careerLedger.length===3&&state.cash===2400')
  print('migration PASS')
 except Exception:
  print(p.inner_text('body')[-650:]);raise
