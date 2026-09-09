using System;
using System.Text;
using System.Runtime.InteropServices;

public class WinEnum {
  public delegate bool EnumWindowsProc(IntPtr h, IntPtr lp);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumWindowsProc cb, IntPtr lp);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);

  static string List(uint targetPid) {
    StringBuilder sb = new StringBuilder();
    EnumWindows(delegate(IntPtr h, IntPtr lp) {
      uint pid; GetWindowThreadProcessId(h, out pid);
      if (pid == targetPid) {
        StringBuilder t = new StringBuilder(256); GetWindowText(h, t, 256);
        StringBuilder c = new StringBuilder(256); GetClassName(h, c, 256);
        RECT r; GetWindowRect(h, out r);
        sb.AppendLine(h + " vis=" + IsWindowVisible(h) + " rect=(" + r.L + "," + r.T + ")-(" + r.R + "," + r.B + ") class='" + c + "' title='" + t + "'");
      }
      return true;
    }, IntPtr.Zero);
    return sb.ToString();
  }

  static void Main(string[] a) {
    if (a.Length < 1) { Console.WriteLine("usage: WinEnum <pid>"); return; }
    Console.Write(List(uint.Parse(a[0])));
  }
}
