import asyncio, os, json
from harness import page
from playwright.async_api import async_playwright
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "file://" + S + "/repo/index.html"
AXE = open(S + "/axe/node_modules/axe-core/axe.min.js").read()

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        for w, h, m in [(1440, 900, False), (390, 844, True), (360, 740, True)]:
            ctx, p, errs = await page(br, URL, w, h, mobile=m)
            await p.wait_for_timeout(4300)
            await p.add_style_tag(content="html{scroll-behavior:auto!important}")
            r = {"w": w, "errs": errs}
            r["overflow"] = await p.evaluate("""(()=>{const W=innerWidth;return [document.documentElement.scrollWidth,
              [...document.querySelectorAll('body *')].filter(e=>{const b=e.getBoundingClientRect();return b.right>W+1&&b.width>0&&!e.closest('svg')&&getComputedStyle(e).position!=='fixed'&&!e.closest('.tablist,.chips')}).slice(0,6).map(e=>e.className||e.tagName)]})()""")
            # tab bar checks
            if m:
                tb = []
                for sel in [None, "#remodel", "#rooms", "#faq", ".foot"]:
                    if sel:
                        await p.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'start'}});window.scrollBy(0,40)")
                    await p.wait_for_timeout(250)
                    tb.append(await p.evaluate("""(()=>{const t=document.getElementById('tabbar'),b=t.getBoundingClientRect();return [getComputedStyle(t).transform,Math.round(b.bottom)<=innerHeight,[...t.querySelectorAll('.tb.on')].map(a=>a.dataset.spy).join('|')]})()"""))
                r["tabbar"] = tb
                await p.evaluate("scrollTo(0,0)")
            # tabs keys
            await p.focus("#t-kitchen"); await p.keyboard.press("ArrowDown")
            a = await p.evaluate("document.activeElement.id+':'+!document.getElementById('p-bathroom').hidden")
            await p.keyboard.press("End"); b = await p.evaluate("document.activeElement.id")
            await p.keyboard.press("Home"); c = await p.evaluate("document.activeElement.id")
            r["tabs"] = [a, b, c]
            # readout stability
            hs = []
            for k in ["attic", "whole", "queens", "exterior", "kitchen"]:
                await p.click(f'.key[data-k="{k}"]')
                hs.append(await p.evaluate("[Math.round(document.getElementById('read').getBoundingClientRect().height),Math.round(document.getElementById('faq').getBoundingClientRect().top+scrollY)]"))
            r["readout"] = hs
            ph = []
            for t in ["kitchen", "bathroom", "whole"]:
                await p.click(f"#t-{t}")
                ph.append(await p.evaluate("Math.round(document.getElementById('rooms').getBoundingClientRect().top+scrollY)"))
            r["panels"] = ph
            # targets
            r["small"] = await p.evaluate("""[...document.querySelectorAll('a,button,input,select,textarea,summary')].filter(e=>{const b=e.getBoundingClientRect();const cs=getComputedStyle(e);return b.width>0&&cs.visibility!=='hidden'&&(b.width<24||b.height<24)&&!e.closest('p')&&!e.classList.contains('skip')&&e.type!=='radio'}).map(e=>(e.className||e.tagName)+':'+e.textContent.trim().slice(0,20))""")
            # axe
            await p.wait_for_timeout(600); await p.add_script_tag(content=AXE)
            res = await p.evaluate("""axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']}).then(r=>r.violations.map(v=>[v.id,v.nodes.length,v.nodes.slice(0,3).map(n=>n.target.join(' ')+' '+JSON.stringify(n.any[0]&&n.any[0].data||''))]))""")
            r["axe"] = res
            print(json.dumps(r, indent=1))
            if w == 390:
                await p.evaluate("scrollTo(0,0)"); await p.wait_for_timeout(300)
                await p.screenshot(path=S + "/m-hero.png")
                for s in ["#remodel", "#rooms", "#quote"]:
                    await p.evaluate(f"document.querySelector('{s}').scrollIntoView()"); await p.wait_for_timeout(300)
                    await p.screenshot(path=S + f"/m-{s[1:]}.png")
            await ctx.close()
        # reduced motion
        ctx, p, errs = await page(br, URL, 390, 844, rm=True, mobile=True)
        await p.wait_for_timeout(300)
        print("RM", await p.evaluate("[getComputedStyle(document.querySelector('.h1 .ln>span')).transform,getComputedStyle(document.querySelector('.hero .sheet')).opacity,getComputedStyle(document.getElementById('tabbar')).transform]"))
        await ctx.close()
        # desktop tabbar hidden
        ctx, p, errs = await page(br, URL, 1440, 900)
        print("desk tabbar", await p.evaluate("getComputedStyle(document.getElementById('tabbar')).display"))
        await ctx.close(); await br.close()
asyncio.run(main())
