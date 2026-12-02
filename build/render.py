import asyncio,os,sys,subprocess
from harness import page
from playwright.async_api import async_playwright
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL="file://"+S+"/repo/og/og-video.html"
MODE=sys.argv[1]
async def main():
  async with async_playwright() as pw:
    br=await pw.chromium.launch();ctx,p,errs=await page(br,URL,1200,630)
    await p.wait_for_timeout(800);await p.evaluate("document.fonts.ready")
    if errs:print(errs)
    if MODE=="keys":
      for t in [1.3,3.0,4.9,8.0]:
        await p.evaluate(f"render({t})");await p.screenshot(path=f"{S}/og-{t}.png")
    else:
      out=S+"/repo/og/og-video.tmp.mp4"
      ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","60","-c:v","mjpeg","-i","-","-c:v","libx264","-crf","20","-preset","veryfast","-pix_fmt","yuv420p","-movflags","+faststart",out],stdin=subprocess.PIPE)
      for i in range(480):
        await p.evaluate(f"render({i/60})")
        ff.stdin.write(await p.screenshot(type="jpeg",quality=92))
      ff.stdin.close();rc=ff.wait()
      await p.evaluate("render(8)");await p.screenshot(path=S+"/repo/og/og-image.jpg",type="jpeg",quality=92)
      if rc==0: os.replace(out,S+"/repo/og/og-video.mp4")
      print("rc",rc)
    await br.close()
asyncio.run(main())
