# ==============================================================================
#  build_book.ps1 — Assemble Subject Front Matter + Modules into Question Bank Book
#
#  Usage:
#    .\scripts\build_book.ps1 -Subject "PE-EC702B"
#    .\scripts\build_book.ps1 -Subject "PE-EC702B" -Preview   # Book Cover + Front Matter + available modules
# ==============================================================================

param(
    [string]$Subject     = "",
    [switch]$Preview     = $false,
    [switch]$KeepLogs    = $false,
    [switch]$SkipCompile = $false
)

$REPO_ROOT = Split-Path -Parent $PSScriptRoot
$STYLE_DIR = Join-Path $REPO_ROOT "styles"
$COMPILER  = "xelatex"
$PASSES    = 3

function Write-Ok   { param($m) Write-Host "  [OK]   $m" -ForegroundColor Green }
function Write-Fail { param($m) Write-Host "  [FAIL] $m" -ForegroundColor Red }
function Write-Info { param($m) Write-Host "  [..]   $m" -ForegroundColor Cyan }
function Write-Head { param($m) Write-Host "`n$m"        -ForegroundColor Yellow }

if (-not $SkipCompile -and -not (Get-Command $COMPILER -ErrorAction SilentlyContinue)) {
    $tinyTexPath = Join-Path $env:APPDATA "TinyTeX\bin\windows"
    if (Test-Path (Join-Path $tinyTexPath "xelatex.exe")) {
        $env:PATH = "$tinyTexPath;$env:PATH"
    }
}

$env:TEXINPUTS = "$STYLE_DIR;$($env:TEXINPUTS)"

$subjectDirs = Get-ChildItem -Path $REPO_ROOT -Directory -Recurse |
    Where-Object { $_.Name -match '^\d+\.\s+[A-Z0-9-]+\s+-' } |
    Where-Object { $Subject -eq "" -or $_.Name -match $Subject } |
    Sort-Object FullName

if ($subjectDirs.Count -eq 0) {
    Write-Host "[INFO] No matching subject folders found." -ForegroundColor Yellow
    exit 0
}

