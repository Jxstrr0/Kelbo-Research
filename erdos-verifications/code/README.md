# Programs and Lean files behind the Erdős verification notes

This folder holds the programs and Lean files we wrote for the checks in the five notes, one
subfolder per problem. Their outputs, build logs and the hashes of the files we checked are in
[`../data/`](../data/), in a subfolder with the same name. The authors' own Lean projects and
certificates are not copied here: each section below says where they are and at which commit
we checked them.

Problems 252, 809 and 1070, which readers asked about first, have their own sections below; all
the others in volumes 1 to 4 are in [The other problems](#the-other-problems), and volume 5 is in
[Volume 5](#volume-5). Problem 1040 has no files: its check
was a reading only.

| problem | note | ours, in `code/` | outputs and logs, in `data/` |
|---|---|---|---|
| [252](#problem-252) | volume 2, §3 | `checks252.py` (exact and numerical checks), `Bridge.lean` (our own Lean statement) | `checks252_out.txt`, Lean build and kernel replay logs, SHA-256 of the author's files |
| [809](#problem-809) | volume 3, §6 | `Audit809p.lean`, `Audit809s.lean` (axiom and statement printouts) | the author's certificate verifier re-run by us, Lean build logs |
| [1070](#problem-1070) | volume 4, §7 | `check1070.py`, `field.py` (our own exact certificate checker) | `check1070_out.txt` |

Everything here was written with assistance from Claude (Anthropic), as the notes say.

## Problem 252

**Claim checked.** Tokengrinder's proof that Σ σ_k(n)/n! is irrational for every k ≥ 1, with a
Lean development at [tokengr1nder/Erdos252](https://github.com/tokengr1nder/Erdos252), commit
`46b9fd2`. `data/252/upstream_SHA256SUMS.txt` lists the SHA-256 of the author's files we
checked; they match that commit.

**Exact and numerical checks.** `checks252.py` checks the dilation grid for k = 1, 2, 3, the exact
cancellation identity with random rational values, the tail error R_k(n), the whole chain for k = 1
up to N ≈ 2·10⁹, and the progression means. Sections A to E of the output match §3 of volume 2.
It is seeded, so the output is the same on every run. Needs Python 3 with `mpmath` and `sympy`;
about 3 minutes.

```sh
python3 -I code/252/checks252.py checks252_out.txt
diff checks252_out.txt data/252/checks252_out.txt
```

**Lean.** `Bridge.lean` is our own statement: for every k, if the series
Σ_{n ≥ 1} (Σ_{d | n} d^k)/n! has sum x (`HasSum`, so no `tsum` junk value is involved), then x is
irrational. It is proved from the author's `Erdos252.erdos_252` and prints its axioms.

```sh
curl -LO https://github.com/leanprover/lean4/releases/download/v4.33.1/lean-4.33.1-linux.tar.zst
mkdir lean-4.33.1 && tar --zstd -xf lean-4.33.1-linux.tar.zst -C lean-4.33.1 --strip-components=1
export PATH=$PWD/lean-4.33.1/bin:$PATH
git clone https://github.com/tokengr1nder/Erdos252.git && cd Erdos252 && git checkout 46b9fd2
cp ../code/252/Bridge.lean .
lake exe cache get && lake build Erdos252
lake env lean --trust=0 audit/Statement.lean
lake env lean Bridge.lean
lake env leanchecker --fresh --verbose Erdos252.Solution   # about 7 minutes
```

Expected: `'Erdos252.erdos_252' depends on axioms: [propext, Classical.choice, Quot.sound]`, the
same for `bridge_erdos_252`, and `leanchecker` exits with code 0.

We ran all of this on 15 December 2026 and again, from a fresh clone, on 16 December 2026; both
runs' logs are in `data/252/`.

## Problem 809

**Claims checked.** Asad Shahab's proof of the seven-cycle case, Lean development
[Asad-Shahab/erdos-809-lean](https://github.com/Asad-Shahab/erdos-809-lean) at commit `78c7f1a`
(Lean 4.35.0-rc2), and Plasma AI's proof, Lean development
[plasma-ai/erdos-809](https://github.com/plasma-ai/erdos-809) at commit `bc0cc9f`
(Lean 4.35.0-rc3).

We wrote no checker of our own for this problem. The one computer-assisted step, the flag-algebra
certificate behind Shahab's Lemma 4.2, we re-ran with the author's own standard-library verifier,
after reading it line by line against (4.4) to (4.11) of his paper. The verifier writes its result
to `certificate/results/selected_union_independent_replay.json`, overwriting the author's copy.

```sh
git clone https://github.com/Asad-Shahab/erdos-809-lean.git && cd erdos-809-lean && git checkout 78c7f1a
(cd certificate && sha256sum -c SHA256SUMS)
cp certificate/results/selected_union_independent_replay.json replay_author.json
python3 -I -S -B certificate/code/verify_selected_union_certificate.py
diff replay_author.json certificate/results/selected_union_independent_replay.json   # only "seconds" differs
```

`data/809/replay_author.json` is the author's recorded result (a byte copy of the file above at
`78c7f1a`), `data/809/replay_ours.json` is ours, and `data/809/verify_cert_2026-12-15.log` is the
verifier's full output. The two JSON files differ only in the run time.

**Lean.** Install each project's toolchain as for Problem 252 (the version is in its
`lean-toolchain` file), then:

```sh
# Plasma AI
cd erdos-809 && git checkout bc0cc9f
lake exe cache get && lake build Solution          # 2,477 jobs, about 2 minutes
lake env lean ../code/809/Audit809p.lean

# Shahab (40 to 60 minutes on 4 cores, most of it in the 334 certificate files)
cd erdos-809-lean && git checkout 78c7f1a
lake exe cache get && lake build Solution Erdos809.Verification.FormalConjecturesBridge
lake env lean ../code/809/Audit809s.lean
```

Expected: every theorem printed depends only on `[propext, Classical.choice, Quot.sound]`.
Build only one of the two at a time on a machine with 16 GB.

We ran the certificate verifier and both builds on 15 December 2026 and again, from fresh clones,
on 16 December 2026; both days' logs are in `data/809/`.

## Problem 1070

**Claim checked.** Lemma 1 of Dúcz and Varga (arXiv:2606.28157v1): the unit-distance graph G₂₉
has geometric fractional chromatic number χ_gf(G₂₉) > 4. Their data are in
[danielvarga/udg-independence-ratio](https://github.com/danielvarga/udg-independence-ratio) at
commit `9a8ae2a`, folder `snail_reproduction/`.

**Our checker.** `check1070.py` was written from scratch for this check. It does not import or
run the authors' code and does not unpickle their `.npy` files. It rebuilds G₂₉ in exact
arithmetic in the field Q(√3, √5, √11)(r), with r² = (415 + 79√33)/8 (`field.py`), checks
that the paper's two extra vertices equal the Lean file's, finds all 51 edges and all 498,167
nonempty independent sets, checks every one of the 16,859 congruences exactly, and then checks the
authors' rational dual solution against every independent set with integer arithmetic. Weak
duality then gives χ_gf(G₂₉) ≥ 4000716307/1000000018 = 4.000716… > 4. The two data files are
plain text, only parsed, and their SHA-256 is checked before use. Needs Python 3 with `numpy`
and `mpmath`; about 20 seconds.

```sh
git clone https://github.com/danielvarga/udg-independence-ratio.git
git -C udg-independence-ratio checkout 9a8ae2a
python3 -I code/1070/check1070.py udg-independence-ratio/snail_reproduction
```

Expected output: [`data/1070/check1070_out.txt`](../data/1070/check1070_out.txt), ending in
`CERTIFIED: chi_gf(G29) >= 4000716307/1000000018 = 4.000716235 > 4`.

We have not copied the two data files into this repository, because the authors' repository
states no licence for them.

## The other problems

The sections above are the three problems readers asked about first. The rest follow the same
pattern, one subfolder per problem in `code/` and `data/`. Output files without a date were made
again on 16 December 2026 and match the 15 December runs behind the notes (apart from run times).
Files with `_2026-12-15` in their name are the original 15 December Lean logs. Problem 1040 has
no files: its check was a reading, with no program or Lean build.

### Our own programs

Python 3 with `numpy`, `scipy`, `mpmath`, `sympy`, `python-flint` and `python-sat` covers all of
them; C files build with `gcc -O2 -o NAME NAME.c -lm`. Run each from its own folder, for example
`cd code/1016 && python3 cutcorr.py`.

| # | note | command (in `code/#/`) | output (in `data/#/`) | what it checks |
|---|---|---|---|---|
| 671 | vol. 1 | `python3 collide.py` | `collide_out.txt` | Lemma 2 (collision-pair rows): as two sample points merge, the fundamental polynomials at the moved target tend to A, −A and 1 |
| 836 | vol. 1 | `python3 sat836.py` | `sat_out.txt` | SAT search: no intersecting, non-2-colourable r-graph with small pairwise intersections where Price's theorem forbids one (25 s) |
| 836 | vol. 1 | `python3 trace836.py` | `trace_out.txt` | Price's argument run step by step on small hypergraphs |
| 956 | vol. 1 | `python3 exact_unit.py 8` | `exact_unit_out.txt` | unit-distance pair counts of the construction, at 60 digits (3 min) |
| 956 | vol. 1 | `python3 numeric.py` | `numeric_out.txt` | numerical check of the construction (4 min) |
| 956 | vol. 1 | `python3 symbolic.py` | `symbolic_out.txt` | the algebra of Lemmas 1, 2 and 4 |
| 1133 | vol. 1 | `python3 checks.py` | `checks_out.txt` | numerical checks of Yang's and Chojecki's estimates (4 min) |
| 1201 | vol. 1 | `./check1201 20000000` | `check1201_out_N2e7.txt` | smooth-number shares and the bad-set shares |
| 1201 | vol. 1 | `./dickman 2000000000` | `dickman_out.txt` | exact share of X^β-smooth numbers in [X, 2X) up to X = 10⁹ against ρ(1/β) |
| 260 | vol. 2 | `python3 carry260.py`, `python3 lemmas260.py` | `carry260_out.txt`, `lemmas260_out.txt` | Lemma 2.1, (5), (7) and the counting lemmas, in exact rational arithmetic |
| 306 | vol. 2 | `python3 checks306.py` | `checks306_out.txt` | numerical sanity checks |
| 486 | vol. 2 | `python3 thresholds.py` | `thresholds_out.txt` | explicit thresholds for every "sufficiently large" step |
| 634 | vol. 2 | `python3 check634.py` | `check634_out.txt` | Harries' version 2, from the paper's statements only (his scripts not used) |
| 1016 | vol. 2 | `python3 cutcorr.py`, `python3 seedpair.py` | `cutcorr_out.txt`, `seedpair_out.txt` | (2.2), (3.5), Lemma 2.1 and the Ihara–Bass step on random small multigraphs |
| 1016 | vol. 2 | `python3 construction.py 3 6000`, `python3 boundary.py` | `construction_out_3_6000.txt`, `boundary_out.txt` | Proposition 5.1: the construction is pancyclic with ⌊log₂ n⌋ + log* n + 1 edges (4 min) |
| 1095 | vol. 2 | `./gk 40 3000000000` | `gk_out.txt` | g(k) by brute force for k ≤ 40 against lcm(1, …, k) (all 39 values match OEIS A003458) |
| 1095 | vol. 2 | `python3 lemma31.py` | `lemma31_out.txt` | Lemmas 2.1 and 3.1 and an end-to-end witness, by Kummer's criterion (14 min) |
| 327 | vol. 3 | `python3 params327.py` | `params327_out.txt` | Della Pietra's parameter margins (Table 1) to 30 digits |
| 521 | vol. 3 | `python3 records521.py` | `records521_out.txt` | exact real-root counts outside [−1, 1] at An–Lin and Sneiderman record times |
| 521 | vol. 3 | `python3 contrast521.py 600 19` | `contrast521_out.txt` | the same over all n ≤ 600, for contrast |
| 788 | vol. 3 | `./f788 12` | `f788_out.txt` | exact f(n) for n ≤ 12 by brute force |
| 786 | vol. 4 | `python3 constants786.py` | `constants786_out.txt` | the explicit constants in Li's paper |
| 1002 | vol. 4 | `python3 check1002.py` | `check1002_out.txt` | Kwon's reciprocity, the iterated identity (exact) and the limit law (Monte Carlo) |
| 1039 | vol. 4 | `python3 check1039.py` | `check1039_out.txt` | Lemma 2.1, Proposition 2.3 and n·H_n → π/2. Tiny positive maxima in its output are floating-point rounding at equality cases |

### Lean

For each Lean check we built the author's development at a pinned commit from the official
release toolchain (no installer script) and the Mathlib cache, printed the axioms of the main
theorems, and proved our own statement from the author's theorem. Where there is a `check.sh`, it
clones the author's repository at the audited commit, builds it and writes its logs into
`data/#/`; its header says which Lean version to put on `PATH`. Never build two of these at once on
a 16 GB machine.

| # | note | author's development, commit, Lean | ours, in `code/#/` | 15 Dec logs, in `data/#/` |
|---|---|---|---|---|
| 671 | vol. 1 | Price's Lean file (from the live.lean-lang link on his claim) and QuietMethod's `Erdos671_square_samples.lean`; Lean 4.33.0-rc1 | `Bridge.lean`, `check.sh`, `price_patch.diff` (two-line toolchain fix), Lake files | build logs (Price's file fails unpatched and builds patched; QuietMethod's builds), bridge axioms, `upstream_SHA256SUMS.txt` |
| 836 | vol. 1 | [linrock/math-proofs](https://github.com/linrock/math-proofs) `erdos-836/` @ `994b4c0`; Lean 4.35.0-rc2 | `Bridge836.lean`, `check.sh` | build, axioms, `leanchecker`, verifier summary |
| 260 | vol. 2 | [Hanziwww/erdos260](https://github.com/Hanziwww/erdos260) @ `e708b58`; Lean 4.32.0 | `Bridge.lean`, `Deps.lean`, `check.sh` | build, bridge, dependencies, `leanchecker`; arXiv PDF hashes |
| 306 | vol. 2 | [daizisheng/erdos-306](https://github.com/daizisheng/erdos-306) @ `1314c9a`, and the arXiv v1 ancillary Lean; Lean 4.29.0-rc6 | `Check.lean`, `check.sh` | both builds, statement check, `leanchecker`; `upstream_SHA256SUMS.txt` |
| 486 | vol. 2 | [ShouqiaoW/erdos](https://github.com/ShouqiaoW/erdos) `486/lean/` @ `61325b1`; Lean 4.27.0 | `Bridge486.lean`, `check.sh` | build, cache, bridge; `upstream_SHA256SUMS.txt` |
| 1016 | vol. 2 | [JWKNT/erdos1016](https://github.com/JWKNT/erdos1016) @ `a38913e`; Lean 4.19.0 (`lean4checker` built at tag v4.19.0) | `Bridge1016.lean`, `check.sh` | build, `leanchecker`, theorem audit, toolchain |
| 1095 | vol. 2 | [ethn-y/erdos-1095-lean](https://github.com/ethn-y/erdos-1095-lean) @ `e06b3e6`; Lean 4.27.0 | `Bridge1095.lean`, `check.sh` (also reruns the numerics) | build, author's verifier, bridge |
| 327 | vol. 3 | Della Pietra's release `proof-claim-v1` of [donalddellapietra/erdos-327-proof](https://github.com/donalddellapietra/erdos-327-proof) (zip SHA-256 in `upstream.txt`), Mathlib fork commit `da1f94d`; Lean 4.33.0-rc1 | `Audit327.lean` | build and axioms |
| 521 | vol. 3 | [williamjblair/lean-proofs](https://github.com/williamjblair/lean-proofs) `starfleet/erdos-521/` @ `4f915a3`; Lean 4.31.0 | `Bridge521.lean` | build (3,774 jobs), bridge; `upstream_SHA256SUMS.txt` |
| 788 | vol. 3 | [ShouqiaoW/erdos](https://github.com/ShouqiaoW/erdos) `788/` @ `b43def8` | none (axioms printed in the build) | build and axioms |
| 906 | vol. 3 | [erichou1/cofinite-derivative-zeros](https://github.com/erichou1/cofinite-derivative-zeros) @ `d422aa2`, [FDmd233/lean4-math-showcase](https://github.com/FDmd233/lean4-math-showcase) @ `1710a80` | none | both builds and axioms |

We did not build any Lean development for volume 4 (Problems 786, 1002, 1039, 1040, 1070); their
statements were audited by reading, as the note says. We have not copied the authors' Lean files
into this repository; the hash files record exactly which versions we built.

## Volume 5

Problems 177, 585, 609, 713, 792 and 917, checked on 25 December 2026. Python 3 with `numpy`,
`networkx` (713) and `python-sat` (917) covers the programs. Run each from its own folder.

| # | command (in `code/#/`) | output (in `data/#/`) | what it checks |
|---|---|---|---|
| 177 | `python3 constants177.py` | `constants177_out.txt` | explicit values for the constants the paper leaves unnamed |
| 177 | `python3 signs177.py` | `signs177_out.txt` | Lemma 3.1 as a statement, over all 128 corner shift rules, in exact fractions |
| 177 | `gcc -O3 -march=native -o e2e endtoend177.c -lm && ./e2e 16 0.10 1.5` | `endtoend177_out.txt` | the recorded averages of Section 2 against every sign word of length N (arguments: N, α, decay exponent; one output line per run) |
| 585 | `python3 check585.py` | `check585_out.txt` | identities, bookkeeping and exponent arithmetic; not the asymptotic probabilistic estimates |
| 609 | `python3 check609.py` | `check609_out.txt` | the constants of the written and Lean proofs, exact identities on all 4-vertex graphs, and where the new bound beats earlier ones |
| 713 | `python3 check713.py` | `check713_out.txt` | the graphs H_ℓ, the construction for q = 3, 9, 27, the exponents and the trace bounds of Lemma 3.3 |
| 792 | `python3 constants.py` | `constants_out.txt` | the constants of Sections 2, 4, 6 and 7, in exact rationals |
| 792 | `python3 lemmas.py NAME`, with NAME one of `l31 l32 l42 l43 e43 l52 l53 l61 l62 uniq` | `out_NAME.txt` | attempts to falsify the finite lemmas |
| 917 | `python3 check917.py t m` | `results.txt` | builds the graph from the written proof, deletes every edge in turn with a SAT solver, extracts a critical subgraph |
| 917 | `python3 extra917.py`, `python3 witness917.py t m` | `results.txt` | the case t = m = 5, and the proof's explicit colouring for every cross edge |

**Lean.** Each development was built at the authors' pinned versions with the Mathlib cache.

| # | authors' development, commit, Lean | ours, in `code/#/` | 25 Dec records, in `data/#/` |
|---|---|---|---|
| 609 | [1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures) `lean/Conjectures/Erdos609ShortOddCycles` @ `ead5386`; Lean 4.35.0 | `Erdos609Bridge.lean`, `lakefile.toml`, `nanoda-config.json` | `lean_rebuild_2026-12-25.log`: build, axioms, `leanchecker` exit codes, `nanoda` |
| 713 | [Boyuan98/beyond-the-rational-scale](https://github.com/Boyuan98/beyond-the-rational-scale) `lean/coefficient-oscillation-single-graph/` @ `ff0c51d`; Lean 4.24.0 | `Bridge713.lean` | `build_tail`, `bridge`, `kernel_replay` |
| 917 | [1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures) `lean/Conjectures/Erdos917*.lean` @ `ead5386`; Lean 4.35.0 | `Bridge.lean`, `Audit.lean`, `lakefile.toml`, `lean-toolchain`, `nanoda-config.json` | `upstream_SHA256SUMS.txt`, the hashes of the six files we built |

To rebuild 917, put those six files in `Conjectures/` beside `Bridge.lean` and `Audit.lean` and run
`lake build`; 609 works the same way with its twelve modules. For 713, build the authors' project and
run `lake env lean Bridge713.lean` inside it. The bridges copy a few definitions from Google DeepMind's
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Apache-2.0), marked where
they appear. There is no Lean proof of the theorems checked for 177, 585 and 792.

[Back to the Erdős verifications](../README.md)
