# Build fresh .gadget package from clean source, replace stale zip in Downloads,
# purge gadget registration, reinstall via official /addGadget flow.
import os, zipfile, shutil, re

BASE = r"C:\Users\nima\AudioSwitchGadget\gadget"
DL   = os.path.join(os.environ["USERPROFILE"], "Downloads")
GDIR = os.path.join(os.environ["LOCALAPPDATA"], "Microsoft", "Windows Sidebar", "Gadgets")

# 0) normalize source files to BOM+CRLF (what working gadgets use)
for f in ["gadget.html","gadget.js","gadget.css","flyout.html","gadget.xml","settings.html","localization.js"]:
    p = os.path.join(BASE, f)
    if not os.path.exists(p): continue
    t = open(p, encoding="utf-8-sig").read()
    open(p, "w", encoding="utf-8-sig", newline="\r\n").write(t)
print("source normalized")

# 1) fresh package
out = os.path.join(DL, "AudioOutput.gadget")
if os.path.exists(out): os.remove(out)
z = zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED)
for root, dirs, files in os.walk(BASE):
    for f in files:
        full = os.path.join(root, f)
        z.write(full, os.path.relpath(full, BASE))
z.close()
print("packaged:", out, os.path.getsize(out), "bytes")

# 2) sync installed folder with the same clean files
G = os.path.join(GDIR, "AudioOutput.gadget")
for f in ["gadget.html","gadget.js","gadget.css","flyout.html","gadget.xml","settings.html","localization.js"]:
    p = os.path.join(BASE, f)
    if os.path.exists(p):
        shutil.copy2(p, os.path.join(G, f))
print("installed folder synced")

# 3) purge Section registration (kill zombie window)
INI = os.path.join(os.environ["LOCALAPPDATA"], "Microsoft", "Windows Sidebar", "Settings.ini")
txt = open(INI, "rb").read().decode("utf-16")
txt = re.sub(r"\[Section 28\][^\[]*", "", txt)
txt = re.sub(r"Section\d+=\"28\"\r*\n*", "", txt)
open(INI, "wb").write(txt.encode("utf-16"))
print("registration purged")
