Stop-Process -Name sidebar -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2
Start-Process "$env:SystemRoot\System32\sidebar.exe"
Start-Sleep -Seconds 4
$p = Get-Process sidebar -ErrorAction SilentlyContinue | Select-Object -First 1
if ($p) { "sidebar running pid=$($p.Id)" } else { "sidebar FAILED to start" }
