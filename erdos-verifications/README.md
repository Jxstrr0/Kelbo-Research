# Verifications of AI-assisted proofs of Erdős problems

Since spring 2026 many proofs of open problems on Thomas Bloom's
[Erdős problems site](https://www.erdosproblems.com) have been posted that were written largely by
AI systems. Most had no public human check. These two notes report independent checks of twelve
of them, read in full against their original sources.

Both notes are **not refereed**, and the checks were **AI-assisted** (see below).

## Volume 1: Problems 671, 836, 956, 1133, 1201

[`kelbo-2026-erdos-verifications.pdf`](kelbo-2026-erdos-verifications.pdf) (22 pages; LaTeX source
[`.tex`](kelbo-2026-erdos-verifications.tex), bibliography [`.bib`](kelbo-2026-erdos-verifications.bib))

| # | verdict |
|---|---|
| 671 | correct: both questions answered yes |
| 836 (ii) | correct: two edges meet in at least ⌊r/2⌋ vertices |
| 956 | correct: h(n) ≥ (5/192) n^{4/3}, so h(n) = Θ(n^{4/3}) with Erdős–Pach (upper bound quoted, not re-checked; priority to Valtr 2005) |
| 1133 | both proofs correct (Chojecki; Yang, with one quantifier typo) |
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

## Revisions

- 15 December 2026: both notes revised to add our own rebuilds of the Lean proofs for Problem 836
  (volume 1, §4.7) and Problem 1016 (volume 2, §8.7). Both build with the standard axioms only and
  no `sorry`, and our own statement bridges follow from them. The verdicts are unchanged.

## How the checks were done

The checks were AI-assisted: each was carried out by a Claude model (Anthropic) in its own
session, under the author's direction. Every problem had two checks:

- **a full check**, which read the claimed proof line by line, compared cited theorems with their
  sources, ran numerical sanity checks, and built the Lean development where possible, with our
  own statement bridge;
- **a separate blind check**, a fresh session given only the original sources, with no access to
  the full check, its verdict or our notes.

The two checks agreed on every verdict (Problem 1201 also had a third check). All checks were done
by models of one family, so they are not independent in the way two human referees are. The author
directed the work and reviewed the reports and the notes. No other person has checked these
verifications yet; corrections are welcome.

## Building

Each note is self-contained apart from its bibliography:

```
pdflatex kelbo-2026-erdos-verifications && bibtex kelbo-2026-erdos-verifications \
  && pdflatex kelbo-2026-erdos-verifications && pdflatex kelbo-2026-erdos-verifications
```

(and the same for `-vol2`). On Debian or Ubuntu the packages `texlive-latex-extra`,
`texlive-fonts-recommended`, `lmodern` and `cm-super` are enough.

## Contact

Kelbo · support@longlight.games

Check reports, programs and Lean files are available on request.
