$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = (Resolve-Path (Join-Path $Here "..\..")).Path
py -3 -m pytest $Here -q
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
py -3 (Join-Path $Root "scripts\check_links.py")
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
py -3 (Join-Path $Root "scripts\validate_repository.py")
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "Analysis checks complete. No SPICE simulation is performed."
