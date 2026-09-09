# regenerate backgrounds WITH alpha for glass + proper rounded corners with real transparency
from PIL import Image, ImageDraw
import os

OUT = r"C:\Users\nima\AudioSwitchGadget\gadget\images"
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "dark":  {"bg": (20, 29, 43),     "border": (46, 65, 94),    "alpha": 255},
    "black": {"bg": (16, 16, 18),     "border": (58, 58, 66),   "alpha": 255},
    "blue":  {"bg": (12, 35, 64),     "border": (38, 80, 140),  "alpha": 255},
    "light": {"bg": (233, 237, 242),  "border": (184, 196, 212),"alpha": 255},
    "glass": {"bg": (28, 41, 64),     "border": (140, 170, 210), "alpha": 130},
}
SIZES = {"small": (150, 80), "medium": (210, 104), "large": (260, 128)}
RADII = [0, 6, 12, 18]

count = 0
for tk, t in THEMES.items():
    for sk, (w, h) in SIZES.items():
        for r in RADII:
            img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            d = ImageDraw.Draw(img)
            fill = t["bg"] + (t["alpha"],)
            b = t["border"] + (235,)
            if r > 0:
                d.rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=b)
                d.rounded_rectangle([1, 1, w - 2, h - 2], radius=max(r - 1, 1), fill=fill)
            else:
                d.rectangle([0, 0, w - 1, h - 1], fill=b)
                d.rectangle([1, 1, w - 2, h - 2], fill=fill)
            img.save(os.path.join(OUT, "bg_%s_%s_%d.png" % (tk, sk, r)))
            count += 1
print("regenerated", count)
