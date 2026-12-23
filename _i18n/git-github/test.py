import asyncio,json,subprocess,os
from playwright.async_api import async_playwright
U="file:///home/claude/aws-de/git-github/index.html"; W="/home/claude/work/"
LV=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require("./levels.js").LEVELS.map(l=>l.sol)))'],cwd=W))
PR=json.load(open(W+'p.json'))['PROBLEMS']
async def route(r):
    u=r.request.url
    if 'pyodide@0.29.3/' in u:
        f=W+'node_modules/pyodide/'+u.split('0.29.3/')[1]
        ct='application/wasm' if f.endswith('wasm') else 'text/javascript' if f.endswith('js') else 'application/octet-stream'
        return await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':ct}) if os.path.exists(f) else await r.abort()
    if u.startswith('file:') or u.startswith('blob:'): return await r.continue_()
    await r.abort()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); errs=[]
        for name,vp in [("desk",{"width":1300,"height":900}),("mob",{"width":390,"height":844})]:
            c=await b.new_context(viewport=vp,color_scheme="light" if name=="desk" else "dark"); await c.route('**/*',route)
            pg=await c.new_page(); pg.on("pageerror",lambda e:errs.append(name+str(e)))
            await pg.goto(U); await pg.wait_for_timeout(500)
            r=await pg.evaluate("""async()=>{const bad=[];for(const l of document.querySelectorAll('section.lesson')){location.hash=l.id;await new Promise(r=>setTimeout(r,25));const t=[...l.querySelectorAll(':scope>.tabs button')];for(const b of (t.length?t:[null])){b&&b.click();await new Promise(r=>setTimeout(r,8));if(document.documentElement.scrollWidth>innerWidth+1)bad.push(l.id+':'+(b?b.innerText:''))}}return bad}""")
            print(name,'overflow',r)
            print(await pg.evaluate("[document.querySelectorAll('nav.side li:not([hidden])').length,document.querySelector('#prog').textContent,document.querySelectorAll('.qq').length]"))
            for h in ["home","rebase","playground","coding","oidc-aws"]:
                await pg.goto(U+"#"+h); await pg.wait_for_timeout(1500); await pg.screenshot(path=f"{W}shots/{name}-{h}.png")
            if name=="desk":
                await pg.goto(U+"#playground"); await pg.wait_for_timeout(300)
                for i,sol in enumerate(LV):
                    await pg.locator("#pgRoot .pills button").nth(i).click()
                    for k in sol:
                        await pg.fill("#pgRoot .term input",k); await pg.press("#pgRoot .term input","Enter")
                    if not await pg.locator("#pgRoot .win").count(): print("mission fail",i+1)
                await pg.wait_for_timeout(700); await pg.screenshot(path=W+"shots/pg-done.png",full_page=False)
                await pg.goto(U+"#coding"); await pg.wait_for_timeout(300)
                for i,q in enumerate(PR):
                    await pg.locator("#pyRoot .pills button").nth(i).click(); await pg.fill(".pyed",q['sol']); await pg.click("#pyRoot .mini-btn.go")
                    try: await pg.wait_for_selector("#pyRoot .win",timeout=60000)
                    except Exception: print("py fail",q['id'],await pg.inner_text("#pyRoot"))
                await pg.locator("#pyRoot .pills button").nth(0).click(); await pg.fill(".pyed","def changed_jobs(p):\n    return p"); await pg.click("#pyRoot .mini-btn.go"); await pg.wait_for_selector(".tres.no"); print((await pg.inner_text("#pyRoot"))[-330:])
                await pg.fill(".pyed","while True: pass"); await pg.click("#pyRoot .mini-btn.go"); await pg.wait_for_selector("text=Stopped after",timeout=30000); print("loop guard ok")
            else:
                await pg.click("#langBtn"); await pg.goto(U+"#revert"); await pg.wait_for_timeout(2500); await pg.screenshot(path=W+"shots/mob-te.png",full_page=True)
                await pg.goto(U+"#playground"); await pg.wait_for_timeout(300); await pg.locator("#pgRoot .pills button").nth(7).click(); await pg.fill("#pgRoot .term input","git merge feature/scale"); await pg.press("#pgRoot .term input","Enter"); await pg.wait_for_timeout(900); await pg.screenshot(path=W+"shots/mob-pg.png",full_page=True)
            await c.close()
        print('errors',errs); await b.close()
asyncio.run(main())
