#!/usr/bin/env python3
"""Census 2021 tabulations for "Polarization, Not Revival" (Kelbo, December 2026).

Reads Statistics Canada table 98-10-0342-01 (Religion by visible minority and
generation status, Census of Population 2021) and writes the paper's tables:

  table_age_gender_canada.csv        no religion by age and gender, Canada (Table 1)
  table_gap_by_generation.csv        gender gap by generation and age, by province (Tables 3)
  table_composition_by_province.csv  generation composition, ages 15-24 and 25-34 (Tables 2, 4)
  table_margins_15_24.csv            approximate 95% bounds, ages 15-24
  fig_gender_gap.png                 Figure 1

Usage:
  Download https://www150.statcan.gc.ca/n1/tbl/csv/98100342-eng.zip (about 270 MB,
  3.7 GB unzipped), then run
      python3 census_tabulations.py 98100342-eng.zip OUTPUT_FOLDER
Needs pandas and matplotlib. Takes about 30 seconds on a laptop.
"""
import sys
import zipfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

GEOS = {"Canada", "Newfoundland and Labrador", "Prince Edward Island", "Nova Scotia",
        "New Brunswick", "Quebec", "Ontario", "Manitoba", "Saskatchewan", "Alberta",
        "British Columbia"}
CMA_PREFIXES = ("Regina", "Saskatoon")
REL = {"Total - Religion": "tot", "No religion and secular perspectives": "none",
       "Christian": "chr", "Catholic": "cath"}
ALL_GEN = "Total - Generation status"
GENS = {ALL_GEN: "All", "First generation": "1st", "Second generation": "2nd",
        "Third generation or more": "3rd+"}
AGES = ["15 to 24 years", "25 to 34 years", "35 to 44 years", "45 to 54 years",
        "55 to 64 years", "65 years and over"]
AGES_T1 = ["15 to 19 years", "20 to 24 years", "15 to 24 years"] + AGES[1:] + ["Total - Age"]


def load(zip_path):
    cols = ["GEO", "Generation status (4)", "Age (15C)", "Gender (3)", "Statistics (3)",
            "Religion (168)", "Visible minority (15):Total - Visible minority[1]"]
    parts = []
    with zipfile.ZipFile(zip_path) as z, z.open("98100342.csv") as fh:
        for ch in pd.read_csv(fh, usecols=cols, chunksize=2_000_000, dtype=str):
            keep = ch["GEO"].isin(GEOS) | ch["GEO"].str.startswith(CMA_PREFIXES)
            parts.append(ch[keep & ch["Religion (168)"].isin(REL)])
    df = pd.concat(parts)
    df.columns = ["geo", "gen", "age", "gender", "stat", "rel", "value"]
    df["gender"] = df["gender"].str.replace(r"\[\d+\]", "", regex=True).str.strip()
    df["stat"] = df["stat"].str.strip()
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    return df


def shares(df):
    d = df[df["stat"] == "Count"].copy()
    d["r"] = d["rel"].map(REL)
    w = d.pivot_table(index=["geo", "gen", "age", "gender"], columns="r",
                      values="value", aggfunc="sum").reset_index()
    for c in ["none", "chr", "cath"]:
        w["p_" + c] = 100 * w[c] / w["tot"]
    return w


def gap_table(w, geo):
    s = w[(w.geo == geo) & w.age.isin(AGES) & w.gen.isin(GENS)]
    p = s.pivot_table(index=["gen", "age"], columns="gender", values="p_none")
    g = (p["Men+"] - p["Women+"]).unstack(0).reindex(AGES)[list(GENS)]
    return g.rename(columns=GENS).round(1)


