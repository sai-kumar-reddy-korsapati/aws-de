import asyncio,json,sys
from playwright.async_api import async_playwright
base='/home/claude/build/node_modules/@electric-sql/pglite/dist/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1300,'height':900})
        await pg.route('https://fonts.googleapis.com/**',lambda r: r.abort())
        await pg.route('https://cdn.jsdelivr.net/**',lambda r: r.abort())
        await pg.goto('file:///home/claude/build/out/index.html'); await pg.wait_for_timeout(800)
        seen={}; order=[]
        async def scan(tag):
            for u in await pg.evaluate('window.__teScan()'):
                if u['k'] not in seen: seen[u['k']]=u['en']; order.append({'k':u['k'],'en':u['en'],'r':tag})
        routes=await pg.evaluate("ORDER_ALL")  if False else None
        D=await pg.evaluate("JSON.parse(document.getElementById('data').textContent)")
        rs=['start','practice','method','picker','db','play']
        for pt in D['patterns']:
            rs.append('p-'+pt['id']); rs+=['q-'+q['id'] for q in D['questions'] if q['p']==pt['id']]
        rs+=['concepts','flashcards','mock','cheat','dialects']
        for r in rs:
            await pg.evaluate(f"location.hash='{r}'"); await pg.wait_for_timeout(120)
            await scan(r)
            if r.startswith('q-'):
                n=await pg.locator('.stepdots button').count()
                for i in range(n):
                    await pg.evaluate(f"document.querySelectorAll('.stepdots button')[{i}].click()"); await pg.wait_for_timeout(40); await scan(r)
                await pg.evaluate("document.querySelector('#hint').click();document.querySelector('#hint').click()"); await scan(r)
            if r=='picker':
                for i in range(10):
                    await pg.click('.drillopts button >> nth=0'); await scan(r); await pg.click('#dn')
                await scan(r)
            if r=='mock':
                for i in range(15): await pg.click('#mnew'); await scan(r)
        json.dump(order,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
        print(len(order), sum(len(o['en']) for o in order))
        await b.close()
asyncio.run(main())
