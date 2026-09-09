
function Obj(){}
function El(id){ this.id=id; this.style=new Obj(); this.innerText=""; this.title=""; this.clientWidth=100; }
var _els = {};
function getEl(id){ if(!_els[id]) _els[id]=new El(id); return _els[id]; }
var document = { getElementById: getEl, readyState: "loading" };
document.body = new El("body");
document.onmousewheel = null;
var _cfg = {};
var System = { Gadget: { visible: true, Flyout: { show: false }, Settings: { readString: function(n){ return _cfg[n]||""; } } }, Shell: { execute: function(){} } };
var background = new El("background"); background.src = "";
var icon = getEl("icon"), speakerImg = getEl("speakerImg"), right = getEl("right");
var volBar = getEl("volBar"), volFill = getEl("volFill"), volTxt = getEl("volTxt");
var devName = getEl("devName"), devSub = getEl("devSub"), muteBtn = getEl("muteBtn"), muteX = getEl("muteX");
var event = { offsetX: 0, wheelDelta: 0 };
function setInterval(){ return 1; } function clearInterval(){}
var OUT = "audioswitch_out.txt";
var POLL = 2000;
var ACCENTS = {
  "blue":   "#6db3ff",
  "pink":   "#ff69b4",
  "magenta":"#ff4bd8",
  "purple": "#ba82ff",
  "green":  "#6edc96",
  "lime":   "#b4ff4b",
  "orange": "#ffa05a",
  "red":    "#ff6464",
  "yellow": "#ffd94b",
  "cyan":   "#4be7ff",
  "white":  "#f0f0f0",
  "gold":   "#e7c34b"
};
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
var accentKey = "";
var accent = null;   // null = use theme default

function init() {
  shell = new ActiveXObject("WScript.Shell");
  fso = new ActiveXObject("Scripting.FileSystemObject");
  EXE = shell.ExpandEnvironmentStrings("%LOCALAPPDATA%\\AudioSwitch\\AudioSwitch.exe");
  System.Gadget.settingsUI = "settings.html";
  System.Gadget.onSettingsClosed = onSettingsClosed;
  System.Gadget.Flyout.file = "flyout.html";
  applySettings();
  bindUI();
  refresh();
  startPoll();
}

function startPoll() {
  if (pollTimer !== null) clearInterval(pollTimer);
  pollTimer = setInterval("refresh()", POLL);
}

function onSettingsClosed() {
  applySettings();
  lastBody = null;
  startPoll();
  refresh(true);
}


function applySettings() {
  var t = System.Gadget.Settings.readString("theme");
  if (THEMES[t]) { theme = THEMES[t]; themeKey = t; }
  var s = System.Gadget.Settings.readString("size");
  if (SIZES[s]) { size = SIZES[s]; sizeKey = s; }
  var r = System.Gadget.Settings.readString("radius");
  if (r != "" && !isNaN(parseInt(r, 10))) radius = parseInt(r, 10);
  var a = System.Gadget.Settings.readString("accent");
  if (a && ACCENTS[a]) { accent = ACCENTS[a]; accentKey = a; }
  else { accent = null; accentKey = ""; }
  var p = System.Gadget.Settings.readString("poll");
  if (p != "" && !isNaN(parseInt(p, 10)) && parseInt(p, 10) >= 1 && parseInt(p, 10) <= 10)
    POLL = parseInt(p, 10) * 1000;
  applySkin();
}

function applySkin() {
  var fill = accent !== null ? accent : theme.fill;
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
  speakerImg.style.width = size.icon + "px";
  speakerImg.style.height = size.icon + "px";
  var rx = size.icon + 22;
  var rw = size.w - rx - 30;
  right.style.left = rx + "px";
  right.style.top = "10px";
  right.style.width = rw + "px";
  volBar.style.width = (rw - 42) + "px";
  volBar.style.height = size.barH + "px";
  volBar.style.top = Math.round((22 - size.barH) / 2) + "px";
  volBar.style.background = theme.bar;
  volFill.style.height = "100%";
  volFill.style.background = fill;
  if (vol >= 0) volFill.style.width = vol + "%";
  volTxt.style.left = (rw - 40) + "px";
  volTxt.style.top = "2px";
  volTxt.style.fontSize = size.volFs + "px";
  volTxt.style.color = theme.txt;
  volTxt.style.width = "40px";
  devName.style.fontSize = size.nameFs + "px";
  devName.style.color = theme.txt;
  devName.style.width = rw + "px";
  devSub.style.fontSize = size.subFs + "px";
  devSub.style.color = theme.sub;
  devSub.style.width = rw + "px";
  muteBtn.style.left = (size.w - 24) + "px";
  muteBtn.style.top = Math.round(size.h / 2) - 8 + "px";
}

