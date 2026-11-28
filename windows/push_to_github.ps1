# Windows PowerShell 5.1+. Invoke from the root of a clone of CCU_VLSI_Preparation.
# Additive copy only; never removes historical repository files.
$ErrorActionPreference = 'Stop'
$Repo = 'lshariprasad/CCU_VLSI_Preparation'
$Remote = 'https://github.com/lshariprasad/CCU_VLSI_Preparation.git'
$Branch = 'portfolio-upgrade'
function StopNow([string]$Message) { Write-Host "STOP: $Message" -ForegroundColor Red; exit 1 }
function Git([string[]]$GitArgs) { & git @GitArgs; if ($LASTEXITCODE -ne 0) { StopNow "git $($GitArgs -join ' ') failed ($LASTEXITCODE)" } }
$Root = (Get-Location).Path
if (!(Test-Path (Join-Path $Root '.git'))) { StopNow 'Run from the root of your cloned repository.' }
$Fetch = (& git remote get-url origin).Trim(); $Push = (& git remote get-url --push origin).Trim()
if ($Fetch -ne $Remote -or $Push -ne $Remote) { StopNow "Wrong remote. Expected $Remote; found fetch=$Fetch push=$Push" }
if ([string]::IsNullOrWhiteSpace($env:PORTFOLIO_SOURCE)) { StopNow 'Set PORTFOLIO_SOURCE to extracted ZIP folder.' }
if (!(Test-Path $env:PORTFOLIO_SOURCE)) { StopNow 'PORTFOLIO_SOURCE folder was not found.' }
$Source = (Resolve-Path $env:PORTFOLIO_SOURCE).Path
if (!(Test-Path (Join-Path $Source 'README.md'))) { StopNow 'PORTFOLIO_SOURCE must contain README.md.' }
Git @('fetch','origin')
Git @('checkout',$Branch)
Git @('pull','--ff-only','origin',$Branch)
# Additive copy. Never use /MIR or /PURGE.
& robocopy $Source $Root /E /R:2 /W:2 /XD .git
if ($LASTEXITCODE -ge 8) { StopNow "robocopy failed ($LASTEXITCODE)" }
function CommitGroup([string[]]$Paths,[string]$Message) {
  $Have = @($Paths | Where-Object { Test-Path (Join-Path $Root $_) })
  if ($Have.Count -eq 0) { return }
  & git add -- $Have
  if ($LASTEXITCODE -ne 0) { StopNow "git add failed: $($Have -join ', ')" }
  & git diff --cached --quiet
  if ($LASTEXITCODE -eq 1) { Git @('commit','-m',$Message) }
  elseif ($LASTEXITCODE -gt 1) { StopNow 'git diff --cached failed.' }
}
CommitGroup @('02_SRAM_SNM/Experiment 2A DC Analysis of CMOS Inverter Voltage Transfer Characteristics (VTC) Using LTspice','02_SRAM_SNM/Experiment 2B — SRAM Butterfly Curve Generation','02_SRAM_SNM/Experiment 2C - Actual SRAM Butterfly Curve','02_SRAM_SNM/Experiment 2D Hold Static Noise Margin (SNM) Analysis of a 6T SRAM Cell Using LTspice','02_SRAM_SNM/Experiment 2E — Read Static Noise Margin (RSNM) Analysis of a 6T SRAM Cell Using LTspice','04_Research_Documentation') 'docs(02_SRAM_SNM): clarify experiment scope and validation audit'
CommitGroup @('02_SRAM_SNM/HSNM','02_SRAM_SNM/RSNM','02_SRAM_SNM/WSNM') 'feat(02_SRAM_SNM): add HSNM RSNM and WSNM testbench scaffolds'
CommitGroup @('02_SRAM_SNM/Analysis_Scripts') 'feat(02_SRAM_SNM): add VTC parsing and SNM analysis tools'
CommitGroup @('02_SRAM_SNM/Circuit_Design','02_SRAM_SNM/Butterfly_Curves') 'docs(02_SRAM_SNM): add conceptual circuit and figure assets'
CommitGroup @('01_6T_SRAM') 'docs(01_6T_SRAM): qualify transient observations and add guides'
CommitGroup @('03_SRAM_Optimization','05_References','LICENSE','CITATION.cff','.gitignore') 'docs: add project metadata and verified references'
CommitGroup @('README.md','02_SRAM_SNM/README.md') 'docs: update SRAM project overview and experiment guides'
CommitGroup @('06_Project_Reports') 'docs(reports): add SRAM reports and source documents'
CommitGroup @('docs','scripts','windows','Makefile') 'chore: add diagrams, checks and Windows deployment helpers'
# Mandatory pre-push guard.
$Fetch = (& git remote get-url origin).Trim(); $Push = (& git remote get-url --push origin).Trim()
$Current = (& git branch --show-current).Trim()
if ($Fetch -ne $Remote -or $Push -ne $Remote -or $Current -ne $Branch) { StopNow 'Final repository/branch guard failed; no push.' }
$Dirty = @(& git status --porcelain)
if ($Dirty.Count -gt 0) { StopNow "Uncommitted paths remain: $($Dirty -join '; ')" }
$Paths = @(& git diff --name-only origin/main...HEAD)
foreach ($p in $Paths) { if ([System.IO.Path]::IsPathRooted($p) -or $p -match '(^|[\\/])\.\.([\\/]|$)') { StopNow "Unsafe changed path: $p" } }
Write-Host "PUSH TARGET VERIFIED: $Repo / $Branch" -ForegroundColor Green
Git @('push','origin',$Branch)
Write-Host 'Push completed. Re-read files from GitHub, then open a PR into main for review.' -ForegroundColor Green
Write-Host 'PR command: gh pr create --base main --head portfolio-upgrade --title "SRAM portfolio upgrade" --body "Adds audit, testbenches, scripts, docs and reports; new SPICE results are NOT YET RUN."'
