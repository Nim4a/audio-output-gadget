# Remove ALL debug probes from gadget.js (they broke syntax with bad backslash escapes)
# and write the FINAL clean version.
import os, re

G4 = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Gadgets', 'AudioOutput_v4.gadget')
SRC = r"C:\Users\nima\AudioSwitchGadget\gadget"

js = open(os.path.join(G4, 'gadget.js'), encoding='utf-8-sig').read()

# 1) remove init-entry probe block (from 'try { var _p' through the closing before 'shell =')
i = js.find('  try { var _p = new ActiveXObject("Scripting.FileSystemObject");')
j = js.find('  shell = new ActiveXObject("WScript.Shell");')
if i >= 0 and j > i:
    js = js[:i] + js[j:]

# 2) remove themelog function block
i = js.find('function themelog(s) {')
if i >= 0:
    j = js.find('function applySettings() {')
    js = js[:i] + js[j:]

# 3) remove the themelog call line inside applySettings
js = re.sub(r'\s*themelog\([^\n]*\);\s*\r?\n', '\n', js)

# verify: no probe remnants, no single-backslash paths
assert 'themelog' not in js and 'initlog' not in js and 'dbgp' not in js
bad = re.findall(r'"[^"n]*\\[a-zA-Z]', js)
print("suspicious escapes:", bad[:5])

# write clean version to source AND deployed
for p in [os.path.join(SRC, 'gadget.js'), os.path.join(G4, 'gadget.js')]:
    open(p, 'wb').write(js.encode('utf-8-sig'))
print("clean js written, size:", len(js))
