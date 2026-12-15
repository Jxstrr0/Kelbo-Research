# Kelbo-Research

Research notes, papers, code and data by Kelbo. Each project has its own folder, and each folder
has its own README listing that project's papers, files and dates.

## Projects

| folder | project | what is there | last update |
|---|---|---|---|
| [`erdos-verifications/`](erdos-verifications/) | Verifications of AI-assisted proofs of Erdős problems | 4 notes (volumes 1 to 4) checking the proofs claimed for 22 problems | 15 Dec 2026 |
| [`constant-weight-codes/`](constant-weight-codes/) | New lower bounds for Brouwer's table of binary constant-weight codes | 1 note, 2 codes, a checker and a rebuild script: A(34,8,7) ≥ 627 and A(35,8,7) ≥ 693 | 15 Dec 2026 |
| [`taolist-confirmations/`](taolist-confirmations/) | Confirmations of starred rows on Tao's optimisation-problems list | 3 reports (rows 3c, 42a, 84a), one subfolder each, with a checker, two Lean build records and spot checks | 15 Dec 2026 |

None of this work is refereed. All of it was done with assistance from Claude (Anthropic); each
project's README says how.

## How each folder is laid out

Every project folder follows the same pattern:

- `README.md`: what the project is, a table of its papers or reports with dates and status, the
  files, how to reproduce the results, and any revisions.
- **Papers** at the top of the folder, named `kelbo-2026-<topic>.pdf` (or `-volN.pdf` for a
  series), with the LaTeX source `.tex` and bibliography `.bib` beside each one.
- `code/` for checkers and scripts, and `data/` for certificates, word lists and logs.
- A project made of separate checks with no shared paper (`taolist-confirmations/`) has one
  subfolder per check instead, each holding its own `REPORT.md` and the files behind it.

Files that have already been published or linked from elsewhere never move, so every link to
this repository keeps working. Where a published paper names files in its own folder (the
constant-weight codes note does), those files stay where the paper says they are; anything added
later goes in `code/` or `data/`.

## Contact

Kelbo · support@longlight.games
