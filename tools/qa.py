import asyncio,sys,json,re
from playwright.async_api import async_playwright
BASE=sys.argv[1]
PAGES=['index.html','services.html','process.html','about.html','reviews.html','gallery.html','faq.html','contact.html','nope-404.html']
BAN=r'\b(guarantee[ds]?|bonded|insured|best|expert|specialist|#1|lifetime warranty)\b'
JS='''()=>{const out={};const d=document.documentElement;out.sw=d.scrollWidth;
out.broken=[...document.images].filter(i=>!i.closest('[hidden]')&&i.complete&&i.naturalWidth===0&&i.getAttribute('src')).map(i=>i.src);
const names=[...document.images].map(i=>(i.getAttribute('src')||'').split('/').pop()).filter(n=>n&&!/^logo|favicon/.test(n));
out.dups=names.filter((n,i)=>names.indexOf(n)!==i);
out.ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{const j=JSON.parse(s.textContent);return j['@type']}catch(e){return 'BAD'}});
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,txt=[];while(n=w.nextNode()){if(n.parentElement.closest('blockquote.rq,script,style'))continue;txt.push(n.textContent)}
out.text=txt.join(' ');
out.hiddenRv=[...document.querySelectorAll('[data-rv]')].filter(e=>getComputedStyle(e).opacity==='0').length;
out.odo=[...document.querySelectorAll('.tm-cell')].map(c=>{const sh=[...c.querySelectorAll('.odo>span')].map(s=>{if(s.classList.contains('fx'))return s.textContent;const m=getComputedStyle(s.firstChild).transform;const y=m==='none'?0:-parseFloat(m.split(',')[5]);const fs=parseFloat(getComputedStyle(s.firstChild).fontSize);return String(Math.round(y/fs))}).join('');return [sh,c.querySelector('.sr').textContent]});
out.circle=[...document.querySelectorAll('body *')].filter(e=>{const s=getComputedStyle(e);return s.position==='fixed'&&s.borderRadius==='50%'&&s.pointerEvents==='none'}).length;
return out}'''
async def main():
  issues=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h,rm in((1440,900,'no-preference'),(390,844,'no-preference'),(390,844,'reduce')):
      c=await b.new_context(viewport={'width':w,'height':h},reduced_motion=rm)
      await c.add_init_script("sessionStorage.setItem('ksr-intro','1')")
      pg=await c.new_page();errs=[]
      pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None);pg.on('pageerror',lambda e:errs.append(str(e)))
      for n in PAGES:
        errs.clear()
        await pg.goto(BASE+n,wait_until='domcontentloaded',timeout=60000);await pg.wait_for_timeout(800)
        y=0
        while y< await pg.evaluate('document.body.scrollHeight'):
          y+=500;await pg.evaluate(f'window.scrollTo({{top:{y},behavior:"instant"}})');await pg.wait_for_timeout(90)
        await pg.wait_for_timeout(1800)
        r=await pg.evaluate(JS)
        e=[x for x in errs if not (n.startswith('nope') and '404' in x)]
        bad=[]
        if r['sw']>w:bad.append(f"overflow {r['sw']}")
        if r['broken']:bad.append(f"broken {r['broken']}")
        if r['dups']:bad.append(f"dups {r['dups']}")
        if 'BAD' in r['ld']:bad.append('bad ld')
        if e:bad.append(f'console {e[:2]}')
        if r['hiddenRv']:bad.append(f"hidden reveals {r['hiddenRv']}")
        for sh,sr in r['odo']:
          if sh!=sr:bad.append(f'odo {sh}!={sr}')
        if r['circle']:bad.append('cursor circle?')
        m=re.findall(BAN,r['text'],re.I)
        if m:bad.append(f'banned {set(m)}')
        if re.search(r'\{[A-Z_]+\}',r['text']):bad.append('placeholder leak')
        print(f"{n:16}{w} {rm:13} h={await pg.evaluate('document.body.scrollHeight'):6} ld={r['ld']} {'OK' if not bad else bad}")
        issues+=bad
      if w==390 and rm=='no-preference':
        await pg.goto(BASE+'index.html',wait_until='domcontentloaded');await pg.click('.burger');await pg.wait_for_timeout(300)
        vis=await pg.evaluate("!document.querySelector('#mnav').hidden");print('mobile menu opens',vis)
        if not vis: issues.append('menu')
      await c.close()
    await b.close()
  print('ISSUES',issues)
asyncio.run(main())