foreach ($sdir in $subjectDirs) {
    $folderName = $sdir.Name
    # Parse "<NN>. <CODE> - <Subject Name>"
    if ($folderName -match '^\d+\.\s+([A-Z0-9-]+)\s+-\s+(.+)$') {
        $code = $Matches[1].Trim()
        $subjName = $Matches[2].Trim()
    } else {
        continue
    }
    $safeName = ($subjName -replace '&', 'and' -replace '[^\w\s]', '' -replace '\s+', '_').Trim('_')
    $modDir   = Join-Path $sdir.FullName "modules"
    $fmDir    = Join-Path $sdir.FullName "front_back_page"
    if (-not (Test-Path $fmDir)) { $fmDir = Join-Path $sdir.FullName "front_matter" }

    $modules = Get-ChildItem -Path $modDir -Filter "${code}_M*.tex" -ErrorAction SilentlyContinue |
        Sort-Object { [int]($_.BaseName -replace '.*_M(\d+)_.*','$1') }
    if ($modules.Count -eq 0) { continue }

    $fmFile = Get-ChildItem -Path $fmDir -Filter "${code}_Front_Matter.tex" -ErrorAction SilentlyContinue | Select-Object -First 1
    $bmFile = Get-ChildItem -Path $fmDir -Filter "${code}_Back_Matter.tex" -ErrorAction SilentlyContinue | Select-Object -First 1

    $suffix  = if ($Preview) { "_ReOrganizer_Preview" } else { "_ReOrganizer" }
    $bookTex = Join-Path $sdir.FullName "${code}_${safeName}${suffix}_Book.tex"
    $bookPdf = Join-Path $sdir.FullName "${safeName}_${code}${suffix}.pdf"

    Write-Head "► Building Book: $code — $subjName ($($modules.Count) module(s))"

    # Collect graphicspaths across all module asset subfolders
    $assetDirs = Get-ChildItem -Path (Join-Path $sdir.FullName "assets") -Directory -ErrorAction SilentlyContinue
    $gpaths = ($assetDirs | ForEach-Object { "{assets/$($_.Name)/}" }) -join ""

    $sb = [System.Text.StringBuilder]::new()
    [void]$sb.AppendLine("\documentclass[11pt,a4paper]{article}")
    [void]$sb.AppendLine("\usepackage{makaut_reorganizer}")
    [void]$sb.AppendLine("\graphicspath{$gpaths}")
    [void]$sb.AppendLine("\SetupBookHeaders{$code}{$subjName}{MAKAUT ReOrganizer (2022--26)}")
    [void]$sb.AppendLine("\hypersetup{pdfauthor={Biraj Sarkar (CGEC)}, pdftitle={$code --- $subjName | MAKAUT ReOrganizer}}")
    [void]$sb.AppendLine("\begin{document}")

    if ($fmFile) {
        [void]$sb.AppendLine((Get-Content $fmFile.FullName -Raw -Encoding UTF8))
    }

    # Master Table of Contents
    [void]$sb.AppendLine("\tableofcontents")
    [void]$sb.AppendLine("\clearpage")
    [void]$sb.AppendLine("\pagenumbering{arabic}")
    [void]$sb.AppendLine("\setcounter{page}{1}")

    foreach ($mf in $modules) {
        $raw = Get-Content $mf.FullName -Raw -Encoding UTF8
        # Extract between \begin{document} and \end{document}
        $body = ($raw -replace '(?s)^.*?\\begin\{document\}', '') -replace '(?s)\\end\{document\}.*$', ''
        # Strip standalone header block
        $body = $body -replace '(?s)%BOOK_STRIP_START.*?%BOOK_STRIP_END', ''
        $mNum = ($mf.BaseName -replace '.*_M(\d+)_.*','$1') -as [int]
        [void]$sb.AppendLine("\SetupBookHeaders{$code}{$subjName}{Module $mNum}")
        [void]$sb.AppendLine($body.Trim())
        [void]$sb.AppendLine("\clearpage")
    }

    if ($bmFile) {
        [void]$sb.AppendLine("\SetupBookHeaders{$code}{$subjName}{Study Ecosystem}")
        [void]$sb.AppendLine((Get-Content $bmFile.FullName -Raw -Encoding UTF8))
    }

    [void]$sb.AppendLine("\end{document}")
    [System.IO.File]::WriteAllText($bookTex, $sb.ToString(), [System.Text.UTF8Encoding]::new($false))
    Write-Info "Generated: $(Split-Path -Leaf $bookTex)"

    if ($SkipCompile) { continue }

    $jobName = [System.IO.Path]::GetFileNameWithoutExtension($bookPdf)
    $ok = $true
    for ($pass = 1; $pass -le $PASSES; $pass++) {
        Write-Info "Pass $pass / $PASSES ..."
        $proc = Start-Process -FilePath $COMPILER `
            -ArgumentList @("-interaction=nonstopmode", "-halt-on-error",
                            "-jobname=$jobName",
                            "-output-directory", "`"$($sdir.FullName)`"", "`"$bookTex`"") `
            -WorkingDirectory $sdir.FullName -Wait -PassThru -NoNewWindow
        if ($proc.ExitCode -ne 0) {
            $ok = $false
            Write-Fail "Book compilation failed on pass $pass"
            break
        }
    }

    $logFile = Join-Path $sdir.FullName "$jobName.log"
    if (Test-Path $logFile) {
        $overfull = Select-String -Path $logFile -Pattern "Overfull \\hbox"
        if ($overfull) {
            Write-Host "  [WARN] $($overfull.Count) Overfull \hbox warning(s) in book log:" -ForegroundColor DarkYellow
            $overfull | Select-Object -First 8 | ForEach-Object { Write-Host "    $($_.Line)" -ForegroundColor DarkYellow }
        }
    }

    foreach ($ext in "*.aux","*.toc","*.out","*.synctex.gz","*.fls","*.fdb_latexmk") {
        Get-ChildItem -Path $sdir.FullName -Filter $ext | Where-Object { $_.BaseName -eq $jobName } | Remove-Item -ErrorAction SilentlyContinue
    }
    if (-not $KeepLogs) { Remove-Item $logFile -ErrorAction SilentlyContinue }

    if ($ok -and (Test-Path $bookPdf)) {
        $secScript = Join-Path $PSScriptRoot "pdf_secure.py"
        if ((Test-Path $secScript) -and (Test-Path (Join-Path $REPO_ROOT ".env"))) {
            $null = & python $secScript $bookPdf 2>&1
        }
        $sizeKB = [math]::Round((Get-Item $bookPdf).Length / 1KB, 1)
        Write-Ok "$(Split-Path -Leaf $bookPdf) ($sizeKB KB)"
    } else {
        exit 1
    }
}
