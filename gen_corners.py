# Generate corner_<theme>_<corner>_<radius>.png — 4 corner shapes (TL/TR/BL/BR) per theme/radius.
import os
from PIL import Image, ImageDraw

THEMES = {
    'dark':'#1c2634','black':'#0c0c0c','blue':'#0b2540','light':'#e8e8ea',
    'glass':'#1c293a','pink':'#241826','purple':'#251636','green':'#14241c',
    'orange':'#2a1c10','red':'#2a1414',
}
RADII = [0,6,12,18]
CORN = {'TL':(1,1),'TR':(-1,1),'BL':(1,-1),'BR':(-1,-1)}

d = r"C:\Users\nima\AudioSwitchGadget\gadget\images"
made = 0
for name, color in THEMES.items():
    h = color.lstrip('#'); rgb = tuple(int(h[i:i+2],16) for i in (0,2,4))
    for r in RADII:
        base = Image.new('RGBA',(16,16),(0,0,0,0))
        dr = ImageDraw.Draw(base)
        if r <= 0:
            dr.rectangle([0,0,15,15], fill=rgb+(255,))
        else:
            dr.ellipse([0,0,r*2-1,r*2-1], fill=rgb+(255,))
            dr.rectangle([0,0,15,r-1], fill=rgb+(255,))
            dr.rectangle([0,0,r-1,15], fill=rgb+(255,))
        px = base.load()
        for y in range(16):
            for x in range(16):
                inside = (r<=0) or (x<r) or (y<r) or ((x-r)**2+(y-r)**2 <= r*r)
                px[x,y] = rgb+(255,) if inside else (0,0,0,0)
        # produce 4 oriented corners
        for k,(sx,sy) in CORN.items():
            im = base.transpose(Image.FLIP_LEFT_RIGHT) if sx==-1 else base
            im = im.transpose(Image.FLIP_TOP_BOTTOM) if sy==-1 else im
            im.save(os.path.join(d, f"corner_{name}_{k}_{r}.png"))
            made += 1
print("corners generated:", made)
