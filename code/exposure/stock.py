"""Exposure on the stock date: the stock of supplier contracts in force on 31 July 2025, and the figures and tables the paper prints from it.

load() loads the stock (dataset/supplier_contracts.parquet), one row per supplier contract, and monthly_counts_file loads dataset/monthly_counts.csv.
The other public functions take the loaded stock or its values; has_company_number returns a column of flags, and the rest return plain numbers, dicts of numbers or table rows.
Remaining value is the column live_value (pounds; empty or 0 for a contract with no remaining value, and load() reads an empty value as 0). The award month is the month of known_date:
the date by which the pipeline dates the award (Appendix A of the paper), which can be later than the stock date.
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pandas as pd

STOCK_DATE = "2025-07-31"
PORTALS = [("cf", "Contracts Finder"), ("fts", "Find a Tender"), ("ted", "Tenders Electronic Daily"),
           ("pcs", "Public Contracts Scotland"), ("sell2wales", "Sell2Wales")]


def load(root: Path) -> pd.DataFrame:
    s = pd.read_parquet(root / "dataset" / "supplier_contracts.parquet")
    s["remaining"] = pd.to_numeric(s["live_value"], errors="coerce").fillna(0.0)
    s["award_month"] = pd.to_datetime(s["known_date"], errors="coerce").dt.to_period("M")
    return s


def headline(s: pd.DataFrame) -> dict:
    """supplier contracts in force on the stock date and their remaining value (pounds, summed exactly)."""
    return dict(rows=len(s), remaining_value=math.fsum(s["remaining"]))


def with_remaining_value(s: pd.DataFrame) -> int:
    return int((s["remaining"] > 0).sum())


def no_remaining_value(s: pd.DataFrame) -> dict:
    """the contracts in force with no remaining value, by the first reason that applies; records with a value of 0 are dropped before the last reason and counted under none.
    placeholder_supplier counts, as a check, the contracts with remaining value whose supplier is a placeholder or unattributed."""
    z = s[s["remaining"] <= 0]
    out = dict(rows=len(z))
    fw = z["fw_tag"].eq("framework")
    out["framework_places"] = int(fw.sum())
    rest = z[~fw]
    novalue = rest["value_gbp"].isna()                      # no pounds value under the value rules (rules 4 to 7)
    out["value_rules"] = int(novalue.sum())
    rest = rest[~novalue]
    nodate = rest["start_date"].isna() | rest["end_date"].isna()
    out["no_start_or_end"] = int(nodate.sum())
    rest = rest[~nodate]
    out["earlier_no_live_value"] = int(rest["earlier_no_live_value"].astype(bool).sum())
    rest = rest[~rest["earlier_no_live_value"].astype(bool)]
    vzero = rest["value_gbp"].eq(0)
    rest = rest[~vzero]
    out["ends_on_stock_date"] = int(rest["end_date"].eq(STOCK_DATE).sum())
    pos = s[s["remaining"] > 0]
    out["placeholder_supplier"] = int((pos["unit_excluded"].astype(bool) | pos["group_id"].eq("unattributed")).sum())
    return out


def second_part_share(s: pd.DataFrame) -> float:
    """share of remaining value in the second part of the collection (Appendix A): every batch but the first part's (first_part_cf_fts_ted)."""
    return math.fsum(s.loc[s["batch"] != "first_part_cf_fts_ted", "remaining"]) / math.fsum(s["remaining"])


def award_month_rows(s: pd.DataFrame, portal: str, month: str) -> int:
    return int(((s["source"] == portal) & (s["award_month"] == pd.Period(month, "M"))).sum())


def monthly_counts(s: pd.DataFrame) -> list[tuple]:
    """the monthly counts of Appendix A: per portal and award month, the supplier contracts in force on the stock date and their
    remaining value (pounds, to the penny), sorted by portal code, then month."""
    g = s.dropna(subset=["award_month"]).groupby(["source", "award_month"])
    out = []
    for (portal, month), p in g:
        out.append((portal, str(month), len(p), round(math.fsum(p["remaining"]), 2)))
    return sorted(out, key=lambda r: (r[0], r[1]))


def monthly_counts_file(root: Path) -> list[tuple]:
    m = pd.read_csv(root / "dataset" / "monthly_counts.csv", dtype={"portal": str, "month": str})
    return sorted(((r.portal, r.month, int(r.contracts_in_force_2025_07_31), round(float(r.remaining_value_gbp), 2)) for r in m.itertuples()),
                  key=lambda r: (r[0], r[1]))


def benford_mad(values) -> float:
    """mean absolute deviation of the first digits of the positive values from Benford's law."""
    v = np.asarray(values, dtype=float)
    v = v[v > 0]
    first = np.floor(v / 10 ** np.floor(np.log10(v))).astype(int)
    observed = np.bincount(first, minlength=10)[1:10] / len(first)
    expected = np.log10(1 + 1 / np.arange(1, 10))
    return float(np.abs(observed - expected).mean())


def has_company_number(s: pd.DataFrame) -> pd.Series:
    return s["supplier_company_number"].fillna("").astype(str).str.strip() != ""


def company_number_shares(s: pd.DataFrame) -> dict:
    c = has_company_number(s)
    return dict(row_share=float(c.mean()), value_share=math.fsum(s.loc[c, "remaining"]) / math.fsum(s["remaining"]))


def _bn(v: float) -> str:
    return f"£{v / 1e9:.2f}bn"


def table_a1(s: pd.DataFrame) -> list[list[str]]:
    """Table A.1 without its last column (the share with a publication date from the portal, which needs the publication dates; they are not in this repository)."""
    rows = []
    for code, name in PORTALS:
        p = s[s["source"] == code]
        m = p["award_month"].dropna()
        rows.append([name, f"{m.min().strftime('%b %Y')} to {m.max().strftime('%b %Y')}", f"{len(p):,}", _bn(math.fsum(p["remaining"]))])
    rows.append(["All portals", "", f"{len(s):,}", _bn(math.fsum(s["remaining"]))])
    return rows


def _m(v: float) -> str:
    x = v / 1e6
    return f"{x:.1f}" if x < 1 else f"{x:,.0f}"


def table_a2(s: pd.DataFrame) -> list[list[str]]:
    """Table A.2: remaining value in £m with the number of supplier contracts in brackets, by year of award and portal."""
    y = s["award_month"].dt.year
    rows = []
    for year in sorted(y.dropna().unique()):
        row = [str(int(year))]
        for code, _ in PORTALS:
            p = s[(y == year) & (s["source"] == code)]
            row.append(f"{_m(math.fsum(p['remaining']))} ({len(p):,})" if len(p) else "")
        rows.append(row)
    return rows


def table_a3(s: pd.DataFrame) -> list[list[str]]:
    """Table A.3: shares of supplier contracts and of remaining value with a company number, by portal."""
    rows = []
    for code, name in PORTALS + [(None, "All portals")]:
        p = s if code is None else s[s["source"] == code]
        sh = company_number_shares(p)
        rows.append([name, f"{sh['row_share'] * 100:.1f}%", f"{sh['value_share'] * 100:.1f}%"])
    return rows
