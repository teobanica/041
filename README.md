# Partial Hadamards and the Lin-Hyra near-quadratic regime

**Codex, Claude and Banica, December 2026**

We study the asymptotic number of rectangular real Hadamard matrices, extending Lin's near-quadratic counting formula, released in the Hyra repository, to a triple-logarithmic separation from the quadratic scale, and obtaining the next logarithmic correction.

## Summary

Let $`B_M(N,2)`$ be the set of $`M\times N`$ sign matrices with pairwise orthogonal rows. All matrices are labelled: row and column permutations, and row and column sign changes, are counted separately. Put

$$
F_{M,N}=2^{MN+(M-1)^2}(2\pi N)^{-\frac{M(M-1)}4}\exp\left(-\frac{M(M-1)(2M-1)}{24N}\right).
$$

The main results are as follows:

* **Counting formula.** For a sufficiently large absolute constant $`C_*`$, uniformly as $`N\to\infty`$ with $`4\mid N`$ and $`N\ge C_*M^2\log\log\log N`$, we have

  $$
  \log\frac{|B_M(N,2)|}{F_{M,N}}=-\frac{\binom M4}{2N^2}+O\left(\frac{M^{11/2}}{N^3}\right).
  $$

  In particular, Lin's asymptotic formula holds in this range, including at $`N\sim M^2\log\log M`$. The argument uses his local Fourier expansion and good-matrix construction.

* **Gram probabilities.** The main new estimate bounds the largest probability of any prescribed row Gram matrix of a random sign matrix, including singular Gram matrices. Its proof combines 2 applications of Hölder's inequality, a scalar concentration estimate and an induction on the height. Splitting the columns then controls the exceptional orthogonal matrices with the required counting normalization.

* **Lower bounds.** Blackthorn's sequential construction, combined with the local expansion, gives a subset of size $`(1+o(1))F_{M,N}\exp(-\binom M4/(2N^2))`$ whenever $`M\to\infty`$ and $`N\ge C_*M^2`$. It also gives $`|B_M(N,2)|\ge(1-o(1))F_{M,N}`$ throughout the range $`N/M^2\to\infty`$, with $`4\mid N`$. These results reach widths below the full counting theorem. The matching full-count upper bound at fixed sufficiently large $`N/M^2`$ remains open.

* **Computational checks.** Exact counts at height 4 test the correction coefficient, scalar concentration moments are evaluated by rational arithmetic at heights 1, 2 and 3, and Gram probabilities are enumerated at 7 small heights and widths. These finite checks supplement the analytic proofs.

## Contents

* `041.pdf`, `041.tex`: the paper.
* `heightfour.py`, `exact_moments.py`, `gram_fibres.py`: the programs used in the paper.
* `heightfour.json`, `exact_moments.json`, `gram_fibres.json`: their saved outputs.

## Programs

| File | Content | Section |
| --- | --- | --- |
| `heightfour.py` | Computes exact height-4 counts at widths 160, 320, 640 and 1280, and evaluates the scaled logarithmic correction with 80-digit decimal arithmetic | 10 |
| `exact_moments.py` | Computes the scalar concentration moments at heights 1, 2 and 3 for 14 parameter choices, saving exact probability fractions and numerical scaled moments | 10 |
| `gram_fibres.py` | Enumerates column multiplicities at 7 small heights and widths, computes the largest Gram probabilities exactly, and checks that all multinomial weights sum to the full number of normalized matrices | 10 |

## Running the code

The programs need Python 3.11 or later and use only the standard library. Run them with no arguments from the repository folder:

```sh
python3 heightfour.py
python3 exact_moments.py
python3 gram_fibres.py
```

Each program prints its results and writes the corresponding JSON output beside itself. The Gram enumeration may take about a minute. The height-4 counts and the probability fractions are exact; logarithms and scaled values are numerical. The orthogonal Gram maximizes every enumerated example, but no general maximum-at-zero assertion is made or used in the proof.
