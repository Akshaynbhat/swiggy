import re,sys,asyncio
from playwright.async_api import async_playwright
src=open(sys.argv[1]).read()
def ic(m):
    s=open(f"node_modules/lucide-static/icons/{m.group(1)}.svg").read()
    s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    return s.replace('width="24" height="24"','')
out=re.sub(r'\{\{i:([a-z0-9-]+)\}\}',ic,src)
open('built.html','w').write(out)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=2)
        await pg.goto('file:///home/claude/ffc/built.html'); await pg.wait_for_timeout(800)
        n=await pg.locator('.slide').count()
        for i in range(n):
            await pg.locator('.slide').nth(i).screenshot(path=f'png/s{i+1}.png')
        await pg.pdf(path=sys.argv[2],width='1920px',height='1080px',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
        await b.close()
asyncio.run(main())
