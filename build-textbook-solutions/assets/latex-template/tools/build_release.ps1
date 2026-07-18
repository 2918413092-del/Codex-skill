[CmdletBinding()]
param(
    [string]$BuildDir = "",
    [string]$OutputPdf = ""
)

$ErrorActionPreference = "Stop"
$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path

if (-not $BuildDir) {
    $BuildDir = Join-Path $projectRoot "build"
}
if (-not $OutputPdf) {
    $OutputPdf = Join-Path $projectRoot "output\pdf\textbook-solutions.pdf"
}

$BuildDir = [System.IO.Path]::GetFullPath($BuildDir)
$OutputPdf = [System.IO.Path]::GetFullPath($OutputPdf)
$latexmk = Get-Command latexmk -ErrorAction Stop
$cacheDir = Join-Path $projectRoot "build\.texlive-cache"
$previousTexmfCache = [Environment]::GetEnvironmentVariable("TEXMFCACHE", "Process")

New-Item -ItemType Directory -Force -Path $BuildDir | Out-Null
New-Item -ItemType Directory -Force -Path (Split-Path -Parent $OutputPdf) | Out-Null
New-Item -ItemType Directory -Force -Path $cacheDir | Out-Null

Push-Location $projectRoot
try {
    $env:TEXMFCACHE = "build/.texlive-cache"
    & $latexmk.Source `
        -norc `
        -gg `
        -lualatex `
        -interaction=nonstopmode `
        -halt-on-error `
        -file-line-error `
        "-outdir=$BuildDir" `
        main.tex
    if ($LASTEXITCODE -ne 0) {
        throw "LuaLaTeX release build failed with exit code $LASTEXITCODE."
    }
    Copy-Item -LiteralPath (Join-Path $BuildDir "main.pdf") `
        -Destination $OutputPdf `
        -Force
}
finally {
    if ($null -eq $previousTexmfCache) {
        Remove-Item Env:TEXMFCACHE -ErrorAction SilentlyContinue
    }
    else {
        $env:TEXMFCACHE = $previousTexmfCache
    }
    Pop-Location
}

Write-Host "Release PDF: $OutputPdf"
