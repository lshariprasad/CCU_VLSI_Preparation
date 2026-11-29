param(
    [string]$BundleRoot = (Split-Path -Parent $PSScriptRoot)
)
$ErrorActionPreference = "Stop"
$RepoRoot = (Get-Location).Path
$Branch = (git branch --show-current).Trim()
if ($LASTEXITCODE -ne 0) { throw "Run this script inside a Git clone." }
if ($Branch -ne "main") { throw "Expected current branch 'main'; found '$Branch'." }
if ((git status --porcelain).Trim()) { throw "Working tree is dirty. Commit or stash changes first." }
$Remote = (git remote get-url origin).Trim()
if ($Remote -notmatch "github.com[:/]lshariprasad/CCU_VLSI_Preparation(?:\.git)?$") {
    throw "Origin does not match lshariprasad/CCU_VLSI_Preparation."
}
$Upgrade = "portfolio-polish-2"
if (git branch --list $Upgrade) { throw "Local branch $Upgrade already exists; inspect it manually." }
git switch -c $Upgrade
if ($LASTEXITCODE -ne 0) { throw "Could not create branch." }
$Manifest = Join-Path $BundleRoot "upgrade-files.txt"
if (-not (Test-Path $Manifest)) { throw "Bundle manifest is missing: $Manifest" }
$Files = Get-Content $Manifest | Where-Object { $_ -and -not $_.StartsWith("#") }
foreach ($Relative in $Files) {
    $Source = Join-Path $BundleRoot $Relative
    if (-not (Test-Path -LiteralPath $Source)) { throw "Missing bundle file: $Relative" }
    $Destination = Join-Path $RepoRoot $Relative
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $Destination) | Out-Null
    Copy-Item -LiteralPath $Source -Destination $Destination -Force
}
git add --pathspec-from-file $Manifest
if ($LASTEXITCODE -ne 0) { throw "Unable to stage bundle files." }
git commit -m "docs: apply research portfolio documentation"
if ($LASTEXITCODE -ne 0) { throw "Commit failed." }
Write-Host "Bundle copied and committed locally. No push was performed."
Write-Host "Review the diff and tests, then push explicitly with: git push -u origin $Upgrade"
