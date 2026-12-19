# Constant-weight codes

New lower bounds for Andries Brouwer's
[table of binary constant-weight codes](https://aeb.win.tue.nl/codes/Andw.html).
Brouwer added the first two values to the table on 15 December 2026. The other five were found
on 16 December 2026 and posted here the same day. Three of them were sent to the table on
18 December 2026 and Brouwer added them the same day; one of those, A(34,14,14), has since been
superseded by a larger code from another contributor. The other two were not sent, because by
then the table already listed larger codes from others. Every code here is still a valid code
with the stated parameters. Status as read on the live table on 19 December 2026, 18:23 UTC
(times UTC):

| cell | before | new | upper bound | structure | found | sent to the table | status (19 Dec 2026) |
|---|---|---|---|---|---|---|---|
| A(34,8,7) | 623 (Por) | **627** | 1175 | 19 orbits of a 33-cycle, 1 fixed position | 15 Dec, 20:35 | 15 Dec, 20:59 | in the table since 15 Dec (Joy) |
| A(35,8,7) | 682 (Por) | **693** | 1445 | 21 orbits of a 33-cycle, 2 fixed positions | 15 Dec, 21:08 | 15 Dec, 21:46 | in the table since 15 Dec (Joy) |
| A(34,10,8) | 181 (g) | **186** | 620 | 6 orbits of a 31-cycle, 3 fixed positions | 16 Dec, 01:57 | 18 Dec, 13:01 | in the table since 18 Dec (Joy) |
| A(38,10,8) | 293 (Pr) | **296** | 926 | 8 orbits of a 37-cycle, 1 fixed position | 16 Dec, 02:33 | 18 Dec, 13:01 | in the table since 18 Dec (Joy) |
| A(29,10,10) | 266 (g) | **270** | 1090 | 10 orbits of a 27-cycle, 2 fixed positions | 16 Dec, 02:37 | not sent | superseded before sending: 276 (She), seen 18 Dec |
| A(34,14,14) | 132 (E) | **136** | none shown | 4 orbits of a 34-cycle | 16 Dec, 14:53 | 18 Dec, 13:01 | in the table on 18 Dec (Joy); superseded: 150 (Por), seen 19 Dec |
| A(35,14,14) | 164 (Bo) | **170** | none shown | 5 orbits of a 34-cycle, 1 fixed position | 16 Dec, 16:34 | not sent | superseded before sending: 184 (Por), seen 18 Dec; now 242 (Por), seen 19 Dec |

"Seen" is the day we first read the larger value on the live page, not the day it was added there.

## Papers

| paper | cells | pages | posted | status | files |
|---|---|---|---|---|---|
| A(34,8,7) ≥ 627 and A(35,8,7) ≥ 693: two constant-weight codes with a 33-cycle | A(34,8,7), A(35,8,7) | 8 | 15 Dec 2026 | in Brouwer's table since 15 Dec 2026 (label Joy) | [PDF](kelbo-2026-A34-35-8-7-records.pdf) · [`.tex`](kelbo-2026-A34-35-8-7-records.tex) · [`.bib`](kelbo-2026-A34-35-8-7-records.bib) |
| Five constant-weight codes with one long cycle | A(34,10,8), A(38,10,8), A(29,10,10), A(34,14,14), A(35,14,14) | 8 | 16 Dec 2026; status updated 19 Dec 2026 | two in Brouwer's table since 18 Dec 2026 (label Joy); A(34,14,14) added 18 Dec, since superseded; the other two superseded before sending | [PDF](kelbo-2026-cw-records-d10-d14.pdf) · [`.tex`](kelbo-2026-cw-records-d10-d14.tex) · [`.bib`](kelbo-2026-cw-records-d10-d14.bib) |

Not refereed; prepared with assistance from Claude (Anthropic).

## Files

The 627/693 files sit at the top of the folder, beside the first paper, because that paper's
section "Reproducing the result" names them there. They keep these paths for good. Later codes
are in `data/`.

- `34_8_7_627.txt`, `35_8_7_693.txt`: the first two codes, one word per line.
- `34_8_7_627.cycle.txt`, `35_8_7_693.cycle.txt`: their base words, in the table's
  `$EXEC cycle` format.
- `data/<n>_<d>_<w>_<M>.txt` and `data/<n>_<d>_<w>_<M>.cycle.txt`: the five codes of the
  16 December paper and their base words. `data/35_14_14_165.*` is an earlier, smaller code for
  A(35,14,14), found the same morning and replaced by the 170-word code later that day; it stays
  here so its link keeps working.
- `check_cw.py`: independent checker (Python standard library), two methods that must agree.
- `expand_cycle.py`: rebuilds a code from its base words and compares it with the word list.

## Reproduce

Python 3.10 or later, standard library only. From this folder:

```
python3 -I check_cw.py --method both 34_8_7_627.txt 35_8_7_693.txt
python3 -I expand_cycle.py 34_8_7_627.cycle.txt 34_8_7_627.txt
python3 -I expand_cycle.py 35_8_7_693.cycle.txt 35_8_7_693.txt
sha256sum 34_8_7_627.txt 35_8_7_693.txt
```

Expected: `ALL PASS`, then `SAME` twice, and the hashes

```
6febdec43d5ece35ac3d400b71201305c7b40330ef67f54203b55838c19f1d5a  34_8_7_627.txt
30fc47439afa3a1bde8de43af2902c3c7efc04ee4726415b0745b4a13d2e5f06  35_8_7_693.txt
```

For the five codes of the 16 December paper:

```
python3 -I check_cw.py --method both data/34_10_8_186.txt data/38_10_8_296.txt \
    data/29_10_10_270.txt data/34_14_14_136.txt data/35_14_14_170.txt
for c in 34_10_8_186 38_10_8_296 29_10_10_270 34_14_14_136 35_14_14_170
do python3 -I expand_cycle.py data/$c.cycle.txt data/$c.txt; done
cd data && sha256sum 34_10_8_186.txt 38_10_8_296.txt 29_10_10_270.txt 34_14_14_136.txt 35_14_14_170.txt
```

Expected: `ALL PASS`, then `SAME` five times, and the hashes

```
743250b05030ca1f059b056a6c2a3bc0f4ea73462d49c55848869abe65d1141c  34_10_8_186.txt
9d03a0f88acce3c2946d431438eaf3ac12f03f0b87415ef034fc39781d59cd90  38_10_8_296.txt
ed418115ae8558f64684b5660f43abf78d1e79e22e9b57f8571e00be78d5f8b4  29_10_10_270.txt
3c80710e2f9d7e6e9307e35900279782fb79433c3a843f15a2c5486a8eb0e289  34_14_14_136.txt
7ec1c4b923377d3bef50874ccc4a172341a30b74b204046ddfb7ac6d23a9268d  35_14_14_170.txt
```

## Contact

Kelbo · support@longlight.games · [all projects](../README.md)
