# Explicit FXServer launcher; no installation or firewall changes.
param(
    [Parameter(Mandatory=$true)][string]$FxServerExe,
    [Parameter(Mandatory=$true)][string]$ServerData
)
$ErrorActionPreference = 'Stop'
$exe = (Resolve-Path -LiteralPath $FxServerExe).Path
$data = (Resolve-Path -LiteralPath $ServerData).Path
if (!(Test-Path -LiteralPath $exe -PathType Leaf)) { throw 'FXServer executable missing' }
if (!(Test-Path -LiteralPath (Join-Path $data 'server.cfg') -PathType Leaf)) { throw 'server.cfg missing' }
Push-Location -LiteralPath $data
try {
    & $exe '+exec' 'server.cfg'
    $result = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $result
