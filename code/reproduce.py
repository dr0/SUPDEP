"""Reproduce the paper's figures from this repository's files and check each against the registered values the paper prints.

    python code/reproduce.py

One command, offline. It opens dataset/, validation/ratings/ and expected_outputs/ (and the retrieval manifest in code/fetch/), recomputes
the figures of KEYS below, takes the bridge-line figures from the recorded bridge (dataset/bridge_steps.json), compares each with its registered value
(expected_outputs/printed_figures.csv or checked_figures.csv) and each table with its printed table (expected_outputs/table_*.csv; the monthly counts with dataset/monthly_counts.csv), prints one line per check and "N/N checks passed", and exits with code 1 on any failure. It writes no file.
The printed figures it does not check by their own key are listed, each with its reason, in docs/coverage.md.
"""
from __future__ import annotations

import re
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))

from checks import compare
from exposure import stock
from fetch import fetch_inputs
from knowledge import concentration, footprint, ratings
from rules import bridge

NRV = "stock_and_cases.b.no_remaining_value."


def _c(path: str):
    """a concentration figure from concentration.figures() by its path ("tails.top_50.k")."""
    def get(c):
        d = c["conc"]
        for p in path.split("."):
            d = d[p]
        return d
    return get


# key -> how its figure is computed (c holds the loaded inputs and the computed parts)
KEYS = {
    "headline_stock.in_force.best.rows": lambda c: c["head"]["rows"],
    "headline_stock.in_force.best.live": lambda c: c["head"]["remaining_value"],
    "headline_stock.in_force.mech.rows": lambda c: bridge.mechanical(c["B"])["rows"],
    "headline_stock.in_force.mech.live": lambda c: bridge.mechanical(c["B"])["remaining_value"],
    "paper.kappa_rows_point.N": lambda c: stock.with_remaining_value(c["s"]),
    "consistency_checks.kappa_base.rows.N": lambda c: stock.with_remaining_value(c["s"]),
    NRV + "rows": lambda c: c["nrv"]["rows"],
    NRV + "framework_places.rows": lambda c: c["nrv"]["framework_places"],
    NRV + "value_rules.rows": lambda c: c["nrv"]["value_rules"],
    NRV + "no_start_or_end.rows": lambda c: c["nrv"]["no_start_or_end"],
    NRV + "earlier_no_live_value.rows": lambda c: c["nrv"]["earlier_no_live_value"],
    NRV + "ends_on_stock_date.rows": lambda c: c["nrv"]["ends_on_stock_date"],
    NRV + "placeholder_supplier.rows": lambda c: c["nrv"]["placeholder_supplier"],
    "assumption_share.new_batches.share": lambda c: stock.second_part_share(c["s"]),
    "appendix.A.ted.month_2024_01.rows": lambda c: stock.award_month_rows(c["s"], "ted", "2024-01"),
    "appendix.A.ted.month_2025_03.rows": lambda c: stock.award_month_rows(c["s"], "ted", "2025-03"),
    "limitation_checks.benford.mad_all": lambda c: stock.benford_mad(c["s"]["remaining"]),
    "limitation_checks.benford.mad_ted": lambda c: stock.benford_mad(c["s"].loc[c["s"]["source"] == "ted", "remaining"]),
    "paper.company_number.all_rows.row_share": lambda c: stock.company_number_shares(c["s"])["row_share"],
    "paper.company_number.all_rows.value_share": lambda c: stock.company_number_shares(c["s"])["value_share"],
    "list_status_readers.ls_all.groups": lambda c: c["fc"]["groups"],
    "paper.footprint_onlist.best": lambda c: c["fc"]["on_a_list"],
    "paper.footprint_offlist.best": lambda c: c["fc"]["on_neither"],
    "paper.footprint.headline.on_list": lambda c: c["fc"]["on_a_list"],
    "paper.footprint.headline.cannot_judge": lambda c: c["fc"]["cannot_judge"],
    "paper.footprint.headline.not_judged": lambda c: c["fc"]["not_judged"],
    "paper.footprint_unjudged.best": lambda c: c["fc"]["not_judged"] + c["fc"]["cannot_judge"],
    "claim2.listed": lambda c: c["fc"]["on_a_list"],
    "claim2.listed_cabinet_office": lambda c: c["fc"]["on_cabinet_office_list"],
    "paper.footprint_groups_high_value.best": lambda c: len(footprint.groups_under_all(c["F"], *footprint.THRESHOLDS["high_value"])),
    "paper.footprint_groups_more_bodies.best": lambda c: len(footprint.groups_under_all(c["F"], *footprint.THRESHOLDS["more_bodies"])),
    "paper.footprint_groups_low_value.best": lambda c: len(footprint.groups_under_all(c["F"], *footprint.THRESHOLDS["low_value"])),
    "paper.footprint_groups_fewer_bodies.best": lambda c: len(footprint.groups_under_all(c["F"], *footprint.THRESHOLDS["fewer_bodies"])),
    "release.retrieval_files": lambda c: c["man"]["files"],
    "release.page_hash_only": lambda c: c["man"]["hash_only"],
    "release.hash_only.fts": lambda c: c["man"]["hash_only_fts"],
    "release.hash_only.ted": lambda c: c["man"]["hash_only_ted"],
    # concentration (Section 5.1, Appendix C, Figure 3): over the paper's supplier groups (group_id) and over supplier contracts
    "consistency_checks.kappa_base.groups.N": _c("groups"),
    "kappa_100.N": _c("groups"),
    "paper.top_percentile_share.best": _c("top_1pct_share"),
    "paper.top_percentile_share.best.groups": _c("top_1pct_n"),
    "paper.top_ten_share.best": _c("top_10_share"),
    "single.top_10.without_largest_group_pct": lambda c: 100 * c["conc"]["next_10_share_without_largest"],
    "kappa_checks.stock_frame.kappa_m1_exact_same_m_30": _c("kappa_exact_m1"),
    "kappa_checks.stock_frame.boot_exact_m1.lo": _c("kappa_exact_m1_lo"),
    "kappa_checks.stock_frame.boot_exact_m1.hi": _c("kappa_exact_m1_hi"),
    **{f"kappa_checks.stock_frame.{t}.{f}": _c(f"tails.{t}.{f}") for t in ("top_5pct", "top_50") for f in ("k", "tie_share", "hill_survival_index", "hill_se", "density_alpha")},
    "kappa_checks.line.registered.alpha_3": _c("lines_groups.alpha3"),
    "kappa_checks.line.registered.alpha_4": _c("lines_groups.alpha4"),
    "paper.kappa_rows_point.kappa": _c("rows.kappa"),
    "paper.kappa_rows_point.kappa_lo": _c("rows.kappa_lo"),
    "paper.kappa_rows_point.kappa_hi": _c("rows.kappa_hi"),
    "paper.kappa_rows_point.line_alpha3": _c("lines_rows.alpha3"),
    "paper.kappa_rows_point.line_alpha4": _c("lines_rows.alpha4"),
    "kappa_rows_100.mean": _c("rows.seeds_mean"),
    "kappa_rows_100.min": _c("rows.seeds_min"),
    "kappa_rows_100.max": _c("rows.seeds_max"),
    "kappa_100.every_seed_above_alpha3": _c("kappa_seeds.every_seed_above_alpha3"),
}
BRIDGE_KEY = re.compile(r"^bridge\.(?P<line>[^.]+)\.(?P<f>rows|change)$")
TABLES = ("table_A1", "table_A2", "table_A3", "monthly_counts", "table_B1", "table_E1", "table_E3", "table_E4")
NAMES = {"table_A1": "Table A.1", "table_A2": "Table A.2", "table_A3": "Table A.3", "monthly_counts": "Appendix A monthly counts",
         "table_B1": "Table B.1", "table_E1": "Table E.1", "table_E3": "Table E.3", "table_E4": "Table E.4"}


