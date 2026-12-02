# The fourth even term of the Ulam sequences U(4, 2^m − 1)

Code, Walnut proof and data for the preprint *The fourth even term of the Ulam sequences U(4, 2^m−1): a proof of a conjecture of Cassaigne and Finch* by Eric Andrei Pupaza Mateica (EINA, Universidad de Zaragoza, ORCID 0009-0002-7693-8196).

Preprint DOI: [10.5281/zenodo.24763795](https://doi.org/10.5281/zenodo.24763795)

**Theorem.** For every `m >= 3` and `b = 2^m − 1`, the even terms of the Ulam sequence U(4,b) below `4b^2+2b−4` are exactly `4, 2b+4, 4b+4`, and `4b^2+2b−4` is a term of U(4,b). This is Conjecture 6.1 of Cassaigne and Finch (Experiment. Math. 4 (1995)). The closed formula that Cassaigne and Finch give for the odd terms is also proved correct.

The proof reduces the statement, uniformly in `m`, to six first-order sentences that the theorem prover [Walnut](https://github.com/Walnut-Theorem-Prover/Walnut) decides.

## Walnut proof (`walnut/`)

| File | Role |
|---|---|
| `ulam_cf61_final.txt` | The complete command file. It defines all predicates and evaluates `equiv`, `split`, `disjoint`, `main`, `init`, `rec` |
| `walnut_cf61_final.out` | Walnut output: all six sentences are `TRUE` |
| `gen_classes.py` | Generates the 98-class decomposition used for `main` |
| `build_final.py` | Rebuilds `ulam_cf61_final.txt` from `gen_classes.py` and checks that the result is identical |
| `mutations/` | Mutation tests (Section 6 of the paper): `gen_mut.py` builds `mut_cheap.txt` from the final file; `mut_rv.txt` contains further tests of the even+even correction; `deep.txt` is the class decomposition with the carry case removed. Each `.out` file is the corresponding Walnut output |

To run: copy `ulam_cf61_final.txt` into Walnut's `Command Files/` directory, start Walnut and type `load ulam_cf61_final.txt;`. We used Walnut 8.0-alpha (commit `c61231a`), Java 21 and `-Xmx7000M`. The run takes about 30 minutes. The mutation files `mut_cheap.txt` and `mut_rv.txt` reuse the automata saved by a full run: copy them from the session's `Automata Library/` into the global `Automata Library/` of a separate Walnut copy before loading.

## Checks (`checks/`)

| File | Usage | Role |
|---|---|---|
| `brute.py`, `brute_lib.py` | `python brute.py 11` | Computes U(4, 2^m−1) from the definition up to `4b^2+2b−4` for `3 <= m <= 11` and lists the even terms |
| `check_y.py` | `python check_y.py 8` | Reimplements the Walnut predicates `Y` and `W` and compares them with the recurrence, with the true sequence and with statement (II), for `x = 2^j`, `1 <= j <= 8` |

## Certificates for other b ≡ 3 (mod 4) (`certificates/`)

| File | Role |
|---|---|
| `brent.c` | Brent cycle detection on the automaton of the odd terms; proposes `(l,p,q)` and gives the period and the start of periodicity |
| `cert2.c` | Streaming verifier of every hypothesis of Theorem 4.1 of Hinman, Kuca, Schlesinger and Sheydvasser (arXiv:1711.00145) |
| `one.sh` | `sh one.sh b steps`: runs `brent` and, if a cycle is found, `cert2` |
| `brent/4_b.txt`, `cert/4_b.txt` | Outputs for `b = 43, ..., 91`, `b != 63`. Every `cert` line ends in `VALID` with `hard=0` |
| `brent/4_63.txt`, `brent/4_95_1e12.txt`, `brent/4_99_1e12.txt` | No cycle within `2*10^11` steps (`b = 63`) and `10^12` steps (`b = 95, 99`) |

The same `brent.c` and `cert2.c` are used in [ulam-regularity](https://github.com/0xeriic/ulam-regularity). Compile with `gcc -O2 -march=native` on a 64-bit system.

## Dynamics (`dynamics/`)

Programs for the numerical observations and the heuristic of Section 7. They are not part of any proof.

| File | Role |
|---|---|
| `trip.c` | `trip a b N0 p T [dump]`: counts, inside one period, the positions where all three predecessors are terms, and optionally dumps the period |
| `dens.c` | `dens a b N0 p T W`: proportion of terms and of such positions in windows of `W` steps |
| `show.py` | Draws a dumped period in rows of length `16x` |
| `fit.py` | Least-squares fit of `log2` of the cycle-plus-transient length against the state size |

## Paper

`paper/` contains the LaTeX source and the PDF. The PDF is also attached to the GitHub release.

## License

The code is under the MIT License (`LICENSE`). The data, Walnut outputs and the paper are under CC BY 4.0 (`LICENSE-DATA`).