def main(zip_path, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    df = load(zip_path)
    w = shares(df)

    # Table 1: no religion by age and gender, Canada
    t1 = w[(w.geo == "Canada") & (w.gen == ALL_GEN) & w.age.isin(AGES_T1)]
    t1 = t1.pivot_table(index="age", columns="gender", values="p_none").reindex(AGES_T1)
    t1["gap"] = t1["Men+"] - t1["Women+"]
    t1.round(1).to_csv(out / "table_age_gender_canada.csv")

    # Table 3: gender gap by generation and age
    provs = ["Canada", "Saskatchewan", "Alberta", "Manitoba", "Ontario", "Quebec",
             "British Columbia"]
    gaps = {g: gap_table(w, g) for g in provs}
    rows = []
    for g, t in gaps.items():
        t = t.copy()
        t.insert(0, "geo", g)
        rows.append(t.reset_index())
    pd.concat(rows).to_csv(out / "table_gap_by_generation.csv", index=False)

    # Tables 2 and 4: composition by generation
    geos = ["Canada", "Quebec", "Ontario", "Manitoba", "Saskatchewan", "Alberta",
            "British Columbia", "Regina (CMA), Sask.", "Saskatoon (CMA), Sask."]
    comp = []
    for g in geos:
        for a in ["15 to 24 years", "25 to 34 years"]:
            s = w[(w.geo == g) & (w.age == a) & (w.gender == "Total - Gender")].set_index("gen")
            tot = s.loc[ALL_GEN, "tot"]
            aff = tot - s.loc[ALL_GEN, "none"]
            f, sec = s.loc["First generation"], s.loc["Second generation"]
            comp.append({
                "geo": g, "age": a,
                "none_all": s.loc[ALL_GEN, "p_none"],
                "none_1st": f["p_none"], "none_2nd": sec["p_none"],
                "none_3rd": s.loc["Third generation or more", "p_none"],
                "share_1st2nd": 100 * (f["tot"] + sec["tot"]) / tot,
                "share_aff_1st2nd": 100 * ((f["tot"] - f["none"]) + (sec["tot"] - sec["none"])) / aff,
                "chr_3rd": s.loc["Third generation or more", "p_chr"],
                "cath_all": s.loc[ALL_GEN, "p_cath"],
                "nonchr_all": 100 * (tot - s.loc[ALL_GEN, "none"] - s.loc[ALL_GEN, "chr"]) / tot,
            })
    pd.DataFrame(comp).round(1).to_csv(out / "table_composition_by_province.csv", index=False)

    # Approximate 95% bounds for the share with no religion, ages 15-24:
    # Statistics Canada's bounds on the count, divided by the cell total.
    marg = []
    for g in ["Canada", "Saskatchewan", "Alberta", "Manitoba", "Regina (CMA), Sask.",
              "Saskatoon (CMA), Sask."]:
        for gen in [ALL_GEN, "Third generation or more"]:
            for gd in ["Men+", "Women+"]:
                s = df[(df.geo == g) & (df.gen == gen) & (df.age == "15 to 24 years")
                       & (df.gender == gd)]
                n = s[s.rel == "No religion and secular perspectives"].set_index("stat")["value"]
                t = s[s.rel == "Total - Religion"].set_index("stat")["value"]["Count"]
                lo = n[[k for k in n.index if "lower" in k][0]]
                hi = n[[k for k in n.index if "upper" in k][0]]
                marg.append({"geo": g, "gen": gen, "gender": gd,
                             "p_none": round(100 * n["Count"] / t, 1),
                             "lo": round(100 * lo / t, 1), "hi": round(100 * hi / t, 1)})
    pd.DataFrame(marg).to_csv(out / "table_margins_15_24.csv", index=False)

    # Figure 1
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False, "legend.frameon": False,
                         "legend.fontsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
                         "savefig.dpi": 400, "savefig.bbox": "tight"})
    fig, ax = plt.subplots(figsize=(6.5, 3.0))
    x = np.arange(len(AGES))
    series = [("Canada", "All", "Canada, all", "#1f4e79", "-", "o"),
              ("Canada", "3rd+", "Canada, 3rd+ gen.", "#1f4e79", "--", "s"),
              ("Saskatchewan", "All", "Saskatchewan, all", "#b35806", "-", "o"),
              ("Saskatchewan", "3rd+", "Saskatchewan, 3rd+ gen.", "#b35806", "--", "s")]
    for geo, col, lab, c, ls, mk in series:
        ax.plot(x, gaps[geo][col].values, color=c, ls=ls, marker=mk, ms=4, lw=1.4,
                label=lab, mfc=c if ls == "-" else "white")
    ax.axhline(0, color="#6B6B6B", lw=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels(["15–24", "25–34", "35–44", "45–54", "55–64", "65+"])
    ax.set_xlabel("Age group (Census 2021)")
    ax.set_ylabel("Men minus women,\nno religion (points)")
    ax.set_title("The gender gap in no religion nearly vanishes among 15–24-year-olds",
                 loc="left", fontsize=9)
    ax.legend(loc="lower right", ncol=2)
    ax.set_ylim(-1.5, 11)
    ax.margins(x=0.04)
    fig.savefig(out / "fig_gender_gap.png")
    print("wrote tables and figure to", out)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
