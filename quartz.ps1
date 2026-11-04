param([ValidateSet('serve','build')][string]$Action = 'serve', [switch]$OpenBrowser)
$runArguments = @((Join-Path $PSScriptRoot 'tools/notes-site.mjs'), $Action)
if ($OpenBrowser) { $runArguments += '--open' }
& node @runArguments
exit $LASTEXITCODE
