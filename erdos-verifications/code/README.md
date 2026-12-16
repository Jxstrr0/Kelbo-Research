# Programs and Lean files behind the Erdős verification notes

This folder holds the programs and Lean files we wrote for the checks in the four notes, one
subfolder per problem. Their outputs, build logs and the hashes of the files we checked are in
[`../data/`](../data/), in a subfolder with the same name. The authors' own Lean projects and
certificates are not copied here: each section below says where they are and at which commit
we checked them.

So far this covers Problems 252, 809 and 1070. The other problems will follow.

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

# Shahab (about 40 minutes on 4 cores, most of it in the 334 certificate files)
cd erdos-809-lean && git checkout 78c7f1a
lake exe cache get && lake build Solution Erdos809.Verification.FormalConjecturesBridge
lake env lean ../code/809/Audit809s.lean
```

Expected: every theorem printed depends only on `[propext, Classical.choice, Quot.sound]`.
Build only one of the two at a time on a machine with 16 GB.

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

[Back to the Erdős verifications](../README.md)
