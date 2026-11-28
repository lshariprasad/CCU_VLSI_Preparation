#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
python -m unittest discover -s "$HERE" -p 'test_*.py' -v
python "$ROOT/scripts/check_links.py"
python "$ROOT/scripts/validate_repository.py"
echo "Analysis checks complete. No SPICE simulation is performed."
