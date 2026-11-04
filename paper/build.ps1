param(
    [ValidateSet('baseline', 'stability')]
    [string]$Document = 'baseline'
)
$ErrorActionPreference = 'Stop'
$stem = if ($Document -eq 'stability') { 'stability_and_rigidity' } else { 'abrikosov_gaussian_certificate' }
$sourcePath = Join-Path $PSScriptRoot "$stem.tex"
$buildDir = Join-Path $PSScriptRoot '.build'
$null = New-Item -ItemType Directory -Force -Path $buildDir
Push-Location $PSScriptRoot
try {
    for ($pass = 1; $pass -le 2; $pass++) {
        & pdflatex '-interaction=nonstopmode' '-halt-on-error' '-file-line-error' "-output-directory=$buildDir" $sourcePath
        if ($LASTEXITCODE -ne 0) {
            throw "LaTeX pass $pass failed. See $buildDir for the log."
        }
    }
} finally {
    Pop-Location
}
$pdfPath = Join-Path $buildDir "$stem.pdf"
Copy-Item -LiteralPath $pdfPath -Destination (Join-Path $PSScriptRoot "$stem.pdf") -Force
Write-Output "Built: $(Join-Path $PSScriptRoot "$stem.pdf")"
