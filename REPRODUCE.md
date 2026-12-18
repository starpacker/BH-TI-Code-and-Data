# Reproducing the two releases

Download both archives linked in [README.md](README.md) into the same directory as DOWNLOADS.sha256. In a fresh working directory on Linux with Python 3.13, run

~~~sh
sha256sum -c DOWNLOADS.sha256
tar xzf BH-TI-Code-and-Data-v1.0.0.tar.gz
python3.13 -m zipfile -e CQG-supplement.zip extension
(cd extension && sha256sum -c SHA256SUMS)
(cd code-data-v1.0.0 && sha256sum -c MANIFEST.sha256)
python3.13 -m venv .venv
. .venv/bin/activate
python -m pip install -r code-data-v1.0.0/requirements.txt
sh extension/spacing/reproduce.sh "$PWD/code-data-v1.0.0" check
~~~

For a checkout, the included cqg directory can replace extension. Verify the checkout from the repository root with sha256sum -c MANIFEST.sha256.

To recompute on a separate copy after the above checks, run

~~~sh
cp -r extension recomputed
sh recomputed/spacing/reproduce.sh "$PWD/code-data-v1.0.0" full
~~~

See [the calculation notes](cqg/spacing/README.md) for numerical conventions, outputs and parallelism. Full mode recomputes projections and local pole tests. It reads the archived shifted hexadecapole parent and recombines stored packet simulation outputs. The native evolution is not rerun. For the original calculations, use REPRODUCE.md inside the extracted base archive.
