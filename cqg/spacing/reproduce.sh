#!/bin/sh
# Pass an unpacked v1.0.0 archive. Use its Python environment.
set -e
unset PYTHONOPTIMIZE
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
cd "$1"
export PYTHONPATH="$PWD/src:$PWD/reports/phase_07/goal75:$PWD/figures/plotting$([ -z "$PYTHONPATH" ] || printf ':%s' "$PYTHONPATH")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
out="$here/../replay"
mkdir -p "$out"
case "$2" in full|check) ;; *) echo "Usage: sh reproduce.sh ARCHIVE_ROOT full|check"; exit 2 ;; esac
if [ "$2" = full ]; then
    python -m pytest -q -p no:cacheprovider
    python benchmarks/check_pt.py
    python "$here/full.py"
    cmp packet-checks/a07_reference.json "$out/A07.json"
    cmp packet-checks/ah2_reference.json "$out/AH2.json"
fi
python "$here/audit.py"
python "$here/report.py"
if [ "$2" = check ]; then
    python "$here/directional.py" --check
else
    python "$here/directional.py"
fi
