import asyncio,json,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('https://fonts.googleapis.com/**',lambda r: r.abort())
        await pg.route('https://cdn.jsdelivr.net/**',lambda r: r.abort())
        await pg.route('https://cdnjs.cloudflare.com/**',lambda r: r.abort())
        await pg.goto('file:///home/claude/aws-de/sql-de/index.html'); await pg.wait_for_timeout(1000)
        seen=set(); order=[]
        async def scan(tag):
            for u in await pg.evaluate('window.__teScan()'):
                if u['k'] not in seen: seen.add(u['k']); order.append({'k':u['k'],'en':u['en'],'r':tag})
        ids=await pg.evaluate("[...new Set([...document.querySelectorAll('#side a[href^=\"#\"]')].map(a=>a.getAttribute('href').slice(1)))]")
        print('routes',len(ids))
        for r in ids:
            await pg.evaluate(f"location.hash='{r}'"); await pg.wait_for_timeout(80)
            await scan(r)
            nf=await pg.evaluate("document.querySelectorAll('figure.anim').length")
            for fi in range(nf):
                nd=await pg.evaluate(f"document.querySelectorAll('figure.anim')[{fi}].querySelectorAll('.dot').length")
                for di in range(nd):
                    await pg.evaluate(f"document.querySelectorAll('figure.anim')[{fi}].querySelectorAll('.dot')[{di}].click()")
                    await scan(r)
        await pg.evaluate("document.getElementById('openPg').click()"); await scan('pg')
        json.dump(order,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
        print(len(order), sum(len(o['en']) for o in order), 'errs',errs[:3])
        await b.close()
asyncio.run(main())
