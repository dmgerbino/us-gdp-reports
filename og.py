from PIL import Image, ImageDraw, ImageFont
W,H=1200,630
img=Image.new("RGB",(W,H),"#000000"); d=ImageDraw.Draw(img)
F="/usr/share/fonts/opentype/inter/"
def f(w,s): return ImageFont.truetype(F+{"b":"Inter-Bold.otf","s":"Inter-SemiBold.otf","r":"Inter-Regular.otf","m":"Inter-Medium.otf"}[w],s)
INK="#F0EDEA"; MUT="#888580"; ACC="#5B9BD5"; COR="#FF6B52"
d.text((64,52),"The GDP Breakdown",font=f("b",64),fill=INK)
x=64; t1="Q3 2026"; d.text((x,128),t1,font=f("r",30),fill=ACC)
x+=d.textlength(t1,font=f("r",30)); d.text((x,128)," · U.S. GDP, third estimate, released Dec 23, 2026",font=f("r",30),fill=MUT)
rows=[("Consumers",2.64),("Business investment",2.14),("Inventories",1.82),("Government",0.95),("Housing",-0.16),("Net exports",-3.14)]
lab=f("s",21); val=f("s",21)
zero=420; scale=52  # px per point
y0=196
for i,(n,v) in enumerate(rows):
    y=y0+i*36
    d.text((64,y),n,font=lab,fill=MUT)
    w=abs(v)*scale
    c=ACC if v>=0 else COR
    if v>=0: d.rectangle([zero,y+3,zero+w,y+23],fill=c); tx=zero+w+10; d.text((tx,y),f"+{v:.2f}",font=val,fill=INK)
    else:
        d.rectangle([zero-w,y+3,zero,y+23],fill=c); s=f"−{abs(v):.2f}"; tw=d.textlength(s,font=val)
        # place label to the right of zero line for negatives too, for clean alignment
        d.text((zero+10,y),s,font=val,fill=INK)
d.line([zero,y0-6,zero,y0+6*36-6],fill=MUT,width=2)
d.text((64,y0+6*36+2),"Contributions to growth, percentage points",font=f("r",21),fill=MUT)
big=f("b",150); s="4.3%"; tw=d.textlength(s,font=big)
d.text((1136-tw,176),s,font=big,fill=ACC)
for j,line in enumerate(["Real GDP growth, annual rate,","up from 3.4% first estimate"]):
    tw=d.textlength(line,font=f("r",26)); d.text((1136-tw,340+j*34),line,font=f("r",26),fill=MUT)
d.text((64,452),"Growth over past year",font=f("r",24),fill=MUT); d.text((64,482),"2.3%",font=f("s",44),fill=INK)
d.text((404,452),"Size of the economy",font=f("r",24),fill=MUT); d.text((404,482),"$33.07T",font=f("s",44),fill=INK)
s="Source: U.S. Bureau of Economic Analysis"; tw=d.textlength(s,font=f("r",21)); d.text((1136-tw,452),s,font=f("r",21),fill=MUT)
s="Updated Dec 25, 2026"; tw=d.textlength(s,font=f("b",26)); d.text((1136-tw,488),s,font=f("b",26),fill=INK)
import sys
img.save(sys.argv[1] if len(sys.argv)>1 else "og/2026-q3.png",optimize=True)
