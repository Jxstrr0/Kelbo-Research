# Outputs, build logs and hashes behind the Erdős verification notes

One subfolder per problem, matching [`../code/`](../code/), which also says how to reproduce
each file. A date in a file name is the day the run was made; files without a date were made
again on 16 December 2026 and are identical to the 15 December run behind the notes.

## 252

- `checks252_out.txt`: output of `code/252/checks252.py` (re-run 16 Dec 2026, byte-identical to
  the 15 Dec run).
- `lean_build_2026-12-15.log`: the Lean build of tokengr1nder/Erdos252 with Lean 4.33.1 and
  Mathlib `0df444a`, the author's statement audit at `--trust=0`, our `Bridge.lean`, and the
  `leanchecker --fresh` kernel replay (6.5 minutes), each with its axioms.
- `leanchecker_2026-12-15.log`: a second `leanchecker --fresh` run, exit code 0.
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
- `plasma_build_2026-12-15.log`: build of plasma-ai/erdos-809 at `bc0cc9f` (2,477 jobs) and the
  axioms of `Erdos809.main_result`.
- `shahab_build_2026-12-15.log`: build of Asad-Shahab/erdos-809-lean at `78c7f1a` (3,568 jobs,
  20:10 to 20:50 UTC) and the axioms of `Erdos809Palomar.main_result`,
  `Erdos809.erdos_809_C7` and the two Formal Conjectures bridge theorems. The `maxHeartbeats`
  lines near the top are a style warning from the author's code, not an error.

## 1070

- `check1070_out.txt`: output of `code/1070/check1070.py` (re-run 16 Dec 2026; apart from the
  run time and the new first line confirming the input hashes, identical to the 15 Dec run).

[Programs and Lean files](../code/README.md) · [Back to the Erdős verifications](../README.md)
