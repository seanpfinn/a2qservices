import sys,os,json,re
sys.path.insert(0,os.path.dirname(__file__))
from house import house,ROOMS
B=os.path.dirname(os.path.abspath(__file__))
t=open(B+'/og-template.html').read()
idx=open(B+'/../repo/index.html').read()
logo=re.search(r'<defs>(<symbol id="a2q-mark".*?)</defs>',idx,re.S).group(1)
grain=re.search(r'--grain:(url\(.*?\));',idx).group(1)
mw=re.search(r'class="mk" viewBox="0 0 ([\d.]+) 68"',idx).group(1)
ww=re.search(r'class="wd" viewBox="0 0 ([\d.]+) 13"',idx).group(1)
items=["Licensed & insured","Serving Queens","(347) 292-9452","Kitchens","Baths","Repairs","Custom builds","Attic to yard","Free quotes"]
tick="".join(f"{x}<i>◆</i>" for x in items)*4
rep={"{{LOGO}}":logo,"{{GRAIN}}":grain,"{{MW}}":mw,"{{WW}}":ww,"{{HOUSE}}":house("hero"),"{{TICK}}":tick,
 "{{ROOMS}}":json.dumps([{"k":r[0]} for r in ROOMS])}
for k,v in rep.items(): t=t.replace(k,v)
open(B+'/../repo/og/og-video.html','w').write(t);print('ok')
