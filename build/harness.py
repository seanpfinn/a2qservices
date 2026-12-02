import base64, os, sys, json, asyncio
from playwright.async_api import async_playwright
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = f"{S}/fonts"
def b64(p): return base64.b64encode(open(p, "rb").read()).decode()
FACES = f"""
@font-face{{font-family:'Open Sans';src:url(data:font/ttf;base64,{b64(F+'/OpenSans%5Bwdth,wght%5D.ttf')}) format('truetype');font-weight:300 800;font-style:normal}}
@font-face{{font-family:'Open Sans';src:url(data:font/ttf;base64,{b64(F+'/OpenSans-Italic%5Bwdth,wght%5D.ttf')}) format('truetype');font-weight:300 800;font-style:italic}}
@font-face{{font-family:'Zilla Slab';src:url(data:font/ttf;base64,{b64(F+'/ZillaSlab-SemiBold.ttf')}) format('truetype');font-weight:600;font-style:normal}}
@font-face{{font-family:'Zilla Slab';src:url(data:font/ttf;base64,{b64(F+'/ZillaSlab-SemiBoldItalic.ttf')}) format('truetype');font-weight:600;font-style:italic}}
@font-face{{font-family:'IBM Plex Mono';src:url(data:font/ttf;base64,{b64(F+'/IBMPlexMono-Regular.ttf')}) format('truetype');font-weight:400}}
@font-face{{font-family:'IBM Plex Mono';src:url(data:font/ttf;base64,{b64(F+'/IBMPlexMono-Medium.ttf')}) format('truetype');font-weight:500}}
"""
async def page(br, url, w, h, rm=False, mobile=False, scale=1, inject_early=True):
    ctx = await br.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale,
                               reduced_motion="reduce" if rm else "no-preference", is_mobile=mobile, has_touch=mobile)
    await ctx.route("**/fonts.googleapis.com/**", lambda r: r.fulfill(status=200, content_type="text/css", body=""))
    await ctx.route("**/fonts.gstatic.com/**", lambda r: r.abort())
    if inject_early:
        await ctx.add_init_script("""(()=>{const css=%s;const add=()=>{const s=document.createElement('style');s.textContent=css;(document.head||document.documentElement).appendChild(s)};if(document.head)add();else document.addEventListener('DOMContentLoaded',add,{once:true});})()""" % json.dumps(FACES))
    p = await ctx.new_page()
    errs = []
    p.on("pageerror", lambda e: errs.append(str(e)))
    await p.goto(url)
    return ctx, p, errs
