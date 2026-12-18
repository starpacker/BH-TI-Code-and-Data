# CQG supplementary calculation

Use the [version 1.0.0 archive](https://github.com/starpacker/BH-TI-Code-and-Data/releases/tag/v1.0.0) with the Python 3.13 dependencies in its requirements.txt. Work in a fresh copy of this supplement, preserving the sibling directories spacing and replay. From their parent run

    sh spacing/reproduce.sh /absolute/path/to/unpacked/archive check
    sh spacing/reproduce.sh /absolute/path/to/unpacked/archive full

The first command checks existing results and writes the spacing table and figures 3 and 4 under working. The second reruns the computations and replaces the outputs in this copy. The script expects the archive root containing src and MANIFEST.sha256. Use the same BLAS implementation when comparing exact dyadic least-squares proposals. Differences in those proposals require rechecking the resulting bounds. The integration code and evidence for the real and complex Jost solutions belong to the original archive. The packet commands use stored PDE outputs. The shifted parent for the hexadecapole is read from the archived enclosure.

Each scan file name records spacing in thousandths (0 means centre alone), panel count, Gauss order and working bits. Each node contributes phase zero followed by phase pi/2. The columns of beta estimate real and imaginary T4 in that order. The entries enclose exact projection weights. Rounding the weights for implementation would require bounding the resulting additional error. The residual matrix is in physical target units. Radius is the square root of its top eigenvalue. Gain is the maximum Euclidean output norm over sign vertices of the input box. Bounds indexed by k are radius plus gain times 10^k. Trial singular values are diagnostics. The same underlying solver is used on both meshes.

The new spacing calculation is separate from release v1.0.0. It uses the archived row basis and residual Gram algorithms. The report checks overlap of all entries of the projected weights and residuals as well as both summary numbers before typesetting the finer calculation. Figure 3 reproduces the original broader enclosures with larger labels. Figure 4 displays the refined spacing series.

The final script directional.py reads the saved residual matrices and physical projection coefficients. It encloses the joint worst error per unit radius of each fixed projection using 2048 directions on a half circle and a secant bound for angular discretization. In directional.json outer keys are spacings in thousandths, inner keys are exponents of the noise per radius. Values use physical units without the table multiplier. Both meshes must give overlapping intervals, and the best projection at each budget must be strictly separated from all five others.

## Support sensitivity

The files half_D_P_N_B.json use the same indexing as scan_D_P_N_B.json but restrict s to (4.25,4.75). Set s = 4.25 + (t-4)/2 and use the squared prior norm integral of p(s)^2/b(t) against ds. The isometry sends p to p(s(t))/sqrt(2) in the original t-space. Consequently the kernel multiplying this transformed profile is the original kernel evaluated at s(t) and divided by sqrt(2). Both targets and observations receive the same factor. The panel index for the physical chart is floor(P/4 + k/2) for quadrature panel k. The archived Taylor routine checks its validity radius for every evaluation. Repeated evaluations on identical interval arguments within one panel reuse the same enclosure. The phase error stays in physical units.

The file half_errors.json records the directional bounds for these recalculated estimators. This exercise varies the prior support and rescales the bump with its width. It keeps the norm budget fixed and does not equalize prior-only target amplitudes.
Check mode compares the recomputed directional intervals with the supplied files without rewriting them. It verifies the printed directional brackets and competitor lower bounds, as well as node labels, mesh settings and the rankings.
Full mode runs sequentially by default. Set CQG_JOBS to the desired number of simultaneous Python processes when sufficient memory and CPUs are available. For example, CQG_JOBS=4 sh spacing/reproduce.sh /absolute/path/to/archive full runs at most four jobs at once. Every child process must exit successfully before comparisons begin.
