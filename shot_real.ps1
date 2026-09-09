Add-Type -AssemblyName System.Windows.Forms,System.Drawing
$proc = Get-Process sidebar -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $proc) { "no sidebar"; exit }
$pid2 = $proc.Id
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class W2 {
  public delegate bool WinEnum(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] public static extern bool EnumWindows(WinEnum cb, IntPtr p);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  public struct RECT { public int L,T,R,B; }
}
"@
$targets = New-Object System.Collections.ArrayList
$cb = [W2+WinEnum]{ param($h,$p)
  $pp=0
  [W2]::GetWindowThreadProcessId($h,[ref]$pp) | Out-Null
  if ($pp -eq $pid2 -and [W2]::IsWindowVisible($h)) {
    $sb=New-Object System.Text.StringBuilder 256
    [W2]::GetWindowText($h,$sb,256) | Out-Null
    if ($sb.ToString() -eq 'Audio Output') {
      $r=[W2+RECT]::new()
      [W2]::GetWindowRect($h,[ref]$r) | Out-Null
      $null=$targets.Add(@{L=$r.L;T=$r.T;R=$r.R;B=$r.B})
    }
  }
  return $true
}
[W2]::EnumWindows($cb,[IntPtr]::Zero) | Out-Null
if ($targets.Count -eq 0){ "no Audio Output window"; exit }
$t=$targets[0]
$w=$t.R-$t.L; $h=$t.B-$t.T
"rect=$($t.L),$($t.T) size=${w}x${h}"
$bmp=New-Object System.Drawing.Bitmap $w,$h
$g=[System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($t.L,$t.T,0,0,$bmp.Size)
$out="C:\Users\nima\AudioSwitchGadget\gadget_real.png"
$bmp.Save($out)
"saved $out"
