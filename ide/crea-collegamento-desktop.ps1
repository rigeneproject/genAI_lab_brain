# Crea un collegamento "Lab Studio" sul Desktop e nel menu Start.
$ide = $PSScriptRoot
$exe = Join-Path $ide 'node_modules\electron\dist\electron.exe'
if (-not (Test-Path $exe)) {
    Write-Host 'Installo le dipendenze (npm install)...'
    Push-Location $ide; npm install; Pop-Location
}
$shell = New-Object -ComObject WScript.Shell
$targets = @(
    (Join-Path ([Environment]::GetFolderPath('Desktop')) 'Lab Studio.lnk'),
    (Join-Path ([Environment]::GetFolderPath('Programs')) 'Lab Studio.lnk')
)
foreach ($lnk in $targets) {
    $s = $shell.CreateShortcut($lnk)
    $s.TargetPath = $exe
    $s.Arguments = '"' + $ide + '"'
    $s.WorkingDirectory = $ide
    $s.Description = 'Lab Studio - IDE per genAI_lab_brain con LLM locali (Ollama)'
    $s.IconLocation = "$exe,0"
    $s.Save()
    Write-Host "Creato: $lnk"
}
