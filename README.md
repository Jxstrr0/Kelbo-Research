# Kelbo-Research

Research notes, papers, code and data by Kelbo. Each project has its own folder, and each folder
has its own README listing that project's papers, files and dates.

## Projects

| folder | project | what is there | last update |
|---|---|---|---|
| [`erdos-verifications/`](erdos-verifications/) | Verifications of proofs of Erdős problems | 4 notes (volumes 1 to 4) checking the proofs claimed for 22 problems, with the programs, Lean files and logs behind them | 16 Dec 2026 |
| [`constant-weight-codes/`](constant-weight-codes/) | Codes found for Brouwer's table of binary constant-weight codes | 2 papers updated in place: volume 1 (sixteen codes credited in the table) and volume 2 (five valid codes whose credit is someone else's), with the word lists, a checker and a rebuild script | 26 Dec 2026 |
| [`taolist-confirmations/`](taolist-confirmations/) | Confirmations of starred rows on Tao's optimisation-problems list | 3 reports (rows 3c, 42a, 84a), with a checker, two Lean build records and a spot check | 15 Dec 2026 |

None of this work is refereed. All of it was done with assistance from Claude (Anthropic); each
project's README says how.

## How each folder is laid out

Every project folder follows the same pattern:

- `README.md`: what the project is, a table of its papers or reports with dates and status, the
  files, how to reproduce the results, and any revisions.
- **Papers and reports** at the top of the folder: papers named `kelbo-2026-<topic>.pdf` (or
  `-volN.pdf` for a series), with the LaTeX source `.tex` and bibliography `.bib` beside each one;
  Markdown reports named `<item>-REPORT.md`.
- `code/` for checkers and scripts, and `data/` for certificates, word lists, build records and
  logs.

Files that have already been published or linked from elsewhere never move, so every link to
this repository keeps working. Where a published paper names files in its own folder (the
constant-weight codes note does), those files stay where the paper says they are; anything added
later goes in `code/` or `data/`.

## Contact

Kelbo · support@longlight.games
