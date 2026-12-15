# Confirmations of three starred rows on Tao's optimisation-problems list

Independent checks of three asterisked (*) rows on
[teorth/optimizationproblems](https://github.com/teorth/optimizationproblems), done 15 Dec 2026 by
Kelbo with assistance from Claude (Anthropic). Not refereed. We have no connection to any of the
authors.

| row | claim | how we checked | verdict | folder |
|---|---|---|---|---|
| 3c [Bro2026] (PR #745) | C_3c ≥ 1.67489421130711623021689080542677732350600341673185 | our own Arb checker (600 bits), written from the paper alone | correct, margin 5.3 × 10⁻⁵⁰ | [`3c/`](3c/) |
| 42a [Du2026-42a] (PR #726) | C_42 ≥ 12583/25000 = 0.50332 | clean Lean build, `#print axioms`, `leanchecker`, statement audit | correct as a Lean theorem | [`42a/`](42a/) |
| 84a [SDP2026-84a] (PR #818) | C_84 ≥ 1.04482417 | clean Lean build, `#print axioms`, statement audit, audit of the ported ERH dependency | correct as a Lean theorem; rests on an unrefereed (but Lean-checked) ERH; `leanchecker` replay not completed | [`84a/`](84a/) |

Each folder has a `REPORT.md` in the same order (claim, sources, verdict, checks, errata, blind
check, what we did not do) and the files behind it:

- `3c/check_3c.py` and `3c/check_3c_out.txt`: the checker and its output. Run it with
  `python3 -I check_3c.py witness_z_73x75.json` (needs `python-flint`).
- `42a/build_record.txt`: build log summary, axioms and `leanchecker` result;
  `42a/spot_check.py` and its output: a numerical sanity check of R_n for n = 2 to 7.
- `84a/build_record.txt`: build log summary, axioms, the source scan and the failed
  `leanchecker` attempt (a container memory-map limit, not a proof error).

Each check also had a second, separate AI-assisted read that saw only the original sources; its
result is in section 6 of each report.

Contact: support@longlight.games
