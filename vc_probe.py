# Write VC-style minimal probe into the trusted AudioOutput_v4 folder
import os

G4 = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Gadgets', 'AudioOutput_v4.gadget')

html = (
    b'\xef\xbb\xbf<html>\r\n'
    b'<head>\r\n'
    b'\t<title>Audio Output</title>\r\n'
    b'\t<link href="gadget.css" rel="stylesheet" type="text/css" />\r\n'
    b'    <script type="text/javascript" language="javascript" src="gadget.js"></script>\r\n'
    b'</head>\r\n'
    b'<body onload="init();" onunload="terminate()">\r\n'
    b'    <div>PROBE TEST VC-STYLE</div>\r\n'
    b'</body>\r\n'
    b'</html>\r\n'
)
open(os.path.join(G4, 'gadget.html'), 'wb').write(html)

js = (
    b'\xef\xbb\xbffunction init() {\r\n'
    b'  var sh = new ActiveXObject("WScript.Shell");\r\n'
    b'  var fs = new ActiveXObject("Scripting.FileSystemObject");\r\n'
    b'  var f = fs.OpenTextFile(sh.ExpandEnvironmentStrings("%TEMP%") + "\\\\vcstyle.txt", 8, true, -1);\r\n'
    b'  f.WriteLine("vcstyle works System=" + (typeof System) + " visible=" + System.Gadget.visible);\r\n'
    b'  f.Close();\r\n'
    b'}\r\n'
    b'function terminate() { }\r\n'
)
open(os.path.join(G4, 'gadget.js'), 'wb').write(js)
print("VC-style probe written to", G4)
