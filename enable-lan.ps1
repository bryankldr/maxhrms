# enable-lan.ps1 - patch .env ALLOWED_HOSTS with real LAN addresses + firewall rule.
# Production security gate rejects "*"; we enumerate localhost + LAN IPv4s
# + hostname so other PCs/phones can reach http://<IP>:<port>.
# Port: -Port arg, else PORT= in .env, else 8000 (native) / caller default.
param([int]$Port = 0)
$ErrorActionPreference = "SilentlyContinue"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
# Locate .env: bundle layout (app\.env) or repo root (.env)
$envPath = $null
foreach ($cand in @((Join-Path $root "app\.env"), (Join-Path $root ".env"))) {
    if (Test-Path $cand) { $envPath = $cand; break }
}
if (-not $envPath) { Write-Output "  [--] .env tidak ditemukan"; exit 0 }

# Resolve port: arg > .env PORT= > 8000
if ($Port -le 0) {
    $m = Select-String -Path $envPath -Pattern '^PORT=(\d+)' | Select-Object -First 1
    if ($m) { $Port = [int]$m.Matches[0].Groups[1].Value } else { $Port = 8000 }
}

$hosts = New-Object System.Collections.Generic.List[string]
$hosts.Add("localhost"); $hosts.Add("127.0.0.1")
try {
    $udp = New-Object System.Net.Sockets.UdpClient
    $udp.Connect("8.8.8.8", 80)
    $ip = $udp.Client.LocalEndPoint.Address.ToString()
    $udp.Close()
    if ($ip -and -not $ip.StartsWith("127.") -and $ip -ne "0.0.0.0") { $hosts.Add($ip) }
} catch {}
Get-NetIPAddress -AddressFamily IPv4 -ErrorAction SilentlyContinue |
    Where-Object { $_.IPAddress -notmatch '^(127\.|169\.254\.|0\.0\.0\.0$)' } |
    ForEach-Object { if (-not $hosts.Contains($_.IPAddress)) { $hosts.Add($_.IPAddress) } }
$hn = $env:COMPUTERNAME
if ($hn -and -not $hosts.Contains($hn)) { $hosts.Add($hn) }
if (-not $hosts.Contains(".trycloudflare.com")) { $hosts.Add(".trycloudflare.com") }

$allowed = $hosts -join ","
$content = Get-Content $envPath -Raw
$changed = $false
if ($content -match "ALLOWED_HOSTS=[^\r\n]+") {
    $new = $content -replace "ALLOWED_HOSTS=[^\r\n]+", "ALLOWED_HOSTS=$allowed"
    if ($new -ne $content) { Set-Content $envPath $new -NoNewline; $changed = $true }
}
Write-Output ("  [OK] ALLOWED_HOSTS = " + $allowed)
if ($changed) { Write-Output "  [i] Restart app agar berlaku." }

# Firewall rule for the port (needs admin; silent-fail if not elevated)
$rule = "MAX-HRMS-$Port"
netsh advfirewall firewall delete rule name="$rule" 2>$null | Out-Null
netsh advfirewall firewall add rule name="$rule" dir=in action=allow protocol=TCP localport=$Port 2>$null | Out-Null
Write-Output ""
Write-Output "  Akses dari perangkat lain di jaringan yang sama:"
Get-NetIPAddress -AddressFamily IPv4 -ErrorAction SilentlyContinue |
    Where-Object { $_.IPAddress -notmatch '^(127\.|169\.254\.|0\.0\.0\.0$)' } |
    ForEach-Object { Write-Output ("    http://" + $_.IPAddress + ":" + $Port) }
Write-Output ""
if ($LASTEXITCODE -eq 0) { Write-Output "  [OK] Firewall rule '$rule' dibuat." }
else { Write-Output "  [--] Firewall butuh Administrator - jalankan enable-lan.bat sebagai admin." }
