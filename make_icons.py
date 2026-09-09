from PIL import Image, ImageDraw

def speaker_icon(size, color=(240,245,255,255), mute=False, waves=True):
    img = Image.new("RGBA", (size, size), (0,0,0,0))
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
        d.line([(int(s*0.06), int(s*0.06)), (int(s*0.94), int(s*0.94))], fill=(255,70,60,255), width=lw)
        d.line([(int(s*0.94), int(s*0.06)), (int(s*0.06), int(s*0.94))], fill=(255,70,60,255), width=lw)
    return img

import os
out = r"C:\Users\nima\AudioSwitchGadget\gadget\images"
os.makedirs(out, exist_ok=True)
speaker_icon(52).save(os.path.join(out, "speaker.png"))
speaker_icon(16, waves=False).save(os.path.join(out, "mute.png"))
speaker_icon(16, mute=True, waves=False).save(os.path.join(out, "mute_on.png"))
speaker_icon(48).save(os.path.join(out, "icon48.png"))
speaker_icon(128).save(os.path.join(out, "icon.png"))
print("icons regenerated:", os.listdir(out))
