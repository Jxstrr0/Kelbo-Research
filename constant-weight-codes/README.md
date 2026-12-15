# Constant-weight codes

New lower bounds for Andries Brouwer's
[table of binary constant-weight codes](https://aeb.win.tue.nl/codes/Andw.html).
Brouwer added both values to the table on 15 December 2026.

| cell | before | new | upper bound | structure |
|---|---|---|---|---|
| A(34,8,7) | 623 (Por) | **627** | 1175 | 19 orbits of a 33-cycle, 1 fixed position |
| A(35,8,7) | 682 (Por) | **693** | 1445 | 21 orbits of a 33-cycle, 2 fixed positions |

## Papers

| paper | cells | pages | posted | status | files |
|---|---|---|---|---|---|
| A(34,8,7) ≥ 627 and A(35,8,7) ≥ 693: two constant-weight codes with a 33-cycle | A(34,8,7), A(35,8,7) | 8 | 15 Dec 2026 | in Brouwer's table since 15 Dec 2026 (label Joy) | [PDF](kelbo-2026-A34-35-8-7-records.pdf) · [`.tex`](kelbo-2026-A34-35-8-7-records.tex) · [`.bib`](kelbo-2026-A34-35-8-7-records.bib) |

Not refereed; prepared with assistance from Claude (Anthropic).

## Files

These files sit at the top of the folder, beside the paper, because the paper's section
"Reproducing the result" names them there. They keep these paths for good. Files for any later
records will go in `code/` and `data/`.

- `34_8_7_627.txt`, `35_8_7_693.txt`: the codes, one word per line.
- `34_8_7_627.cycle.txt`, `35_8_7_693.cycle.txt`: the base words, in the table's
  `$EXEC cycle` format.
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

## Contact

Kelbo · support@longlight.games · [all projects](../README.md)
