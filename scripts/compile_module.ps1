# ==============================================================================
#  compile_module.ps1 — Compile standalone ReOrganizer module PDFs (XeLaTeX)
#
#  Usage:
#    .\scripts\compile_module.ps1
#    .\scripts\compile_module.ps1 -Subject "PE-EC702B"
#    .\scripts\compile_module.ps1 -Module "7th SEM\...\modules\PE-EC702B_M01_Digital_Image_Fundamentals.tex"
# ==============================================================================

param(
    [string]$Subject  = "",
    [string]$Module   = "",
    [int]   $Passes   = 2,
    [switch]$KeepLogs = $false
)

$REPO_ROOT = Split-Path -Parent $PSScriptRoot
$STYLE_DIR = Join-Path $REPO_ROOT "styles"
$COMPILER  = "xelatex"

function Write-Ok   { param($m) Write-Host "  [OK]   $m" -ForegroundColor Green }
function Write-Fail { param($m) Write-Host "  [FAIL] $m" -ForegroundColor Red }
function Write-Info { param($m) Write-Host "  [..]   $m" -ForegroundColor Cyan }
function Write-Head { param($m) Write-Host "`n$m"        -ForegroundColor Yellow }

if (-not (Get-Command $COMPILER -ErrorAction SilentlyContinue)) {
    $tinyTexPath = Join-Path $env:APPDATA "TinyTeX\bin\windows"
    if (Test-Path (Join-Path $tinyTexPath "xelatex.exe")) {
        $env:PATH = "$tinyTexPath;$env:PATH"
    }
}
if (-not (Get-Command $COMPILER -ErrorAction SilentlyContinue)) {
    Write-Fail "xelatex not found on PATH."
    exit 1
}

# Make styles/ discoverable to XeLaTeX
$env:TEXINPUTS = "$STYLE_DIR;$($env:TEXINPUTS)"

if ($Module -ne "") {
    $resolved = if ([System.IO.Path]::IsPathRooted($Module)) { $Module } else { Join-Path $REPO_ROOT $Module }
    $texFiles = @(Get-Item $resolved -ErrorAction Stop)
} else {
    $texFiles = Get-ChildItem -Path $REPO_ROOT -Filter "*_M*.tex" -Recurse |
        Where-Object { $_.Directory.Name -eq "modules" } |
        Where-Object { $Subject -eq "" -or $_.Name -match $Subject } |
        Sort-Object FullName
}

if ($texFiles.Count -eq 0) {
    Write-Host "[INFO] No module .tex files found." -ForegroundColor Yellow
    exit 0
}

Write-Head "============================================================"
Write-Head "  MAKAUT ReOrganizer -- Module Compiler ($($texFiles.Count) file(s))"
Write-Head "============================================================"

$success = 0
$failed  = 0

foreach ($tex in $texFiles) {
    $dir      = $tex.DirectoryName
    $name     = $tex.BaseName
    $fullPath = $tex.FullName
    $pdfPath  = Join-Path $dir "$name.pdf"

    Write-Head "► $($tex.Name)"
    $passOk = $true

    for ($pass = 1; $pass -le $Passes; $pass++) {
        Write-Info "Pass $pass / $Passes ..."
        $tmpOut = Join-Path $dir "$name.out.tmp"
        $tmpErr = Join-Path $dir "$name.err.tmp"

        $proc = Start-Process -FilePath $COMPILER `
            -ArgumentList @("-interaction=nonstopmode", "-halt-on-error",
                            "-output-directory", "`"$dir`"", "`"$fullPath`"") `
            -WorkingDirectory $dir -Wait -PassThru -NoNewWindow `
            -RedirectStandardOutput $tmpOut `
            -RedirectStandardError  $tmpErr

        Remove-Item $tmpOut, $tmpErr -ErrorAction SilentlyContinue
        if ($proc.ExitCode -ne 0) {
            $passOk = $false
            Write-Fail "xelatex exited with code $($proc.ExitCode) on pass $pass"
            $logFile = Join-Path $dir "$name.log"
            if (Test-Path $logFile) {
                Get-Content $logFile -Tail 30 | ForEach-Object { Write-Host "    $_" -ForegroundColor DarkYellow }
            }
            break
        }
    }

    # Warn on Overfull hbox inside tables or text
    $logFile = Join-Path $dir "$name.log"
    if (Test-Path $logFile) {
        $overfull = Select-String -Path $logFile -Pattern "Overfull \\hbox"
        if ($overfull) {
            Write-Host "  [WARN] $($overfull.Count) Overfull \hbox warning(s) detected in log:" -ForegroundColor DarkYellow
            $overfull | Select-Object -First 8 | ForEach-Object { Write-Host "    $($_.Line)" -ForegroundColor DarkYellow }
        }
    }

    foreach ($ext in "*.aux","*.toc","*.out","*.synctex.gz","*.fls","*.fdb_latexmk") {
        Get-ChildItem -Path $dir -Filter $ext | Where-Object { $_.BaseName -eq $name } | Remove-Item -ErrorAction SilentlyContinue
    }
    if (-not $KeepLogs) { Remove-Item $logFile -ErrorAction SilentlyContinue }

    if ($passOk -and (Test-Path $pdfPath)) {
        $secScript = Join-Path $PSScriptRoot "pdf_secure.py"
        if ((Test-Path $secScript) -and (Test-Path (Join-Path $REPO_ROOT ".env"))) {
            $null = & python $secScript $pdfPath 2>&1
        }
        $sizeKB = [math]::Round((Get-Item $pdfPath).Length / 1KB, 1)
        Write-Ok "$name.pdf ($sizeKB KB)"
        $success++
    } else {
        $failed++
    }
}

Write-Host "`nCompiled: $success / $($texFiles.Count)   Failed: $failed`n" -ForegroundColor $(if ($failed -eq 0) { "Green" } else { "Red" })
if ($failed -gt 0) { exit 1 }
