# Optimization of an Indefinite Quadratic Function over Efficient Integer Sets

**Z. Ramdani, B. Brahmi, L. Younsi Abbaci and E. Iftissen**

Accepted for publication in the *Journal of Computational Technologies*.

[**Open the interactive article companion**](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/) · [Table 1](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/#example) · [Table 2](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/#results) · [Figure 1](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/#figures) · [Programs and data](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/#software)

This repository contains the Python implementations, the archived measurements and the input specifications for the computational study. The [companion page](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/) lets readers inspect the 72 decisions in the illustrative example, compare the two methods and download the individual figure panels, tables and experimental records.

## Problem

Consider a nonempty bounded set of integer decisions

$$
X=\{x\in\mathbb Z_+^n\mid Ax\le b,\ \ell\le x\le u\}.
$$

The $p$ rows of $C$ define linear criteria to maximize. A decision $x\in X$ is efficient when no $z\in X$ satisfies $Cz\ge Cx$ componentwise with at least one strict inequality. Denote the efficient set by $E$. The preference problem is

$$
\max_{x\in E}\ \varphi(x),\qquad \varphi(x)=x^TQx+d^Tx.
$$

The symmetric matrix $Q$ may be indefinite. Two different decisions with the same nondominated criterion vector can have different preference values. The problem therefore requires a search over efficient decisions, including ties in criterion space.

## Methods

Both implementations test a candidate by maximizing the sum of nonnegative improvements over its criteria. A zero optimum certifies efficiency. A positive optimum provides a dominating feasible decision.

### Adaptive projection method

The proposed method rewrites the quadratic form as a sum of signed squares using the identity $2x_i x_j=(x_i+x_j)^2-x_i^2-x_j^2$. Secants over integer intervals bound positive terms from above. Tangents bound negative terms from above. A mixed-integer linear master problem supplies the resulting upper bound.

An efficient candidate can improve the incumbent. A dominated candidate leads to a disjunction requiring a strict improvement in at least one criterion. It removes the entire weakly dominated region of that candidate while preserving all efficient decisions. Interval splits and additional tangents make the approximations exact at the current projections. The algorithm stops when the best efficient value reaches the upper bound. The mathematical guarantee assumes exact subproblem solutions.

### Prerna–Sharma ranking method

The study authors independently implemented the procedure of [Prerna and V. Sharma (2024)](https://doi.org/10.1016/j.cam.2023.115651). For each column $j$ of $Q$, an integer program computes $V_j=\max_{z\in X} z^TQ_{\cdot j}$. Nonnegativity of the decision variables gives the upper bound $\varphi(x)\le(V+d)^Tx$.

The program visits successive linear levels in descending order, evaluates the exact preference of the collected decisions and tests the best eligible quadratic rank for efficiency. It continues until a rank contains an efficient decision. Since SciPy does not expose the final simplex tableau, extra integer programs enumerate tied decisions. The reported total includes these calls. The records also separate the tie-enumeration cost.

## Numerical results reported in the article

**Table 1.** In the [two-variable example](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/#example), 23 of 72 feasible decisions are efficient. The unique maximizer is $(0,7)$ with preference 77. The six master bounds are 181, 157, 109, 91, 83 and 77. The sixth iteration closes the gap without another efficiency test.

**Table 2.** The benchmark comprises 48 configurations and 30 replications per configuration. The same 1,440 inputs were supplied to both methods. The table reports the 1,375 retained pairs. Elapsed times include model construction. SP is the total number of LP, ILP and MILP calls.

| Method | Mean time (s) | Median (s) | Max. (s) | Mean SP | Median SP | Faster |
|:--|--:|--:|--:|--:|--:|--:|
| Proposed | 1.039 | 0.026 | 51.919 | 5.51 | 2 | 1,139 |
| Prerna–Sharma | 0.329 | 0.119 | 55.130 | 34.14 | 24 | 236 |

The proposed implementation was faster in 82.84% of the pairs and used fewer solver calls in 1,374 pairs. Prerna–Sharma had the lower arithmetic mean runtime. The geometric ratios of proposed to reference measurements were 0.338 for time and 0.124 for solver calls. Excluding tie enumeration gives a workload ratio of 0.134.

**Figure 1.** [The four panels](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/#figures) show median runtime by number of variables, criteria and constraints, and median solver calls by number of variables. The page includes the original PDF panels and the grouped medians. The [paired CSV file](table2_pairs.csv) gives the time and call count of each method by instance seed.

<details>
<summary>Experimental protocol and provenance of Table 2</summary>

The design uses $p\in\{5,10,20,50\}$, $n\in\{10,20,50\}$ and $m\in\{10,20,30,50\}$. The seed of replication $r$ is $10^8+10^6p+10^4n+100m+r$. Run order alternates between the two methods. The paper reports Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, one HiGHS thread, presolve, zero requested MIP gaps, solver seed zero and a nominal 60-second limit per method and instance.

The manuscript values are recovered from `campaign/results/results_1.csv` by selecting pairs with two `OPTIMAL` labels. The other 65 pairs reached a time limit. Enumeration found 839 singleton feasible sets among the retained pairs. The reported proposed values for seeds 110201013 and 150501025 are 202 and 287. Enumeration gives 270 and 313, as does Prerna–Sharma. The later proposed implementation recovered these values in separate replays. The historical rows are preserved. See `audit/audit_primary.csv` in the study package.

The separate `results.csv` corresponds to the detailed JSON records. It uses the same input instances. The balanced and nondegenerate pilot runs are supplementary and do not enter Table 2.

</details>

## Download and reproduce

The [software section](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/#software) offers two verified downloads. Extract **OQPES-Programs.zip** and **OQPES-Results.tar.xz** into the same directory. The first contains the Python code, Windows launchers, input manifests, figures, tables and checks. The second contains the original CSV and JSON results.

For offline extraction, [download the entire repository](https://github.com/Ramdani-sudo/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/archive/refs/heads/main.zip) and unzip it. Use Python 3.12 from the repository root. The first command decodes the Base64 files, verifies both SHA-256 checksums and extracts the packages into a new `article/` directory.

```bash
python restore.py
cd article
python audit/example.py
python audit/summarize.py
```

If you extracted the two packages directly, run just the two audit commands in their shared directory. To recreate all 4,321 NPZ inputs from the supplied generators and seeds, check the main benchmark and run the tests, continue with the following commands in a fresh Python 3.12 environment.

```bash
python -m pip install -e "./campaign[dev]"
python campaign/restore_instances.py
python audit/exhaustive_check.py campaign independent_check.csv
cd campaign
python -m pytest
python -m oqpes run-pair --instance instances/P05_N010_M010_R01_seed105101001.npz --output work/pair --validate
```

The input generator verifies each instance digest and the binary checksums for each batch. The extracted `docs/programs.md` describes the source files, diagnostics, implementation variants and commands for new runs. Preserve the original records by using a separate output directory.

The supplied active version checks decisive bounds again with presolve disabled. The earlier implementation is retained in `campaign/src/oqpes/methods/proposed_method_ORIGINAL_BACKUP.py`. The decomposition test supports both return signatures. No archived timing or objective value was replaced.

## Earlier software release

The pre-existing [source tree](src/oqpes/), [tests](tests/), [release notes](RELEASE_STATUS.md) and [software citation](CITATION.cff) refer to the earlier Python 3.13.5 distribution. Its [reproducibility notes](docs/REPRODUCIBILITY.md) and [Prerna–Sharma implementation notes](docs/PRERNA_SHARMA_IMPLEMENTATION.md) remain available. Use the packages above to work with the article records.

## Citation

Z. Ramdani, B. Brahmi, L. Younsi Abbaci and E. Iftissen. *Optimization of an Indefinite Quadratic Function over Efficient Integer Sets*. Accepted for publication in the *Journal of Computational Technologies*.

[Author information and affiliations](AUTHORS.md) · [Companion page](https://ramdani-sudo.github.io/Optimizing-an-indefinite-quadratic-function-over-the-integer-efficient-set/)

No software license is specified in the supplied project.
