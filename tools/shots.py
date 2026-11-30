import asyncio,sys
from playwright.async_api import async_playwright
FULL=len(sys.argv)>4
BASE=sys.argv[1]; TAG=sys.argv[2]; PAGES=sys.argv[3].split(',')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((1440,900),(390,844)):
      c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
      await c.add_init_script("sessionStorage.setItem('ksr-intro','1')")
      pg=await c.new_page(); errs=[]
      pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
      for n in PAGES:
        await pg.goto(BASE+n,wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(1200)
        await pg.screenshot(path=f'/workspace/lead8/qa/shots/{TAG}_{n.split(".")[0] or "index"}_{w}.png')
        if not FULL: 
          sw=await pg.evaluate("document.documentElement.scrollWidth"); print(n,w,"sw",sw,errs[:3]); errs.clear(); continue
        y=0
        while y < await pg.evaluate('document.body.scrollHeight'):
          y+=600; await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f'/workspace/lead8/qa/shots/{TAG}_{n.split(".")[0] or "index"}_{w}_full.png',full_page=True,timeout=120000,animations='disabled') if FULL else None
        sw=await pg.evaluate('document.documentElement.scrollWidth')
        print(n,w,'sw',sw,'errs',errs[:3]); errs.clear()
      await c.close()
    await b.close()
asyncio.run(main())
