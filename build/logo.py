import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
S=sys.argv[1]
def inst(w,wd=100):
    f=TTFont(f"{S}/fonts/OpenSans%5Bwdth,wght%5D.ttf")
    return instantiateVariableFont(f,{"wght":w,"wdth":wd})
def run(font,text,x0,base,size,track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm
    s=size/upm; pen=SVGPathPen(gs); x=x0
    for ch in text:
        g=cmap[ord(ch)]
        tp=TransformPen(pen,(s,0,0,-s,x,base)); gs[g].draw(tp)
        x+=gs[g].width*s+track
    return pen.getCommands(),x
f8=inst(800); f7=inst(700,90)
# Mark: "A" ink, "2" small orange tile, "Q" ink  (viewbox 0 0 120 64)
a,xa=run(f8,"A",0,52,68)
q,xq=run(f8,"Q",xa+22,52,68)
two,_=run(f8,"2",xa+5.5,31,22)
W=xq
print(W)
open("mark_parts.txt","w").write("\n".join([a,q,two,str(xa),str(W)]))
w,xw=run(f7,"SERVICES",0,12,15,2.4)
open("word.txt","w").write(w+"\n"+str(xw))
