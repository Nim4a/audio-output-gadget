
var sh = new ActiveXObject("WScript.Shell");
var fs = new ActiveXObject("Scripting.FileSystemObject");
var f = null;
try {
  f = fs.OpenTextFile(sh.ExpandEnvironmentStrings("%TEMP%") + "\dbgp.txt", 8, true, -1);
  f.WriteLine("manual probe works");
} catch (e) { WScript.Echo("ERR: " + e.message); }
try { if (f) f.Close(); } catch (e2) {}
WScript.Echo("TEMP=" + sh.ExpandEnvironmentStrings("%TEMP%"));
