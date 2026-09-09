// minimal diagnostic version
var shell, fso;
function init() {
  shell = new ActiveXObject("WScript.Shell");
  fso = new ActiveXObject("Scripting.FileSystemObject");
  var f = null;
  try {
    f = fso.OpenTextFile(shell.ExpandEnvironmentStrings("%TEMP%") + "\\minitest.txt", 8, true, -1);
    f.WriteLine("minitest OK System=" + (typeof System));
  } catch (e) { }
  try { if (f) f.Close(); } catch (e2) { }
}
function terminate() { }
