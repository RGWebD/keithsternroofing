import asyncio,sys
from playwright.async_api import async_playwright
BASE=sys.argv[1];T=sys.argv[2]
S='/workspace/lead8/qa/shots/'
async def scrollall(pg):
  y=0
  while y< await pg.evaluate('document.body.scrollHeight'):
    y+=600;await pg.evaluate(f'window.scrollTo({{top:{y},behavior:"instant"}})');await pg.wait_for_timeout(80)
async def at(pg,sel,off=90):
  await pg.evaluate(f'''(()=>{{const e=document.querySelector("{sel}");const r=e.getBoundingClientRect();window.scrollTo({{top:r.top+scrollY-{off},behavior:"instant"}})}})()''');await pg.wait_for_timeout(900)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((1440,900),(390,844)):
      c=await b.new_context(viewport={'width':w,'height':h});await c.add_init_script("sessionStorage.setItem('ksr-intro','1')")
      pg=await c.new_page();await pg.goto(BASE,wait_until='load',timeout=60000);await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'{S}{T}_hero_{w}.png')
      await scrollall(pg)
      await at(pg,'#main .rbsec .rb' if w>500 else '#main .rbsec .rb-stage',100)
      await pg.click('#rbh-tab6');await pg.wait_for_timeout(1500)
      await pg.screenshot(path=f'{S}{T}_builder_{w}.png')
      await pg.click('#rbh-tab8');await pg.wait_for_timeout(1200)
      await pg.screenshot(path=f'{S}{T}_builder_final_{w}.png')
      await at(pg,'.stats .tape',200);await pg.screenshot(path=f'{S}{T}_tape_{w}.png')
      await at(pg,'.cta-band',60);await pg.wait_for_timeout(800);await pg.screenshot(path=f'{S}{T}_yardsign_{w}.png')
      # mid-wipe
      await pg.evaluate('window.scrollTo({top:0,behavior:"instant"})');await pg.wait_for_timeout(600)
      await pg.click('.hero .gf-next');await pg.wait_for_timeout(470);await pg.screenshot(path=f'{S}{T}_wipe_{w}.png')
      await pg.goto(BASE+'process.html',wait_until='domcontentloaded');await pg.wait_for_timeout(1000);await scrollall(pg)
      await at(pg,'.rbsec .rb',100);await pg.click('#rbp-tab6');await pg.wait_for_timeout(1500);await pg.screenshot(path=f'{S}{T}_process_builder_{w}.png')
      await c.close()
    await b.close()
asyncio.run(main())
