# Crea la versione portatile per Windows di Lab Studio:
#   ide\dist\Lab-Studio-<versione>-win-x64\Lab Studio.exe
#   ide\dist\Lab-Studio-<versione>-win-x64.zip
# Usa il runtime Electron già scaricato in node_modules\electron\dist (npm install).
$ErrorActionPreference = 'Stop'
$ide = Split-Path $PSScriptRoot -Parent
$pkg = Get-Content (Join-Path $ide 'package.json') -Raw | ConvertFrom-Json
$name = "Lab-Studio-$($pkg.version)-win-x64"
$dist = Join-Path $ide 'dist'
$out = Join-Path $dist $name
$electron = Join-Path $ide 'node_modules\electron\dist'
if (-not (Test-Path (Join-Path $electron 'electron.exe'))) { throw 'Runtime Electron mancante: esegui prima "npm install" nella cartella ide.' }

if (Test-Path $out) { Remove-Item $out -Recurse -Force }
New-Item -ItemType Directory -Force $out | Out-Null
Write-Host "Copio il runtime Electron..."
Copy-Item "$electron\*" $out -Recurse
Rename-Item (Join-Path $out 'electron.exe') 'Lab Studio.exe'
Remove-Item (Join-Path $out 'resources\default_app.asar') -ErrorAction SilentlyContinue

$app = Join-Path $out 'resources\app'
New-Item -ItemType Directory -Force $app | Out-Null
Write-Host "Copio l'applicazione..."
foreach ($f in 'main.js', 'preload.js', 'package.json', 'README.md') { Copy-Item (Join-Path $ide $f) $app }
foreach ($d in 'dots', 'renderer') { Copy-Item (Join-Path $ide $d) $app -Recurse }

# Solo le dipendenze di runtime (monaco: solo la build "min").
$nm = Join-Path $app 'node_modules'
$deps = @(
    '@lydell\node-pty', '@lydell\node-pty-win32-x64',
    '@xterm\xterm', '@xterm\addon-fit', 'marked'
)
foreach ($d in $deps) {
    $src = Join-Path $ide "node_modules\$d"
    $dst = Join-Path $nm $d
    New-Item -ItemType Directory -Force (Split-Path $dst -Parent) | Out-Null
    Copy-Item $src $dst -Recurse
}
New-Item -ItemType Directory -Force (Join-Path $nm 'monaco-editor') | Out-Null
Copy-Item (Join-Path $ide 'node_modules\monaco-editor\min') (Join-Path $nm 'monaco-editor\min') -Recurse
Copy-Item (Join-Path $ide 'node_modules\monaco-editor\package.json'), (Join-Path $ide 'node_modules\monaco-editor\LICENSE') (Join-Path $nm 'monaco-editor')

$zip = "$out.zip"
if (Test-Path $zip) { Remove-Item $zip -Force }
Write-Host "Comprimo $zip ..."
Compress-Archive -Path $out -DestinationPath $zip -CompressionLevel Optimal
$size = [math]::Round((Get-Item $zip).Length / 1MB, 1)
$hash = (Get-FileHash $zip -Algorithm SHA256).Hash.ToLower()
Write-Host "Fatto: $zip ($size MB)"
Write-Host "SHA-256: $hash"
