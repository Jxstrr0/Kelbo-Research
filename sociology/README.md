# Sociology

Evidence reviews on social questions, with new tabulations of public Canadian data where they add
something. Each review grades its sources by how they were collected (probability samples, opt-in
panels, organizations' own counts, media reports) and marks every figure it computed itself. Done
with assistance from Claude (Anthropic). Not refereed.

| paper | question | data | date | status |
|---|---|---|---|---|
| [`kelbo-2026-gen-z-religion-canada.pdf`](kelbo-2026-gen-z-religion-canada.pdf) | *Polarization, Not Revival.* Are young Canadians returning to religion, and does it differ by gender? With comparisons to the United States, Britain and Europe, and a section on the Prairies and Saskatchewan | 38 sources, plus new tabulations of Census 2021 table 98-10-0342-01 by age, gender, immigrant generation and province | 21 Dec 2026 | first edition |

## Main findings (Gen Z and religion)

- No probability-sample source shows young Canadians becoming more religious. In 2021, 38.5% of
  15- to 24-year-olds and 47.2% of 25- to 34-year-olds reported no religion.
- The Canadian revival case rests on one opt-in panel, which shows weekly attendance among 18- to
  34-year-olds steady at 16% from 2017 to 2025.
- The gender gap in affiliation has closed among 15- to 24-year-olds (0.2 points), and the new
  tabulations show this holds in every immigrant generation, including youth with Canadian-born
  parents.
- First- and second-generation Canadians were 45% of 15- to 24-year-olds and 52.5% of affiliated
  youth.
- Prairie youth report no religion at least as often as youth nationally, although Prairie adults
  are more observant.

## Files

- `kelbo-2026-gen-z-religion-canada.pdf`, `.tex`, `.bib`: the paper, its LaTeX source and
  bibliography.
- `fig_gender_gap.png`: Figure 1, needed to build the PDF.
- `code/census_tabulations.py`: reads the census table and writes every table and the figure.
- `data/table_age_gender_canada.csv`: no religion by age and gender, Canada (Table 1).
- `data/table_gap_by_generation.csv`: the gender gap by generation and age for Canada and six
  provinces (Table 3 and the province figures in Section 6).
- `data/table_composition_by_province.csv`: no religion by generation, and the share of
  first- and second-generation youth, ages 15–24 and 25–34 (Tables 2 and 4).
- `data/table_margins_15_24.csv`: approximate 95% bounds for the shares with no religion at ages
  15–24.

## Reproduce

1. Download Statistics Canada table 98-10-0342-01 as CSV:
   <https://www150.statcan.gc.ca/n1/tbl/csv/98100342-eng.zip> (about 270 MB; 3.7 GB unzipped,
   but the script reads it inside the zip).
2. With Python 3, pandas and matplotlib installed, run
   `python3 code/census_tabulations.py 98100342-eng.zip out/`. It takes about 30 seconds and writes
   the four CSV files and the figure to `out/`.
3. Build the paper with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` on the `.tex` file.

[Back to the index](../README.md) · Contact: Kelbo · support@longlight.games
