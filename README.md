# Nonlinear black hole absorption — code and data

Version 1.1.0 · Jiahe Ying · School of Physics, Peking University

This release extends the calculations for *Identifiability Limits of Nonlinear Black Hole Absorption* with the numerical analysis for *What can absorbed energy reveal about nonlinear Schwarzschild resonances?*

## Downloads

Use both parts to reproduce the extended study.

1. [Base code and data, v1.0.0](https://github.com/starpacker/BH-TI-Code-and-Data/releases/download/v1.0.0/BH-TI-Code-and-Data-v1.0.0.tar.gz) contains the physical pole and shifted-parent certificates, radial solvers, stationary recovery, fixed-GR packet records and supporting proofs.
2. [Supplement, v1.1.0](https://github.com/starpacker/BH-TI-Code-and-Data/releases/download/v1.1.0/CQG-supplement.zip) contains the new scripts and numerical results. The same files are available in [cqg/](cqg/).

The GitHub source snapshot alone does not contain the base archive. See [reproduction instructions](REPRODUCE.md), [download checksums](DOWNLOADS.sha256) and [version history](CHANGELOG.md).

## What the new calculation measures

At fixed first parent frequency Ma = 0.25, the calculation varies the spacing of three sum frequencies and compares them with a centre-only design. It evaluates the complex hexadecapole residue increment under two radial priors. The noise comparisons apply to the specified projections. They do not establish the optimal noisy estimator over all measurement designs.

[Source code licence](LICENSE) · [Data licence](DATA_LICENSE) · [Citation](CITATION.cff). The base archive retains its third-party notices.
