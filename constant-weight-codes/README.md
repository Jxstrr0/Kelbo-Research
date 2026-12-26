# Constant-weight codes

Codes found for Andries Brouwer's
[table of binary constant-weight codes](https://aeb.win.tue.nl/codes/Andw.html), in two papers that
are updated in place: volume 1 for the codes Brouwer added to the table, volume 2 for valid codes
whose credit, or a larger code, belongs to someone else. A new code goes into one of the two; there
is no new paper for each result.

Every code here is a valid code with the stated parameters. The standings are as read on the live
table on 26 December 2026, 15:12 UTC (page last modified the same day, 11:51 GMT). Times are UTC.

### Volume 1: codes credited in the table

| cell | before | ours | upper bound | structure | found | sent to the table | standing (26 Dec 2026) |
|---|---|---|---|---|---|---|---|
| A(34,8,7) | 623 (Por) | **627** | 1175 | 19 orbits of a 33-cycle, 1 fixed position | 15 Dec, 20:35 | 15 Dec, 20:59 | in the table since 15 Dec |
| A(35,8,7) | 682 (Por) | **693** | 1445 | 21 orbits of a 33-cycle, 2 fixed positions | 15 Dec, 21:08 | 15 Dec, 21:46 | in the table since 15 Dec |
| A(34,10,8) | 181 (g) | **186** | 620 | 6 orbits of a 31-cycle, 3 fixed positions | 16 Dec, 01:57 | 18 Dec, 13:01 | in the table since 18 Dec; 187 is public (E. Krenzke, 24 Dec) |
| A(38,10,8) | 293 (Pr) | **296** | 926 | 8 orbits of a 37-cycle, 1 fixed position | 16 Dec, 02:33 | 18 Dec, 13:01 | in the table since 18 Dec; 297 is public (E. Krenzke, 24 Dec) |
| A(34,14,14) | 132 (E) | **136** | none shown | 4 orbits of a 34-cycle | 16 Dec, 14:53 | 18 Dec, 13:01 | added 18 Dec; superseded by 150 (Por), seen 19 Dec |

### Volume 2: valid codes without the credit

| cell | before | ours | upper bound | structure | found | sent to the table | who holds the cell (26 Dec 2026) |
|---|---|---|---|---|---|---|---|
| A(31,6,5) | 372 (c) | 377 | 415 | 13 orbits of a 29-cycle, 2 fixed positions | 13 Dec, 01:52 | 13 Dec, 02:22 | 377, credited to D. Piven; 382 is public (E. Krenzke, 24 Dec) |
| A(24,10,10) | 76 (Mea) | 77 | 170 | 7 orbits of two 11-cycles turning together, 2 fixed positions | 13 Dec, 02:23 | 13 Dec, 05:34 | 78 (Por); 77 had been credited to J. Sherwood |
| A(29,10,10) | 266 (g) | 270 | 1090 | 10 orbits of a 27-cycle, 2 fixed positions | 16 Dec, 02:37 | not sent | 276 (She), seen 18 Dec |
| A(35,14,14) | 164 (Bo) | 170 | none shown | 5 orbits of a 34-cycle, 1 fixed position | 16 Dec, 16:34 | not sent | 242 (Por); 184 was listed on 18 Dec |
| A(58,6,5) | 2736 (Can) | 2842 | 2969 | 7 orbits of a group of order 406 | 26 Dec, 03:13 | not sent | 2736 in the table; the same 2842 words were published by E. Krenzke on 24 Dec |

"Seen" is the day we first read the larger value on the live page, not the day it was added there.

## Papers

| paper | cells | pages | date | files |
|---|---|---|---|---|
| **Constant-weight codes, volume 1: codes credited in Brouwer's table** | A(34,8,7), A(35,8,7), A(34,10,8), A(38,10,8), A(34,14,14) | 8 | 26 Dec 2026 | [PDF](kelbo-2026-cw-codes-vol1.pdf) · [`.tex`](kelbo-2026-cw-codes-vol1.tex) · [`.bib`](kelbo-2026-cw-codes-vol1.bib) |
| **Constant-weight codes, volume 2: valid codes without the credit** | A(31,6,5), A(24,10,10), A(29,10,10), A(35,14,14), A(58,6,5) | 8 | 26 Dec 2026 | [PDF](kelbo-2026-cw-codes-vol2.pdf) · [`.tex`](kelbo-2026-cw-codes-vol2.tex) · [`.bib`](kelbo-2026-cw-codes-vol2.bib) |

Replaced by the two volumes, and kept so that links to them work:

| earlier note | posted | now in | files |
|---|---|---|---|
| A(34,8,7) ≥ 627 and A(35,8,7) ≥ 693: two constant-weight codes with a 33-cycle | 15 Dec 2026 | volume 1 | [PDF](kelbo-2026-A34-35-8-7-records.pdf) · [`.tex`](kelbo-2026-A34-35-8-7-records.tex) · [`.bib`](kelbo-2026-A34-35-8-7-records.bib) |
| Five constant-weight codes with one long cycle | 16 Dec 2026; status updated 19 Dec 2026 | volume 1 (186, 296, 136) and volume 2 (270, 170) | [PDF](kelbo-2026-cw-records-d10-d14.pdf) · [`.tex`](kelbo-2026-cw-records-d10-d14.tex) · [`.bib`](kelbo-2026-cw-records-d10-d14.bib) |

Not refereed; prepared with assistance from Claude (Anthropic).

## Files

The 627/693 files sit at the top of the folder, beside the 15 December note, because that note's
section "Reproducing the result" names them there. They keep these paths for good. Later codes
are in `data/`.

- `34_8_7_627.txt`, `35_8_7_693.txt`: the first two codes, one word per line.
- `34_8_7_627.cycle.txt`, `35_8_7_693.cycle.txt`: their base words, in the table's
  `$EXEC cycle` format.
- `data/<n>_<d>_<w>_<M>.txt` and `data/<n>_<d>_<w>_<M>.cycle.txt`: all the other codes
  and their base words. `data/35_14_14_165.*` is an earlier, smaller code for
  A(35,14,14), found the same morning and replaced by the 170-word code later that day; it stays
  here so its link keeps working.
- `check_cw.py`: independent checker (Python standard library), two methods that must agree.
- `expand_cycle.py`: rebuilds a code from its base words and compares it with the word list. Since
  26 December 2026 it also handles several cycles that turn together, as in `data/24_10_10_77`.

## Reproduce

Python 3.10 or later, standard library only. From this folder.

Volume 1:

```
python3 -I check_cw.py --method both 34_8_7_627.txt 35_8_7_693.txt \
    data/34_10_8_186.txt data/38_10_8_296.txt data/34_14_14_136.txt
for c in 34_8_7_627 35_8_7_693 data/34_10_8_186 \
    data/38_10_8_296 data/34_14_14_136
do python3 -I expand_cycle.py $c.cycle.txt $c.txt; done
sha256sum 34_8_7_627.txt 35_8_7_693.txt data/34_10_8_186.txt \
    data/38_10_8_296.txt data/34_14_14_136.txt
```

Expected: `ALL PASS`, then `SAME` five times, and the hashes

```
6febdec43d5ece35ac3d400b71201305c7b40330ef67f54203b55838c19f1d5a  34_8_7_627.txt
30fc47439afa3a1bde8de43af2902c3c7efc04ee4726415b0745b4a13d2e5f06  35_8_7_693.txt
743250b05030ca1f059b056a6c2a3bc0f4ea73462d49c55848869abe65d1141c  data/34_10_8_186.txt
9d03a0f88acce3c2946d431438eaf3ac12f03f0b87415ef034fc39781d59cd90  data/38_10_8_296.txt
3c80710e2f9d7e6e9307e35900279782fb79433c3a843f15a2c5486a8eb0e289  data/34_14_14_136.txt
```

Volume 2:

```
python3 -I check_cw.py --method both data/31_6_5_377.txt data/24_10_10_77.txt \
    data/29_10_10_270.txt data/35_14_14_170.txt data/58_6_5_2842.txt
for c in data/31_6_5_377 data/24_10_10_77 data/29_10_10_270 \
    data/35_14_14_170 data/58_6_5_2842
do python3 -I expand_cycle.py $c.cycle.txt $c.txt; done
sha256sum data/31_6_5_377.txt data/24_10_10_77.txt data/29_10_10_270.txt \
    data/35_14_14_170.txt data/58_6_5_2842.txt
```

Expected: `ALL PASS`, then `SAME` five times, and the hashes

```
987f155b0bbd2d9bd6ec8e0b48690b97f23ab2a2b86f47d2dd47f84be640b23d  data/31_6_5_377.txt
139c625c92ba43fc1e44a302cc21de381a90dd12568a75587357481709e2fb56  data/24_10_10_77.txt
ed418115ae8558f64684b5660f43abf78d1e79e22e9b57f8571e00be78d5f8b4  data/29_10_10_270.txt
7ec1c4b923377d3bef50874ccc4a172341a30b74b204046ddfb7ac6d23a9268d  data/35_14_14_170.txt
9fd815d01039c1d2ee7b18e3fc71d53b4546eabf0dda49fdb64aeabb2be22d6f  data/58_6_5_2842.txt
```

## Contact

Kelbo · support@longlight.games · [all projects](../README.md)
