$ErrorActionPreference = 'Stop'
$notesRoot = $PSScriptRoot
$buildPath = Join-Path $notesRoot 'build'
New-Item -ItemType Directory -Path $buildPath -Force | Out-Null
Push-Location $notesRoot
try {
    $mainText = [IO.File]::ReadAllText((Join-Path $notesRoot 'main.tex'))
    $singleFile = [regex]::Replace($mainText, '\\input\{([^}]+)\}', [System.Text.RegularExpressions.MatchEvaluator]{
        param($match)
        $includedPath = Join-Path $notesRoot ($match.Groups[1].Value + '.tex')
        $includedText = [IO.File]::ReadAllText($includedPath)
        return "% BEGIN included source: $($match.Groups[1].Value)`n$includedText`n% END included source`n"
    })
    [IO.File]::WriteAllText((Join-Path $notesRoot 'gl_lattice_notes_en.tex'), $singleFile, [Text.UTF8Encoding]::new($false))
    for ($pass = 1; $pass -le 3; $pass++) {
        $passLog = Join-Path $buildPath "compile-pass-$pass.txt"
        & xelatex -disable-installer -interaction=nonstopmode -halt-on-error -file-line-error -jobname=main -output-directory=build gl_lattice_notes_en.tex *> $passLog
        if ($LASTEXITCODE -ne 0) {
            Get-Content -LiteralPath $passLog -Tail 65
            throw "XeLaTeX pass $pass failed; see $passLog"
        }
    }
    Copy-Item -LiteralPath (Join-Path $buildPath 'main.pdf') -Destination (Join-Path $notesRoot 'gl_lattice_notes_en.pdf') -Force
    Write-Output (Join-Path $notesRoot 'gl_lattice_notes_en.pdf')
} finally {
    Pop-Location
}
