
var sh = new ActiveXObject("WScript.Shell");
var fs = new ActiveXObject("Scripting.FileSystemObject");
var p = sh.ExpandEnvironmentStrings("%TEMP%");
WScript.Echo("TEMP=" + p);
var f = null;
try {
  f = fs.OpenTextFile(p + "\probe_new.txt", 2, true, -1);
  f.WriteLine("write test");
  f.Close();
  WScript.Echo("OK new file");
} catch (e) { WScript.Echo("ERR: " + e.message); }
try {
  f = fs.OpenTextFile(p + "\probe_new.txt", 8, true, -1);
  f.WriteLine("append test");
  f.Close();
  WScript.Echo("OK append");
} catch (e) { WScript.Echo("ERR-append: " + e.message); }
