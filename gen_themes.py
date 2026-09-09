# Full theme generation: 10 bg colors x 3 sizes x 4 radii + accent-colored icons
from PIL import Image, ImageDraw
import os

OUT = r"C:\Users\nima\AudioSwitchGadget\gadget\images"
os.makedirs(OUT, exist_ok=True)

THEMES = {
    # key: (bg, border, bg_alpha, accent)
    "dark":   {"bg": (20, 29, 43),     "border": (46, 65, 94),     "alpha": 255, "accent": (109, 179, 255)},
    "black":  {"bg": (16, 16, 18),      "border": (58, 58, 66),     "alpha": 255, "accent": (143, 212, 143)},
    "blue":   {"bg": (12, 35, 64),      "border": (38, 80, 140),    "alpha": 255, "accent": (87, 182, 255)},
    "light":  {"bg": (233, 237, 242),   "border": (184, 196, 212),  "alpha": 255, "accent": (47, 111, 208)},
    "glass":  {"bg": (28, 41, 64),      "border": (140, 170, 210),  "alpha": 130, "accent": (121, 196, 255)},
    "pink":   {"bg": (46, 16, 34),      "border": (120, 40, 80),    "alpha": 255, "accent": (255, 105, 180)},
    "purple": {"bg": (34, 18, 52),      "border": (90, 50, 140),    "alpha": 255, "accent": (186, 130, 255)},
    "green":  {"bg": (14, 38, 24),      "border": (40, 100, 60),    "alpha": 255, "accent": (110, 220, 150)},
    "orange": {"bg": (48, 26, 12),      "border": (140, 70, 30),    "alpha": 255, "accent": (255, 160, 90)},
    "red":    {"bg": (48, 14, 14),      "border": (140, 40, 40),    "alpha": 255, "accent": (255, 100, 100)},
}
SIZES = {"small": (150, 80), "medium": (210, 104), "large": (260, 128)}
RADII = [0, 6, 12, 18]

def hexrgb(c): return "#%02x%02x%02x" % c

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
print("bg images:", count)

# accent-colored speaker + mute icons (52px speaker, 16px mutes) per theme
def speaker_icon(size, color, mute=False, waves=True):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    s = size
    bx0 = int(s*0.06); bx1 = int(s*0.28)
    cy0 = int(s*0.36); cy1 = int(s*0.64)
    d.rectangle([bx0, cy0, bx1, cy1], fill=color)
    mx = int(s*0.58)
    d.polygon([(bx1, cy0), (mx, int(s*0.10)), (mx, int(s*0.90)), (bx1, cy1)], fill=color)
    if waves:
        w = max(2, int(s*0.055))
        d.arc([int(s*0.56), int(s*0.16), int(s*0.92), int(s*0.84)], start=-58, end=58, fill=color, width=w)
        d.arc([int(s*0.66), int(s*0.28), int(s*1.00), int(s*0.72)], start=-52, end=52, fill=color, width=w)
    if mute:
        lw = max(2, int(s*0.10))
        d.line([(int(s*0.06), int(s*0.06)), (int(s*0.94), int(s*0.94))], fill=(255, 70, 60, 255), width=lw)
        d.line([(int(s*0.94), int(s*0.06)), (int(s*0.06), int(s*0.94))], fill=(255, 70, 60, 255), width=lw)
    return img

icons = 0
for tk, t in THEMES.items():
    acc = t["accent"] + (255,)
    speaker_icon(52, acc).save(os.path.join(OUT, "spk_%s.png" % tk))
    speaker_icon(16, acc, waves=False).save(os.path.join(OUT, "mu_%s.png" % tk))
    speaker_icon(16, acc, mute=True, waves=False).save(os.path.join(OUT, "mux_%s.png" % tk))
    icons += 3
print("accent icons:", icons)

# print JS theme table for pasting
print("\n// --- paste into gadget.js THEMES ---")
for tk, t in THEMES.items():
    print('%s:  { bg: "%s", border: "%s", fill: "%s", bar: "%s", txt: "%s", sub: "%s" },' % (
        '"%s"' % tk, hexrgb(t["bg"]), hexrgb(t["border"]), hexrgb(t["accent"]),
        "#222222" if tk == "light" else "#1c2634",
        "#1c2b3a" if tk == "light" else "#ffffff",
        "#5a6b80" if tk == "light" else "#aebdd4"))