def key_checks(printed: dict) -> list[str]:
    """the keys this script checks: those of KEYS, recomputed from the data files (the two keys of the mechanical figure come from the recorded bridge), and every bridge-line key (Table B.1's lines, taken
    from the bridge the pipeline recorded, dataset/bridge_steps.json)."""
    return [k for k in printed if k in KEYS or BRIDGE_KEY.match(k)]


def bridge_key_value(B, k):
    m = BRIDGE_KEY.match(k)
    x = bridge.line(B, m["line"])
    if x is None:                               # a line the file does not hold fails; it is not read as 0
        raise KeyError(f"bridge line {m['line']} is not in dataset/bridge_steps.json")
    return x[m["f"]]


def tables(c) -> dict:
    exp = {t: compare.expected_table(ROOT, t) for t in TABLES if t != "monthly_counts"}
    out = {}
    table_a1_rows = stock.table_a1(c["s"])
    out["table_A1"] = (table_a1_rows == [r[:4] for r in exp["table_A1"]], f"{len(table_a1_rows)} rows (the publication-date column is not recomputed)")
    for t, got in (("table_A2", stock.table_a2(c["s"])), ("table_A3", stock.table_a3(c["s"])), ("table_B1", bridge.table_b1(c["B"]))):
        diff = [i + 1 for i, (g, w) in enumerate(zip(got, exp[t])) if g != w]
        out[t] = (len(got) == len(exp[t]) and not diff, f"{len(got)} rows, {len(exp[t])} printed" + (f", rows differing: {diff[:10]}" if diff else ""))
    mc, mf = stock.monthly_counts(c["s"]), stock.monthly_counts_file(ROOT)
    diff = [i + 1 for i, (g, w) in enumerate(zip(mc, mf)) if g != w]
    out["monthly_counts"] = (len(mc) == len(mf) and not diff, f"{len(mc)} portal months from the stock, {len(mf)} in dataset/monthly_counts.csv"
                             + (f", rows differing: {diff[:10]}" if diff else ""))
    table_e1_rows = footprint.table_e1(c["F"])
    ok, only_got, only_want = footprint.multiset_equal(table_e1_rows, [tuple(r[1:]) for r in exp["table_E1"]])
    ok = ok and c["fc"]["same_groups"]
    out["table_E1"] = (ok, f"{len(table_e1_rows)} groups, {len(exp['table_E1'])} printed, the same groups as dataset/footprint_groups.csv: {c['fc']['same_groups']}"
                       + (f"; only recomputed {only_got}; only printed {only_want}" if not ok else ""))
    table_e3_rows = ratings.table_e3_models(c["R"])
    printed_models = [[r[0]] + r[2:] for r in exp["table_E3"]]
    out["table_E3"] = (table_e3_rows == printed_models, f"{len(table_e3_rows)} claims, the five models' columns (the expert's column is not recomputed)")
    sp = ratings.spreads(c["R"])
    printed_spreads = [r[4] for r in exp["table_E4"] if r[4]]
    out["table_E4"] = (sp == printed_spreads, f"the spread of the five model ratings for {len(sp)} claims (the comparison with the expert is not recomputed)")
    return out


