# Reproduce the scientific checks

Extract the archive or check out the tagged release. From its root, verify the manifest and create an environment with Python 3.13.

```sh
sha256sum -c MANIFEST.sha256
python3.13 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export PYTHONPATH=src OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
out=$(mktemp -d)
python -m pytest -q -p no:cacheprovider
python benchmarks/check_pt.py
```

The tests read back the two Schwarzschild channels, the quadrupole pole and annular recovery machinery. The Pöschl–Teller diagnostic checks the analytic connection, flux, simple poles and direct residues using high-precision arithmetic.

## Stationary recovery and profiles

```sh
python reports/phase_07/goal75/replay_recovery.py --six --panels 64 --order 52 --out "$out/stationary"
python reports/phase_07/goal75/compare_recovery.py reports/phase_07/goal75 "$out/stationary" > "$out/stationary-comparison.json"
```

The stored values enclose the physical (M=1) response. Use the comparison to verify the intervals and the witness samples. Separate packet calculations verify the phase-zero sums from the original signed cells and native outgoing news.

```sh
python packet-checks/contractions.py . "$out/A07.json"
python packet-checks/ah2.py --out "$out/AH2.json"
```

Compare the scientific fields to `packet-checks/a07_reference.json` and `packet-checks/ah2_reference.json`. These rerun interval integration and recombination from archived cell models and numerical output. Regenerating the entire native PDE simulation is a separate, larger calculation with the upstream Julia solver.

## Figures

```sh
python figures/compose.py
python figures/plotting/render.py --evidence-root . --output "$out/S1"
```

The first command uses local copies of the supplied layouts and archived numerical data to reproduce the Letter charts. It writes two PNG previews in `figures/` and two image PDFs under `source/figures/`. The second writes SVG/PDF products and data selectors. Use Figure 3 from that run for Supplemental Figure S1.

For exact comparison to the distributed packet reference records, run

```sh
cmp packet-checks/a07_reference.json "$out/A07.json"
cmp packet-checks/ah2_reference.json "$out/AH2.json"
```

To recompute the local pole certificates at the indicated settings, use the following commands. Read the resulting interval enclosures against the files in `data/raw/p3/v9/` and `data/raw/phase_06_r/multiresonance/`. Runtime and resource fields can vary.

```sh
python src/p3_v9_jost_certificate.py --center data/raw/p3/v9/jost_certificate_final.json --out "$out/q4.json"
python src/p6r_quadrupole_pole.py --profile 128 --out "$out/q2-128.json"
python src/p6r_quadrupole_pole.py --profile 160 --out "$out/q2-160.json"
```
