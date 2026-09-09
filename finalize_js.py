# Clean working bisect-B JS: remove dbgp probes precisely, save as final source
import os, re

G4 = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Gadgets', 'AudioOutput_v4.gadget')
SRC = r"C:\Users\nima\AudioSwitchGadget\gadget"

js = open(os.path.join(G4, 'gadget.js'), encoding='utf-8-sig').read()

# 1) remove the dbgp function block (lines from 'function dbgp' up to the blank line before 'var OUT')
i = js.find('function dbgp(s) {')
j = js.find('var OUT =')
assert i >= 0 and j > i
js = js[:i] + js[j:]

# 2) remove individual probe call lines
for line in [
    '  dbgp("B init start");\r\n',
    '  dbgp("B pre-refresh");\r\n',
    '  dbgp("B init done vol=" + vol + " n=" + devs.length);\r\n',
]:
    js = js.replace(line, '')
# also handle LF-only variants
js = re.sub(r'\s*dbgp\([^)]*\);\s*\r?\n', '\n', js)
# remove any leftover bare dbgp statement fragments
js = re.sub(r'\n\s*dbgp\([^\n]*\);\r?\n', '\n', js)

# 3) restore plain readState call in refresh
js = js.replace(
    '  var rs = readState();\r\n  dbgp("B refresh rs=" + rs + " vol=" + vol + " dev=" + defIdx + " n=" + devs.length);\r\n  if (!rs) {',
    '  if (!readState()) {')

assert 'dbgp' not in js, "probe still present: " + js[js.find('dbgp')-50:js.find('dbgp')+50]

# write to source + deployed folder (both, keeping them in sync)
for p in [os.path.join(SRC, 'gadget.js'), os.path.join(G4, 'gadget.js')]:
    open(p, 'wb').write(js.encode('utf-8-sig'))

print("clean final js written, size:", len(js))
