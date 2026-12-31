# Outputs, build logs and hashes behind the Erdős verification notes

One subfolder per problem, matching [`../code/`](../code/), which also says how to reproduce
each file. A date in a file name is the day the run was made; files without a date were made
again on 16 December 2026 and match the 15 December run behind the notes (apart from run times).

## 252

- `checks252_out.txt`: output of `code/252/checks252.py` (re-run 16 Dec 2026, byte-identical to
  the 15 Dec run).
- `lean_build_2026-12-15.log`: the Lean build of tokengr1nder/Erdos252 with Lean 4.33.1 and
  Mathlib `0df444a`, the author's statement audit at `--trust=0`, our `Bridge.lean`, and the
  `leanchecker --fresh` kernel replay (6.5 minutes), each with its axioms.
- `leanchecker_2026-12-15.log`: a second `leanchecker --fresh` run, exit code 0.
- `lean_build_2026-12-16.log`, `leanchecker_2026-12-16.log`: the same build, audit, bridge and
  `leanchecker --fresh` replay (exit code 0, 413 s) again on 16 Dec 2026, from a fresh clone of
  commit `46b9fd2`, with the same results.
- `upstream_SHA256SUMS.txt`: SHA-256 of the author's files we built and read. The Lean source
  hash is the one printed in the author's PROOF.pdf.

## 809

- `verify_cert_2026-12-15.log`: full output of Shahab's certificate verifier
  (`certificate/code/verify_selected_union_certificate.py` at `78c7f1a`, SHA-256 `ac5c2815…6749`,
  as listed in his `certificate/SHA256SUMS`), run by us.
- `replay_ours.json`: the result file that run wrote.
- `replay_author.json`: the author's recorded result, a byte copy of
  `certificate/results/selected_union_independent_replay.json` at `78c7f1a`. It differs from
  ours only in `"seconds"`.
- `verify_cert_2026-12-16.log`, `replay_ours_2026-12-16.json`: the verifier run again on
  16 Dec 2026, after `sha256sum -c SHA256SUMS` passed; same result, only `"seconds"` differs.
- `plasma_build_2026-12-16.log`: the Plasma build again on 16 Dec 2026 (2,477 jobs, 173 s),
  same axioms.
- `shahab_build_2026-12-16.log`: the Shahab build again on 16 Dec 2026 (3,568 jobs, 59 minutes
  on 4 cores), same axioms for all four theorems. The warnings in it are style linters on the
  author's code, not errors.
- `plasma_build_2026-12-15.log`: build of plasma-ai/erdos-809 at `bc0cc9f` (2,477 jobs) and the
  axioms of `Erdos809.main_result`.
- `shahab_build_2026-12-15.log`: build of Asad-Shahab/erdos-809-lean at `78c7f1a` (3,568 jobs,
  20:10 to 20:50 UTC) and the axioms of `Erdos809Palomar.main_result`,
  `Erdos809.erdos_809_C7` and the two Formal Conjectures bridge theorems. The `maxHeartbeats`
  lines near the top are a style warning from the author's code, not an error.

## 1070

- `check1070_out.txt`: output of `code/1070/check1070.py` (re-run 16 Dec 2026; apart from the
  run time and the new first line confirming the input hashes, identical to the 15 Dec run).

## The other problems

Each folder holds the outputs of our programs in `code/#/` (re-run 16 Dec 2026, same results as
15 Dec apart from run times) and, where we built Lean, the 15 Dec logs and the SHA-256 or commit
of the author's files. [`../code/README.md`](../code/README.md#the-other-problems) has the
commands and says which output belongs to which program.

| # | outputs of our programs | Lean logs (15 Dec) and upstream records |
|---|---|---|
| 671 | `collide_out.txt` | `build_quietmethod`, `build_price_unpatched` (fails, as reported), `build_price_patched`, `bridge`; `upstream_SHA256SUMS.txt` |
| 836 | `sat_out.txt`, `trace_out.txt` | `build_summary`, `axioms`, `leanchecker`, `verify_summary`, `toolchain` |
| 956 | `exact_unit_out.txt`, `numeric_out.txt`, `symbolic_out.txt` | none |
| 1133 | `checks_out.txt` | none |
| 1201 | `check1201_out_N2e7.txt`, `dickman_out.txt` | none |
| 260 | `carry260_out.txt`, `lemmas260_out.txt` | `build_summary`, `bridge`, `deps`, `leanchecker`; `arxiv_SHA256SUMS.txt` (all four arXiv versions) |
| 306 | `checks306_out.txt` | `build_repo_1314c9a`, `build_arxiv_v1`, `check_statement`, `leanchecker`; `upstream_SHA256SUMS.txt` |
| 486 | `thresholds_out.txt` | `cache_tail`, `build_tail`, `bridge`; `upstream_SHA256SUMS.txt` |
| 634 | `check634_out.txt` | none |
| 1016 | `cutcorr_out.txt`, `seedpair_out.txt`, `construction_out_3_6000.txt`, `boundary_out.txt` | `build_summary`, `leanchecker`, `theorem_audit`, `toolchain` |
| 1095 | `gk_out.txt`, `lemma31_out.txt` | `build_summary`, `verify_summary`, `bridge` |
| 327 | `params327_out.txt` | `build`; `upstream.txt` (release zip SHA-256, Mathlib fork commit) |
| 521 | `records521_out.txt`, `contrast521_out.txt` | `build`, `bridge`; `upstream_commit.txt`, `upstream_SHA256SUMS.txt` |
| 788 | `f788_out.txt` | `build`; `upstream_commit.txt` |
| 906 | none | `hou_build`, `he_build`; `hou_upstream_commit.txt`, `he_upstream_commit.txt` |
| 786 | `constants786_out.txt` | none |
| 1002 | `check1002_out.txt` | none |
| 1039 | `check1039_out.txt` | none |

Problem 1040 has no files (a reading only). Where a log name above has no extension, the file is
`<name>_2026-12-15.log`.

## Volume 5

Runs of 25 December 2026, except `585/check585_out.txt`, made again on 31 December (one line marked
"illustration only" differs in the second decimal from the first run; nothing in the note uses it).
[`../code/README.md`](../code/README.md#volume-5) has the commands.

| # | outputs of our programs | Lean records (25 Dec) |
|---|---|---|
| 177 | `constants177_out.txt`, `signs177_out.txt`, `endtoend177_out.txt` | none |
| 585 | `check585_out.txt` | none |
| 609 | `check609_out.txt` | `lean_rebuild_2026-12-25.log` |
| 713 | `check713_out.txt` | `build_tail`, `bridge`, `kernel_replay` (each `_2026-12-25.log`) |
| 792 | `constants_out.txt`, ten `out_NAME.txt` files | none |
| 917 | `results.txt` | `upstream_SHA256SUMS.txt` (Davis's six Lean files) |

[Programs and Lean files](../code/README.md) · [Back to the Erdős verifications](../README.md)
