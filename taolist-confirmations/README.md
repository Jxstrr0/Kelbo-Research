# Confirmations of starred rows on Tao's optimisation-problems list

Independent checks of asterisked (*) rows on
[teorth/optimizationproblems](https://github.com/teorth/optimizationproblems). An asterisk there marks
a claim nobody else has confirmed yet; these write-ups are our confirmations, each summarised in a comment
on the pull request that added the row. Done with assistance from Claude (Anthropic). Not refereed. We
have no connection to any of the authors.

| write-up | row | claim | how we checked | verdict | date | status |
|---|---|---|---|---|---|---|
| [`3c-REPORT.md`](3c-REPORT.md) | 3c [Bro2026] (PR #745) | C_3c ≥ 1.67489421130711623021689080542677732350600341673185 | our own Arb checker (600 bits), written from the paper alone | correct, margin 5.3 × 10⁻⁵⁰ | 15 Dec 2026 | final |
| [`42a-REPORT.md`](42a-REPORT.md) | 42a [Du2026-42a] (PR #726) | C_42 ≥ 12583/25000 = 0.50332 | clean Lean build, `#print axioms`, `leanchecker`, statement audit | correct as a Lean theorem | 15 Dec 2026 | final |
| [`84a-REPORT.md`](84a-REPORT.md) | 84a [SDP2026-84a] (PR #818) | C_84 ≥ 1.04482417 | clean Lean build, `#print axioms`, statement audit, audit of the ported ERH dependency | correct as a Lean theorem; rests on an unrefereed (but Lean-checked) ERH; `leanchecker` replay not completed | 15 Dec 2026 | final |

Each report has the same sections: claim, sources, verdict, checks, errata, blind check, what we did
not do. The blind check (section 6) is a second, separate AI-assisted read that saw only the original
sources.

## Files

- `3c-REPORT.md`, `42a-REPORT.md`, `84a-REPORT.md`: the write-ups.
- `code/check_3c.py`: our 3c checker (Arb ball arithmetic, 600 bits).
- `code/spot_check_42a.py`: a numerical sanity check of R_n for n = 2 to 7 (not part of the proof).
- `data/check_3c_out.txt`: the checker's output.
- `data/spot_check_42a_out.txt`: the spot check's output.
- `data/build_record_42a.txt`: 42a build summary, axioms and `leanchecker` result.
- `data/build_record_84a.txt`: 84a build summary, axioms, source scan and the failed `leanchecker`
  attempt (a container memory-map limit, not a proof error).

## Reproduce

- **3c.** Get `witness_z_73x75.json` from `Aargau/katz-tao-four-slope` at commit `42e73d4`, install
  `python-flint`, and run `python3 -I code/check_3c.py witness_z_73x75.json`. It checks the file's
  SHA-256 first.
- **42a.** Check out `math-optimization-problems/c42a-turan-power-sum-constant` at `6162671`, then in
  `lower-bound-lean/` run `lake exe cache get` and `lake build`, then `#print axioms
  C42a.c42a_turan_lower_bound` and `lake env leanchecker -v Solution`. Each `Slab*Part*` module needs
  about 5.4 GB, so build them at most two at a time on a 15 GB machine.
- **84a.** Check out `spiderduckpig/planar-unit-distances` at `ebe0248`, run `lake exe cache get` and
  `lake build Challenge Solution` (about 80 minutes on 4 cores), then `#print axioms
  PlanarUnitDistance84.sequence` from a `module` file that does `public import Solution`. A
  `leanchecker` replay needs a `vm.max_map_count` above the default 65,530.

Contact: Kelbo · support@longlight.games
