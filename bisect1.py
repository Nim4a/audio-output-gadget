# Bisect: real gadget.js content + simple VC-style HTML (no g:background, no divs)
import os

G4 = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Gadgets', 'AudioOutput_v4.gadget')
SRC = r"C:\Users\nima\AudioSwitchGadget\gadget"

js = open(os.path.join(SRC, 'gadget.js'), encoding='utf-8-sig').read()
# strip the probe lines for clean base
js = js.replace('  dbgp("refresh enter");\n', '')
# instrument readState result only
js2 = js.replace('  if (!readState()) {', '  var _rs = readState();\n  try { dbgp("readState=" + _rs + " vol=" + vol + " dev=" + defIdx + " n=" + devs.length); } catch(e) {}\n  if (!_rs) {')
# define dbgp
dbgp_def = '''
function dbgp(s) {
  var f = null;
  try {
    var sh = new ActiveXObject("WScript.Shell");
    var fs = new ActiveXObject("Scripting.FileSystemObject");
    f = fs.OpenTextFile(sh.ExpandEnvironmentStrings("%TEMP%") + "\\\\dbgp2.txt", 8, true, -1);
    f.WriteLine(s);
  } catch (e) { }
  try { if (f) f.Close(); } catch (e2) { }
}
'''
js2 = dbgp_def + js2
open(os.path.join(G4, 'gadget.js'), 'wb').write(js2.encode('utf-8-sig')) if False else open(os.path.join(G4, 'gadget.js'), 'wb').write(js2.encode('utf-8'))

html = (
    '\ufeff<html>\r\n'
    '<head>\r\n'
    '\t<title>Audio Output</title>\r\n'
    '\t<link href="gadget.css" rel="stylesheet" type="text/css" />\r\n'
    '    <script type="text/javascript" language="javascript" src="gadget.js"></script>\r\n'
    '</head>\r\n'
    '<body onload="init();" onunload="terminate()">\r\n'
    '    <div>JS-FULL TEST</div>\r\n'
    '</body>\r\n'
    '</html>\r\n'
)
open(os.path.join(G4, 'gadget.html'), 'w', encoding='utf-8-sig', newline='\r\n').write(html)
print("full js + simple html written")