def main() -> int:
    started = time.time()
    printed = {**compare.checked_figures(ROOT), **compare.printed_figures(ROOT)}   # the figures the paper prints and the others this script checks
    s = stock.load(ROOT)
    B = bridge.load(ROOT)
    F = footprint.load(ROOT)
    c = dict(s=s, B=B, F=F, head=stock.headline(s), nrv=stock.no_remaining_value(s), fc=footprint.counts(F),
             man=fetch_inputs.manifest_counts(fetch_inputs.rows_of()), R=ratings.load(ROOT), conc=concentration.figures(s, "group_id"))
    results = []
    for k in key_checks(printed):
        r = printed[k]
        try:
            got = KEYS[k](c) if k in KEYS else bridge_key_value(B, k)
            ok = got is not None and compare.same(got, r["value"], r["unit"])
        except Exception as e:
            got, ok = f"error: {type(e).__name__}: {e}", False
        results.append((ok, k, f"got {got}; registered {r['value']} (printed {r['display']})"))
    missing = [k for k in KEYS if k not in printed]
    for k in missing:
        results.append((False, k, "not in expected_outputs/printed_figures.csv or checked_figures.csv"))
    for t, (ok, detail) in tables(c).items():
        results.append((ok, NAMES[t], detail))
    for ok, name, detail in results:
        print(("PASS " if ok else "FAIL ") + name + ": " + detail)
    n_ok = sum(ok for ok, _, _ in results)
    print(f"{n_ok}/{len(results)} checks passed ({time.time() - started:.0f} s)")
    return 0 if n_ok == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
