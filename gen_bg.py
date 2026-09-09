from PIL import Image, ImageDraw
import os
OUT = r"C:\Users\nima\AudioSwitchGadget\gadget\images"
os.makedirs(OUT, exist_ok=True)
THEMES = {
 "dark":(20,29,43),"black":(16,16,18),"blue":(12,35,64),
 "light":(233,237,242),"glass":(28,41,64,130),"pink":(36,24,38),
 "purple":(37,22,54),"green":(20,36,28),"orange":(42,28,16),"red":(42,20,20)}
SIZES={"small":(150,80),"medium":(210,104),"large":(260,128)}
RADII=[0,6,12,18]; c=0
WHITE=(255,255,255,255)
for tk,t in THEMES.items():
    if isinstance(t,tuple) and len(t)==4: r_,g_,b_,a_=t
    else: r_,g_,b_,a_=t+(255,)
    for sk,(w,h) in SIZES.items():
        for r in RADII:
            img=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(img)
            # white outer ring (1px) via white rounded rect, then inner theme fill inset by 1
            if r>0:
                d.rounded_rectangle([0,0,w-1,h-1],radius=r,fill=WHITE)
                d.rounded_rectangle([1,1,w-2,h-2],radius=max(r-1,1),fill=(r_,g_,b_,a_))
            else:
                d.rectangle([0,0,w-1,h-1],fill=WHITE)
                d.rectangle([1,1,w-2,h-2],fill=(r_,g_,b_,a_))
            img.save(os.path.join(OUT,"bg_%s_%s_%d.png"%(tk,sk,r))); c+=1
print("regenerated bg with white ring",c)
