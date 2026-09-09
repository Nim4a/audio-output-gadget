
var sh = new ActiveXObject("WScript.Shell");
var fs = new ActiveXObject("Scripting.FileSystemObject");
var f = null;
try {
  f = fs.OpenTextFile(sh.ExpandEnvironmentStrings("%TEMP%") + "\themelog.txt", 2, false, -1);
  f.WriteLine("overwrite-mode works");
} catch (e) { WScript.Echo("ERR: " + e.message); }
try { if (f) f.Close(); } catch (e2) {}
