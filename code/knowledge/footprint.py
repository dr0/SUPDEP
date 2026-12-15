"""Knowledge: supplier groups with a cross-body footprint (Section 5.2, Tables E.1 and E.2).

Inputs (dataset/): footprint_by_alternative.parquet (per supplier group and per alternative of the 30, on supplier contracts with positive
remaining value: public bodies served, without the bodies that buy for others; buyer types; value per year) and footprint_groups.csv (the
groups of Table E.1 with their list status: two separate blind readers judged part of the groups (Section 4.4 of the paper; DATA_DICTIONARY.md gives the counts under dataset/footprint_groups.csv); the other listed
groups rest on other judgments and on matching in code (Table B.2)).
A group has a footprint under an alternative when, on supplier contracts with positive remaining value, it serves at least 10 public bodies,
of at least 2 buyer types, with at least £50m a year. Section 4.4 counts the bodies with and without the bodies that buy for others; the
count without them, used here, is the smaller of the two.
Table E.1 holds the groups with a footprint under all 30 alternatives.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path

import pandas as pd

MAIN = "dedupe_none|end_p50|group_main|pfi_in"
THRESHOLDS = dict(main=(10, 50e6), high_value=(10, 100e6), more_bodies=(20, 50e6), low_value=(10, 25e6), fewer_bodies=(5, 50e6))


def load(root: Path) -> dict:
    f = pd.read_parquet(root / "dataset" / "footprint_by_alternative.parquet")
    f["group"] = f["group"].astype(str)
    f["alternative"] = f["alternative"].astype(str)
    g = pd.read_csv(root / "dataset" / "footprint_groups.csv")
    return dict(f=f, groups=g)


def groups_under_all(F: dict, bodies: int = 10, value: float = 50e6) -> list[str]:
    f = F["f"]
    n = f["alternative"].nunique()
    cross = (f["bodies"] >= bodies) & (f["buyer_types"] >= 2) & (f["value_per_year_gbp"] >= value)
    per = f.assign(cross=cross).groupby("group").agg(alts=("alternative", "nunique"), crossing=("cross", "sum"))
    return sorted(per.index[(per["alts"] == n) & (per["crossing"] == n)])


def _cell(main, lo, hi, fmt):
    return f"{fmt(main)} ({fmt(lo)}–{fmt(hi)})"


def table_e1(F: dict) -> list[tuple]:
    """Table E.1's rows without the group name: list status, bodies (range), buyer types, value per year £m (range), near a threshold."""
    f, st = F["f"], F["groups"].set_index("group")
    keep = groups_under_all(F)
    g = f[f["group"].isin(keep)]
    agg = g.groupby("group").agg(bmin=("bodies", "min"), bmax=("bodies", "max"), vmin=("value_per_year_gbp", "min"), vmax=("value_per_year_gbp", "max"))
    m = g[g["alternative"].eq(MAIN)].set_index("group")
    out = []
    for k in keep:
        b, t, v = int(m.at[k, "bodies"]), int(m.at[k, "buyer_types"]), float(m.at[k, "value_per_year_gbp"])
        a = agg.loc[k]
        near = "Yes" if (a.bmin <= 11 or a.vmin <= 55e6) else ""
        status = {"on a list": "On a list", "on neither": "On neither"}.get(str(st.at[k, "list_status"]) if k in st.index else "", "(no reading)")
        out.append((status, _cell(b, int(a.bmin), int(a.bmax), lambda x: f"{x:,}"), str(t), _cell(v / 1e6, a.vmin / 1e6, a.vmax / 1e6, lambda x: f"{x:,.1f}"), near))
    return out


def counts(F: dict) -> dict:
    keep = set(groups_under_all(F))
    g = F["groups"]
    in_file = g[g["group"].isin(keep)]
    rows = table_e1(F)
    return dict(groups=len(keep), groups_file=len(g), same_groups=keep == set(g["group"]),
                on_a_list=int(in_file["list_status"].eq("on a list").sum()), on_neither=int(in_file["list_status"].eq("on neither").sum()),
                cannot_judge=int(in_file["list_status"].eq("cannot judge").sum()), not_judged=len(keep - set(g["group"])),
                on_cabinet_office_list=int(in_file["list"].fillna("").str.contains("Cabinet Office").sum()),
                near_threshold=sum(1 for r in rows if r[4] == "Yes"))


def multiset_equal(got: list[tuple], want: list[tuple]) -> tuple[bool, list, list]:
    cg, cw = Counter(got), Counter(want)
    return cg == cw, list(cg - cw)[:5], list(cw - cg)[:5]
