<#
.SYNOPSIS
    SL5 Aura Service Uninstaller for Windows
#>

param(
    [switch]$Purge = $false,
    [switch]$Yes = $false
)

# setup/uninstall.ps1

$ErrorActionPreference = "Stop"

$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$PythonScript = Join-Path $ProjectRoot "scripts\py\uninstall.py"

$PythonExe = $null
if (Test-Path $PythonScript) {
    $Candidates = @()
    $VenvPython = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
    if (Test-Path $VenvPython) { $Candidates += $VenvPython }
    $SysPython = Get-Command python -ErrorAction SilentlyContinue
    if ($SysPython) { $Candidates += $SysPython.Source }

    foreach ($Candidate in $Candidates) {
        try {
            & $Candidate -c "import math, subprocess, tarfile, pathlib" *> $null
            if ($LASTEXITCODE -eq 0) {
                $PythonExe = $Candidate
                break
            }
        } catch {
            # Continue to next candidate or fallback
        }
    }
}

$Arguments = @()
if ($Purge) { $Arguments += "--purge" }
if ($Yes) { $Arguments += "--yes" }

if ($PythonExe) {
    & $PythonExe $PythonScript @Arguments
    exit $LASTEXITCODE
}

Write-Warning "Python is missing or broken (or uninstall.py not found). Using PowerShell fallback uninstaller."

if (-not $Yes) {
    $Confirm = (Read-Host "Are you sure you want to uninstall SL5 Aura? (y/N)").Trim().ToLower()
    if ($Confirm -notin @("y", "yes")) {
        Write-Host "[INFO] Uninstallation cancelled by user."
        exit 0
    }
}

$KeepMaps = $true
if ($Purge) {
    $KeepMaps = $false
} elseif (-not $Yes) {
    $AnsMaps = (Read-Host "Keep custom maps and user configurations in 'config/maps/'? (Y/n)").Trim().ToLower()
    if ($AnsMaps -in @("n", "no")) { $KeepMaps = $false }
}

Write-Host "[INFO] Stopping running Aura processes..."
Stop-Process -Name "aura_engine" -Force -ErrorAction SilentlyContinue

Write-Host "[INFO] Removing autostart configurations..."
if ($env:APPDATA) {
    $BatFile = Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs\Startup\aura_engine.bat"
    if (Test-Path $BatFile) {
        Remove-Item -Path $BatFile -Force -ErrorAction SilentlyContinue
    }
}

$MapsDir = Join-Path $ProjectRoot "config\maps"
if (-not $KeepMaps -and (Test-Path $MapsDir)) {
    $Timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
    $BackupPath = Join-Path $env:USERPROFILE "sl5_aura_maps_backup_$Timestamp.zip"
    try {
        Compress-Archive -Path $MapsDir -DestinationPath $BackupPath -Force
        Write-Host "[OK] Backup of custom maps created at: $BackupPath"
    } catch {
        Write-Warning "Failed to create maps backup: $_"
    }
}

Write-Host "[INFO] Removing application files and virtual environments..."
$ParentName = Split-Path (Split-Path $ProjectRoot -Parent) -Leaf
$RepoName = Split-Path $ProjectRoot -Leaf
if ($Purge -and $ParentName -eq "opt" -and $RepoName -eq "sl5-aura-service") {
    Set-Location $env:TEMP
    Remove-Item -Path $ProjectRoot -Recurse -Force -ErrorAction SilentlyContinue
} else {
    foreach ($Target in @(".venv", ".tmp", "__pycache__", "aura_engine.log")) {
        $TargetPath = Join-Path $ProjectRoot $Target
        if (Test-Path $TargetPath) {
            Remove-Item -Path $TargetPath -Recurse -Force -ErrorAction SilentlyContinue
        }
    }
    if (-not $KeepMaps -and (Test-Path $MapsDir)) {
        Remove-Item -Path $MapsDir -Recurse -Force -ErrorAction SilentlyContinue
    }
}

Write-Host "[OK] SL5 Aura has been successfully uninstalled."
