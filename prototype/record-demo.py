import asyncio, shutil
from playwright.async_api import async_playwright
async def main():
    shutil.rmtree('vid_full', ignore_errors=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await b.new_context(viewport={'width':1500,'height':900},record_video_dir='vid_full',record_video_size={'width':1500,'height':900})
        pg=await ctx.new_page(); W=pg.wait_for_timeout
        async def tab(t): await pg.click(f'button[data-t={t}]'); await W(1500)
        await pg.goto('file:///home/claude/swiggy/prototype/index.html'); await W(3000)
        # 1 Runs: join the 10:30 PM run
        await pg.click('text=Join this run with my squad'); await W(2500)
        # 2 Squad cart: quick orders, typed order, coupons if the cart qualifies
        await tab('squad')
        for s in ['2 maggi and 1 oreo shake','1 chicken roll']:
            await pg.click(f'.sugg >> text={s}'); await W(2200)
        await pg.select_option('#who','Meera'); await pg.type('#txt','1 cold coffee and brownie',delay=60); await pg.press('#txt','Enter'); await W(2500)
        if await pg.locator('button:has-text("Find squad coupons")').count():
            await pg.click('button:has-text("Find squad coupons")'); await W(2500)
        # 3 Pay: split and UPI requests
        await tab('pay')
        if await pg.locator('text=Send UPI requests').count():
            await pg.click('text=Send UPI requests'); await W(5000)
        # 4 Track
        await tab('track'); await W(4000)
        # 5 Treat mode (Dineout)
        await tab('treat')
        await pg.click('text=Find group-friendly'); await W(2200)
        await pg.click('text=The Terrace Grill'); await W(1800)
        await pg.click('text=8:00 PM'); await W(900)
        await pg.click('text=Book table'); await W(3000)
        # 5b Pickup: scheduled pre-order, then restaurant marks ready
        await tab('pickup')
        await pg.click('text=Burrito bowl'); await W(900)
        await pg.click('text=Burrito bowl'); await W(900)
        await pg.click('text=Nachos'); await W(900)
        await pg.click('text=1:30 PM'); await W(900)
        await pg.click('text=Schedule pickup & pay'); await W(3500)
        await pg.click('text=Simulate: restaurant marks ready'); await W(3500)
        # 6 Partner views
        await tab('runs')
        await pg.click('#pOps'); await W(3000)
        await pg.click('#pRes'); await W(3500)
        await pg.click('#pRider'); await W(4500)
        await W(1000)
        await ctx.close(); await b.close()
asyncio.run(main())
