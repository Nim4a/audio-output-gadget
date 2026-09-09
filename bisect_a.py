# Bisect A: first half of gadget.js (config + applySettings + applySkin) only
import os

G4 = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows Sidebar', 'Gadgets', 'AudioOutput_v4.gadget')

js = r'''function dbgp(s) {
  var f = null;
  try {
    var sh = new ActiveXObject("WScript.Shell");
    var fs = new ActiveXObject("Scripting.FileSystemObject");
    f = fs.OpenTextFile(sh.ExpandEnvironmentStrings("%TEMP%") + "\\bisA.txt", 8, true, -1);
    f.WriteLine(s);
  } catch (e) { }
  try { if (f) f.Close(); } catch (e2) { }
}

var OUT = "audioswitch_out.txt";
var POLL = 2000;
var THEMES = {
  "dark":   { fill: "#6db3ff", bar: "#1c2634", txt: "#ffffff", sub: "#aebdd4" },
  "pink":   { fill: "#ff69b4", bar: "#241826", txt: "#ffffff", sub: "#d8b4cc" }
};
var SIZES = {
  small:  { w: 150, h: 80,  icon: 40, barH: 11, nameFs: 11, subFs: 9,  volFs: 10 },
  medium: { w: 210, h: 104, icon: 52, barH: 14, nameFs: 13, subFs: 10, volFs: 12 }
};
var shell, fso, EXE = "";
var devs = [], defIdx = 0, vol = -1, mute = 0;
var lastBody = null;
var dragging = false;
var theme = THEMES.dark, size = SIZES.medium, radius = 12;
var pollTimer = null;
var themeKey = "dark", sizeKey = "medium";

function init() {
  shell = new ActiveXObject("WScript.Shell");
  fso = new ActiveXObject("Scripting.FileSystemObject");
  dbgp("bisA init start System=" + (typeof System));
  EXE = shell.ExpandEnvironmentStrings("%LOCALAPPDATA%\\AudioSwitch\\AudioSwitch.exe");
  System.Gadget.settingsUI = "settings.html";
  System.Gadget.onSettingsClosed = onSettingsClosed;
  System.Gadget.Flyout.file = "flyout.html";
  applySettings();
  dbgp("bisA init end themeKey=" + themeKey);
}

function onSettingsClosed() {
  applySettings();
  lastBody = null;
  refresh(true);
}

function applySettings() {
  var t = System.Gadget.Settings.readString("theme");
  if (THEMES[t]) { theme = THEMES[t]; themeKey = t; }
  var s = System.Gadget.Settings.readString("size");
  if (SIZES[s]) { size = SIZES[s]; sizeKey = s; }
  var r = System.Gadget.Settings.readString("radius");
  if (r != "" && !isNaN(parseInt(r, 10))) radius = parseInt(r, 10);
  var p = System.Gadget.Settings.readString("poll");
  if (p != "" && !isNaN(parseInt(p, 10)) && parseInt(p, 10) >= 1 && parseInt(p, 10) <= 10)
    POLL = parseInt(p, 10) * 1000;
  applySkin();
}

function applySkin() {
  var bgName = "images/bg_" + themeKey + "_" + sizeKey + "_" + radius + ".png";
  try {
    background.src = bgName;
    background.style.width = size.w;
    background.style.height = size.h;
  } catch (e) { }
  document.body.style.width = size.w + "px";
  document.body.style.height = size.h + "px";
  speakerImg.src = "images/spk_" + themeKey + ".png";
  muteBtn.src = "images/mu_" + themeKey + ".png";
  icon.style.left = "10px";
  icon.style.top = Math.round((size.h - size.icon) / 2) + "px";
  icon.style.width = size.icon + "px";
  icon.style.height = size.icon + "px";
  volBar.style.width = "64px";
  volFill.style.background = theme.fill;
  volTxt.style.color = theme.txt;
  devName.style.color = theme.txt;
  devSub.style.color = theme.sub;
  if (vol >= 0) volFill.style.width = vol + "%";
}

function refresh(force) {
  dbgp("bisA refresh called (stub)");
}
function terminate() { }
'''

open(os.path.join(G4, 'gadget.js'), 'wb').write(('\ufeff' + js).encode('utf-8'))
print("bisect-A js written")
