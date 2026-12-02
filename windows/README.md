# Windows deployment instructions

The earlier terminal transcript was Bash syntax pasted into Windows Command Prompt. CMD does not understand Bash comments, `set -euo pipefail`, `rm`, `unzip`, `rsync`, `grep`, or Bash line continuations. Use Windows PowerShell for the .ps1 helper, or invoke the .cmd wrapper from CMD.

## PowerShell workflow

1. Extract `portfolio_work_export.zip` to a separate folder containing `README.md`.
2. Open PowerShell (not CMD) and clone the allowed project:

```powershell
New-Item -ItemType Directory -Force "$HOME\work" | Out-Null
Set-Location "$HOME\work"
git clone https://github.com/lshariprasad/CCU_VLSI_Preparation.git
Set-Location .\CCU_VLSI_Preparation
git fetch origin
git checkout portfolio-upgrade
$env:PORTFOLIO_SOURCE = "$HOME\work\portfolio-export"
.\windows\push_to_github.ps1
```

Adjust PORTFOLIO_SOURCE to the actual extracted-folder path.

## CMD workflow

From the repository root:

```cmd
windows\push_to_github.cmd "C:\Users\SRIKR\work\portfolio-export"
```

The PowerShell helper checks that fetch and push remotes exactly equal `https://github.com/lshariprasad/CCU_VLSI_Preparation.git`, checks branch `portfolio-upgrade`, overlays files without deleting historical artifacts, commits in logical groups, rechecks the remote/branch/changed paths, then pushes only that branch. It does not merge. After the push, re-read changed files on GitHub and open a PR into `main` for review.

Do not copy Bash syntax into CMD. If using Git Bash, run the .sh helper from Git Bash only.

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](../docs/GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