function bindUI() {
  devName.onclick = nextDevice;
  icon.onclick = nextDevice;
  icon.ondblclick = function () {
    try { System.Shell.execute("sndvol.exe"); } catch (e) {
      try { shell.Run("sndvol.exe", 1, false); } catch (e2) { }
    }
  };
  muteBtn.onclick = function () { act("mute"); };
  volBar.onmousedown = function () { dragging = true; setVolFromEvent(); };
  volBar.onmousemove = function () { if (dragging) setVolFromEvent(); };
  document.onmouseup = function () { dragging = false; };
  document.onmousewheel = function () {
    var d = -3;
    if (event.wheelDelta >= 20) d = 3;
    var v = vol + d;
    if (v < 0) v = 0;
    if (v > 100) v = 100;
    if (v !== vol) act("vol " + v);
  };
}

function setVolFromEvent() {
  var x = event.offsetX;
  var w = volBar.clientWidth;
  if (w <= 0) return;
  var v = Math.round((x / w) * 100);
  if (v < 0) v = 0;
  if (v > 100) v = 100;
  act("vol " + v);
}

function nextDevice() {
  if (devs.length < 2) { openFlyout(); return; }
  var n = defIdx + 1;
  if (n > devs.length) n = 1;
  act("set " + n);
}

function openFlyout() {
  if (!System.Gadget.Flyout.show) System.Gadget.Flyout.show = true;
}

function act(args) {
  if (busy()) return;
  try { shell.Run('"' + EXE + '" ' + args, 0, true); } catch (e) { }
  refresh(true);
}

function busy() { return act._busy === true; }

function refresh(force) {
  if (!System.Gadget.visible) return;
  var rs = readState();
  if (!rs) {
    if (!fso.FileExists(EXE)) {
      devName.innerText = "helper missing";
      devSub.innerText = "run installer first";
    }
    return;
  }
  volFill.style.width = vol + "%";
  volTxt.innerText = vol + "%";
  if (mute === 1) {
    muteX.style.display = "block";
    muteBtn.src = "images/mux_" + themeKey + ".png";
    volTxt.innerText = "MUTE";
  } else {
    muteX.style.display = "none";
    muteBtn.src = "images/mu_" + themeKey + ".png";
  }
  var d = null;
  for (var k = 0; k < devs.length; k++) if (devs[k].i === defIdx) d = devs[k];
  if (d) {
    var nm = d.name;
    var p2 = nm.indexOf(" (");
    devName.innerText = p2 > 0 ? nm.substring(0, p2) : nm;
    devName.title = nm;
    devSub.innerText = defIdx + "/" + devs.length;
  } else {
    devName.innerText = "no device";
  }
}

function readState() {
  try {
    var p = shell.ExpandEnvironmentStrings("%TEMP%") + "\\" + OUT;
    if (!fso.FileExists(p)) return false;
    var f = fso.OpenTextFile(p, 1, false, -1);
    var body = f.ReadAll();
    f.Close();
    if (body.length && body.charCodeAt(0) === 0xFFFE) body = body.substring(1);
    if (body === lastBody) return vol >= 0;
    lastBody = body;
    devs = []; defIdx = 0; vol = -1; mute = 0;
    var lines = body.split("\n");
    for (var k = 0; k < lines.length; k++) {
      var t = lines[k].replace(/\r/g, "");
      if (t.indexOf("DEV|") === 0) {
        var a = t.indexOf("|", 4);
        devs.push({ i: parseInt(t.substring(4, a), 10), name: t.substring(a + 1) });
      } else if (t.indexOf("DEFAULT|") === 0) {
        defIdx = parseInt(t.substring(8), 10);
      } else if (t.indexOf("VOLUME|") === 0) {
        var parts = t.substring(7).split("|");
        vol = parseInt(parts[0], 10);
        mute = parseInt(parts[1], 10);
      }
    }
    return vol >= 0;
  } catch (e) {
    return false;
  }
}

function terminate() { }

document.readyState="complete";
_cfg["theme"]="pink"; _cfg["accent"]="lime"; _cfg["size"]="large"; _cfg["radius"]="18";
init();
WScript.Echo("VOL=" + vol + " fill=" + _els['volFill'].style.background + " bg=" + background.src);
onSettingsClosed();
WScript.Echo("after-close bg=" + background.src + " fill=" + _els['volFill'].style.background);
