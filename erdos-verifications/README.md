# Verifications of proofs of Erdős problems

Since spring 2026 many proofs of open problems on Thomas Bloom's
[Erdős problems site](https://www.erdosproblems.com) have been posted that were written largely by
AI systems. Most had no public human check. These five notes report checks of the proofs
claimed for twenty-eight of them, read against their original sources.

The notes are **not refereed**, and the checks were done **with assistance from Claude
(Anthropic)** (see below).

## Papers

| volume | problems | pages | posted | revised | files |
|---|---|---|---|---|---|
| 1 | 671, 836, 956, 1133, 1201 | 22 | 15 Dec 2026 | 22 Dec 2026 | [PDF](kelbo-2026-erdos-verifications.pdf) · [`.tex`](kelbo-2026-erdos-verifications.tex) · [`.bib`](kelbo-2026-erdos-verifications.bib) |
| 2 | 252, 260, 306, 486, 634, 1016, 1095 | 24 | 15 Dec 2026 | 22 Dec 2026 | [PDF](kelbo-2026-erdos-verifications-vol2.pdf) · [`.tex`](kelbo-2026-erdos-verifications-vol2.tex) · [`.bib`](kelbo-2026-erdos-verifications-vol2.bib) |
| 3 | 327, 521, 788, 809, 906 | 18 | 15 Dec 2026 | 22 Dec 2026 | [PDF](kelbo-2026-erdos-verifications-vol3.pdf) · [`.tex`](kelbo-2026-erdos-verifications-vol3.tex) · [`.bib`](kelbo-2026-erdos-verifications-vol3.bib) |
| 4 | 786, 1002, 1039, 1040, 1070 | 21 | 15 Dec 2026 | 22 Dec 2026 | [PDF](kelbo-2026-erdos-verifications-vol4.pdf) · [`.tex`](kelbo-2026-erdos-verifications-vol4.tex) · [`.bib`](kelbo-2026-erdos-verifications-vol4.bib) |
| 5 | 177, 585, 609, 713, 792, 917 | 28 | 31 Dec 2026 | | [PDF](kelbo-2026-erdos-verifications-vol5.pdf) · [`.tex`](kelbo-2026-erdos-verifications-vol5.tex) · [`.bib`](kelbo-2026-erdos-verifications-vol5.bib) |

The verdicts for each problem are below. The papers sit at the top of this folder and keep these
exact paths for good, because they are linked from elsewhere. The programs and Lean files we wrote
are in [`code/`](code/), and their outputs, build logs and hashes in [`data/`](data/); see
[Supporting files](#supporting-files).

## Volume 1: Problems 671, 836, 956, 1133, 1201

[`kelbo-2026-erdos-verifications.pdf`](kelbo-2026-erdos-verifications.pdf) (22 pages; LaTeX source
[`.tex`](kelbo-2026-erdos-verifications.tex), bibliography [`.bib`](kelbo-2026-erdos-verifications.bib))

| # | verdict |
|---|---|
| 671 | correct: both questions answered yes |
| 836 (ii) | correct: two edges meet in at least ⌊r/2⌋ vertices |
| 956 | correct: h(n) ≥ (5/192) n^{4/3}, so h(n) = Θ(n^{4/3}) with Erdős–Pach (upper bound quoted, not re-checked; priority to Valtr 2005) |
| 1133 | both proofs correct (Chojecki; Yang) |
| 1201 | correct, reading "density" as lower density |

This note replaces the author's earlier note on Problem 1201 alone.

## Volume 2: Problems 252, 260, 306, 486, 634, 1016, 1095

[`kelbo-2026-erdos-verifications-vol2.pdf`](kelbo-2026-erdos-verifications-vol2.pdf) (24 pages;
LaTeX source [`.tex`](kelbo-2026-erdos-verifications-vol2.tex), bibliography
[`.bib`](kelbo-2026-erdos-verifications-vol2.bib))

| # | verdict |
|---|---|
| 252 | correct: Σ σ_k(n)/n! is irrational for every k ≥ 1 |
| 260 | correct (arXiv:2606.24972v4; version 1 was wrong and is superseded) |
| 306 | correct; Y. Tang's conditional Lean proof has priority |
| 486 | correct: the answer is no |
| 634 | **prime case only**. Harries' version 2 is correct given its imported theorems (four are unrefereed preprints); his version 1 and George's claim are incomplete. Composite n remain open |
| 1016 | correct: h(n) = log₂ n + log* n + O(1) |
| 1095 | correct: g(k) < lcm(1, …, k) for all large k. This settles the lcm conjecture, not "estimate g(k)" |

## Volume 3: Problems 327, 521, 788, 809, 906

[`kelbo-2026-erdos-verifications-vol3.pdf`](kelbo-2026-erdos-verifications-vol3.pdf) (18 pages;
LaTeX source [`.tex`](kelbo-2026-erdos-verifications-vol3.tex), bibliography
[`.bib`](kelbo-2026-erdos-verifications-vol3.bib))

| # | verdict |
|---|---|
| 327 | both proofs correct (Della Pietra; Sawin): Question 1 yes, Question 2 no |
| 521 | both proofs correct: liminf R_n / log n = 1/π almost surely, so the answer is no |
| 788 | correct: c √(n log n) ≤ f(n) ≤ n^{1/2+o(1)}, so Choi's conjecture holds |
| 809 | both proofs correct (Shahab; Plasma AI): χ_S(n, ⌊n²/4⌋+1, C₇) = (1/8 + o(1)) n², completing the conjecture |
| 906 | both proofs correct: yes. Hou's paper is complete; He's paper is a sketch whose key estimates are proved only in Lean |

We built seven of the authors' Lean developments ourselves (standard axioms only) and re-ran the
computer certificate behind Shahab's proof of 809.

## Volume 4: Problems 786, 1002, 1039, 1040, 1070

[`kelbo-2026-erdos-verifications-vol4.pdf`](kelbo-2026-erdos-verifications-vol4.pdf) (21 pages;
LaTeX source [`.tex`](kelbo-2026-erdos-verifications-vol4.tex), bibliography
[`.bib`](kelbo-2026-erdos-verifications-vol4.bib))

| # | verdict |
|---|---|
| 786 | correct, for products of distinct elements: both questions have answer no (Li); Gessel's density bound 7/8 answers the first |
| 1002 | correct: S_n(α)/log n tends to the Cauchy law of scale 1/(2π). Kwon checked in full, Wang in part; this confirms an earlier audit by Mian and Siddique |
| 1039 | correct: n R_n → π/2, the sharp constant |
| 1040 | correct: μ(F) = 0 whenever the transfinite diameter is at least 1 |
| 1070 | correct: some unit-distance graph has independence ratio below 1/4 (certificate re-checked by our own exact program) |

We built none of the Lean developments in this volume; their statements were audited by reading.

## Volume 5: Problems 177, 585, 609, 713, 792, 917

[`kelbo-2026-erdos-verifications-vol5.pdf`](kelbo-2026-erdos-verifications-vol5.pdf) (28 pages;
LaTeX source [`.tex`](kelbo-2026-erdos-verifications-vol5.tex), bibliography
[`.bib`](kelbo-2026-erdos-verifications-vol5.bib))

| # | verdict |
|---|---|
| 177 | correct (Korsky): the sharp exponent is 1/2. Partial answer: whether h(d) = C√d is possible stays open |
| 585 | correct, with minor errata, given the theorems it quotes (Wang and Yu): the threshold is Θ(n log log n). The authors' own check is still under way |
| 609 | correct (Davis with OpenAI Codex): a one-colour odd cycle of length at most 16384 k². An improved bound, not a solution; the same project now claims 23 k², which we have not checked |
| 713 | correct (Kang, Wang and Zhao): the first question has answer no. Partial answer: rationality of the exponent is not decided here. Epoch AI's Lean disproof came first |
| 792 | correct, given the theorems it quotes (Zhang): f(n) ≤ n/3 + O(n/log n). An improved bound, not a solution; a stronger one, which we have not checked, was posted on 27 December |
| 917 | correct (Davis with OpenAI Codex): f₉(n) ≥ (2/5) n² − O(n^{3/2}), so f₉(n) is not asymptotic to n²/3. Partial answer: six colours stay open |

We rebuilt the three Lean developments that exist (609, 713, 917; standard axioms only) and wrote our
own statement bridges for them. The Erdős problems site excludes AI agents, so its pages and forum were
not opened for this volume. No check by a person is recorded for it.

## Revisions

- 22 December 2026: volumes 1 to 4 revised after an audit. No verdict changed, and each note now
  links to the public files in this folder.
  - Volume 1: removes three typos we had reported that are not in the papers (two in Yang's paper
    on Problem 1133, including the quantifier typo, and one in Chojecki's note on Problem 956).
    It also updates the Lean status of Problem 1201: public Lean proofs by others exist, which we
    have not built or audited.
  - Volume 2: the link only.
  - Volume 3: adds the earlier proposed solutions of Problem 906, which we did not check, and
    corrects an author name in the references.
  - Volume 4: removes a slip we had reported in the Problem 1039 paper (a missing overline) that is
    not there, and corrects a note on which Formal Conjectures files exist.
- 15 December 2026: volumes 1 and 2 revised to add our own rebuilds of the Lean proofs for Problem 836
  (volume 1, §4.7) and Problem 1016 (volume 2, §8.7). Both build with the standard axioms only and
  no `sorry`, and our own statement bridges follow from them. The verdicts are unchanged.

## How the checks were done

The checks were done with assistance from Claude (Anthropic): each was carried out by Claude in
its own session. Every problem had two checks:

- **a full check**, which read the claimed proof line by line, compared cited theorems with their
  sources, ran numerical sanity checks, and built the Lean development where possible, with our
  own statement bridge;
- **a separate blind check**, a fresh session given only the original sources, with no access to
  the full check, its verdict or our notes. (For Problems 585 and 792 the blind verdict was known before
  the full check was finished, so there the full check was not blind to it.)

The two checks agreed on every verdict (Problem 1201 also had a third check). All checks were done
by Claude, so they are not independent in the way two human referees are. For volumes 1
to 4 the author directed the work and reviewed the reports and the notes; for volume 5 no check by a
person is recorded. No other person has checked these verifications yet; corrections are welcome.

## Supporting files

[`code/README.md`](code/README.md) lists, for each problem, what we wrote, where the authors' own
code is and at which commit we checked it, and the exact commands to reproduce each check.
[`data/README.md`](data/README.md) describes every output and log. Every problem except 1040 (a
reading only) has files there. The table describes volumes 1 to 4:

| | ours, in `code/` | in `data/` |
|---|---|---|
| programs | 29 checkers in Python and C, for 19 problems | their outputs, re-run on 16 December 2026 with the same results as the runs behind the notes |
| Lean | our statement bridges, axiom printouts and `check.sh` replay scripts, for the 13 problems whose Lean we built (for 788 and 906 the build logs print the axioms themselves) | build, axiom and kernel replay logs from 15 December 2026, and for 252 and 809 again from 16 December 2026; the commit or SHA-256 of each author's files |
| certificates | our exact checker for the 1070 certificate | its output; Shahab's 809 certificate verifier re-run, beside his recorded result |

For volume 5 there are 11 of our programs, covering all six problems, with their outputs, and the statement
bridges, project files and 25 December 2026 build records for the three Lean rebuilds (609, 713, 917).

We have not copied the authors' own code or data into this repository; `code/README.md` says where
each is and which version we checked.

## Building

Each note is self-contained apart from its bibliography:

```
pdflatex kelbo-2026-erdos-verifications && bibtex kelbo-2026-erdos-verifications \
  && pdflatex kelbo-2026-erdos-verifications && pdflatex kelbo-2026-erdos-verifications
```

(and the same for `-vol2`, `-vol3`, `-vol4` and `-vol5`). On Debian or Ubuntu the packages `texlive-latex-extra`,
`texlive-fonts-recommended`, `lmodern` and `cm-super` are enough.

## Contact

Kelbo · support@longlight.games · [all projects](../README.md)

Programs, Lean files and logs are in [`code/`](code/) and [`data/`](data/); the check reports are
available by email.
