import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':int(sys.argv[3]) if len(sys.argv)>3 else 1300,'height':900})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('https://cdn.jsdelivr.net/**',lambda r: r.abort())
        F='/home/claude/build/node_modules/@fontsource/noto-sans-telugu/files/'
        css="@font-face{font-family:'Noto Sans Telugu';font-weight:400;src:url(https://fonts.gstatic.com/t400.woff2)}@font-face{font-family:'Noto Sans Telugu';font-weight:600 700;src:url(https://fonts.gstatic.com/t700.woff2)}"
        await pg.route('https://fonts.googleapis.com/**',lambda r: r.fulfill(body=css,content_type='text/css'))
        async def gs(r):
            w='700' if 't700' in r.request.url else '400'
            await r.fulfill(path=F+f'noto-sans-telugu-telugu-{w}-normal.woff2',content_type='font/woff2',headers={'Access-Control-Allow-Origin':'*'})
        await pg.route('https://fonts.gstatic.com/**',gs)
        await pg.goto('file://'+sys.argv[1]); await pg.wait_for_timeout(500)
        await pg.click('.lang-sw button[data-l="te"]'); await pg.wait_for_timeout(300)
        for i,h in enumerate(sys.argv[2].split(',')):
            await pg.evaluate(f"location.hash='{h}'"); await pg.wait_for_timeout(1500 if i==0 else 500)
            await pg.screenshot(path=f'te_{h}.png')
            if h.startswith('q-'):
                for t in ['3','5']:
                    await pg.click(f'.ptabs button[data-t="{t}"]'); await pg.wait_for_timeout(300)
                    await pg.screenshot(path=f'te_{h}_{t}.png')
        print('ERR',errs); await b.close()
asyncio.run(main())
