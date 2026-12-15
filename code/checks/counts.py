"""Counts that README.md and docs/coverage.md state, each computed from the released files and from reproduce.py's own code. The script prints them; it does not compare them with those texts.

    python code/checks/counts.py

Prints one line per count: its name and its value.
"""
import ast
import csv
import inspect
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
sys.dont_write_bytecode = True   # as reproduce.py: no __pycache__ in the repository

import pandas as pd

import reproduce

# A printed figure counts as checked when reproduce.py checks it by its key, by the cell of a table it compares, or as the same computation
# under another key: SAME maps the printed figure's key to the key under which reproduce.py checks that computation. docs/coverage.md
# lists the others; its section "Figures whose inputs are in this repository" (INPUTS_HERE below) lists those whose inputs are files of this repository, with the files.
SAME = {
    "paper.footprint_groups.best": "list_status_readers.ls_all.groups",
    "paper.field_share.rows": "headline_stock.in_force.best.rows",
    "mech.value": "headline_stock.in_force.mech.live",
    "independent.totals.mech.value.ours": "headline_stock.in_force.mech.live",
    "independent.totals.mech.rows.ours": "headline_stock.in_force.mech.rows",
    "whole_million.base_rows": "paper.kappa_rows_point.N",
    "decision_test.eligible_groups": "consistency_checks.kappa_base.groups.N",
    "paper.cal_project.alpha_3.5.line3_used": "kappa_checks.line.registered.alpha_3",
    "paper.cal_project.alpha_3.5.line4_used": "kappa_checks.line.registered.alpha_4",
    "paper.cal_project.alpha_3.5.n": "consistency_checks.kappa_base.groups.N",
    "kappa_rows_100.line_alpha3": "paper.kappa_rows_point.line_alpha3",
    "kappa_rows_100.line_alpha4": "paper.kappa_rows_point.line_alpha4",
}
INPUTS_HERE = "Figures whose inputs are in this repository"


def reads_bridge_code(code) -> bool:
    """True where a code object of reproduce.py, or one nested in it, calls the bridge module or takes the loaded bridge c["B"]."""
    return ("bridge" in code.co_names or "B" in code.co_consts
            or any(reads_bridge_code(x) for x in code.co_consts if inspect.iscode(x)))


def reads_bridge(k) -> bool:
    """a single figure that reproduce.py takes from the bridge the pipeline recorded (dataset/bridge_steps.json): a bridge-line key, or a key
    whose function in reproduce.KEYS calls the bridge module or takes the loaded bridge, as its own code shows."""
    return bool(reproduce.BRIDGE_KEY.match(k)) or (k in reproduce.KEYS and reads_bridge_code(reproduce.KEYS[k].__code__))


def _takes_bridge(node) -> bool:
    return isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant) and node.slice.value == "B"


def bridge_tables() -> set:
    """the table checks of reproduce.tables() that take the loaded bridge c["B"]: each check is a tuple (name, computation) in its source."""
    tree = ast.parse(inspect.getsource(reproduce.tables))
    out, inside = set(), set()
    for node in ast.walk(tree):
        if (isinstance(node, ast.Tuple) and node.elts and isinstance(node.elts[0], ast.Constant) and node.elts[0].value in reproduce.TABLES):
            hits = [n for n in ast.walk(node) if _takes_bridge(n)]
            if hits:
                out.add(node.elts[0].value)
                inside |= {id(n) for n in hits}
    every = {id(n) for n in ast.walk(tree) if _takes_bridge(n)}
    assert every == inside, "a use of the bridge in reproduce.tables() outside a (name, computation) pair"
    return out


def rows(p):
    with open(p, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def table(name):
    with open(ROOT / "expected_outputs" / f"{name}.csv", encoding="utf-8", newline="") as fh:
        return list(csv.reader(fh))


def checked_otherwise(printed, by_key, checked):
    """the figures reproduce.py checks through a table or under another key, not by their own key: a key that printed_numbers.csv gives to a
    table cell that a table check of reproduce.py compares (its table_check is set), and each figure of SAME whose other key reproduce.py
    checks by its key, with the same registered value; the figures checked by key are left out."""
    pn = rows(ROOT / "expected_outputs/printed_numbers.csv")
    out = {r["key"] for r in pn if r["kind"] == "table cell" and r["key"] and r["table_check"]}
    val = {r["key"]: r["value"] for r in printed}
    reg = {**{r["key"]: r["value"] for r in checked}, **val}
    for k, o in SAME.items():
        # the other key is one reproduce.py checks by its key (KEYS), registered (printed or checked) with the same value
        if k in val and o in reproduce.KEYS and o in reg and float(reg[o]) == float(val[k]):
            if k == "paper.footprint_groups.best":
                assert float(val[k]) == len(table("table_E1")) - 1, "Table E.1's printed groups"
            out.add(k)
    return out - by_key


def inputs_here(printed, by_key, other):
    """the number of figures that docs/coverage.md's section INPUTS_HERE lists: figures of printed_figures.csv that reproduce.py does not check, whose
    inputs are files of this repository (the section names the files of each)"""
    lines = (ROOT / "docs/coverage.md").read_text(encoding="utf-8").split("\n")
    i = lines.index("## " + INPUTS_HERE)
    keys = []
    for line in lines[i + 1:]:
        if line.startswith("## "):
            break
        m = re.match(r"^\| `([^`]+)` \|", line)
        if m:
            keys.append(m.group(1))
    names = {r["key"] for r in printed}
    assert len(set(keys)) == len(keys) and set(keys) <= names - by_key - other, "the section lists a figure that is checked or not printed"
    return len(keys)


def printed_numbers(rec):
    """the numbers the paper prints, as expected_outputs/printed_numbers.csv lists them (each figure of the text that is bound to a
    key, one row per figure and place, and each table cell that holds a digit), and how code/reproduce.py checks them. A number is checked when
    reproduce.py checks its key or compares its cell in a table check. It is recomputed when one of those checks computes it from the data
    files, and taken from the recorded bridge (dataset/bridge_steps.json) when every check that covers it takes the bridge."""
    pn = rows(ROOT / "expected_outputs/printed_numbers.csv")
    tables = set(reproduce.NAMES.values())
    br_tables = {reproduce.NAMES[t] for t in bridge_tables()}
    done = [r for r in pn if (r["key"] and rec(r["key"])) or r["table_check"] in tables]
    data = [r for r in done if (r["key"] and rec(r["key"]) and not reads_bridge(r["key"]))
            or (r["table_check"] in tables and r["table_check"] not in br_tables)]
    return {"printed_numbers": len(pn), "printed_numbers_figures": sum(r["kind"] == "figure" for r in pn),
            "printed_numbers_cells": sum(r["kind"] == "table cell" for r in pn),
            "printed_numbers_cells_keyed": sum(r["kind"] == "table cell" and bool(r["key"]) for r in pn), "printed_numbers_checked": len(done),
            "printed_numbers_recomputed": len(data), "printed_numbers_bridge": len(done) - len(data)}


def main():
    s = pd.read_parquet(ROOT / "dataset/supplier_contracts.parquet", columns=["live_value", "group_id"])
    lv = pd.to_numeric(s.live_value, errors="coerce").fillna(0.0)
    fa = pd.read_parquet(ROOT / "dataset/footprint_by_alternative.parquet", columns=["alternative"])
    printed = rows(ROOT / "expected_outputs/printed_figures.csv")
    checked = rows(ROOT / "expected_outputs/checked_figures.csv")
    def rec(k):
        return k in reproduce.KEYS or bool(reproduce.BRIDGE_KEY.match(k))
    by_key = {r["key"] for r in printed if rec(r["key"])}
    chk = [r["key"] for r in checked if rec(r["key"])]
    n_printed_checked = len(by_key)
    n_checked = len(chk)
    other = checked_otherwise(printed, by_key, checked)
    here = inputs_here(printed, by_key, other)
    both = list(by_key) + chk
    out = {
        "stock_records": len(s),
        "groups_with_remaining_value": int(s.loc[lv > 0, "group_id"].nunique()),
        "alternatives": int(fa.alternative.nunique()),
        "figure_checks": n_printed_checked + n_checked,
        "figure_checks_printed": n_printed_checked,
        "figure_checks_not_printed": n_checked,
        # a single figure is recomputed from the data files, or taken from the recorded bridge (reads_bridge: from reproduce.py's own code)
        "figure_checks_bridge": sum(reads_bridge(k) for k in both),
        "figure_checks_data": sum(not reads_bridge(k) for k in both),
        "figure_checks_bridge_lines": sum(bool(reproduce.BRIDGE_KEY.match(k)) for k in both),
        "figure_checks_bridge_other": sum(reads_bridge(k) and not reproduce.BRIDGE_KEY.match(k) for k in both),
        "figure_checks_printed_bridge": sum(reads_bridge(k) for k in by_key),
        "figure_checks_printed_data": sum(not reads_bridge(k) for k in by_key),
        "figure_checks_not_printed_bridge": sum(reads_bridge(k) for k in chk),
        "figure_checks_not_printed_data": sum(not reads_bridge(k) for k in chk),
        "table_checks": len(reproduce.TABLES),
        "table_checks_bridge": len(bridge_tables()),
        "printed_checked_otherwise": len(other),
        "printed_not_recomputed": len(printed) - n_printed_checked - len(other),
        "printed_not_recomputed_inputs_here": here,
        "printed_not_recomputed_inputs_not_here": len(printed) - n_printed_checked - len(other) - here,
        "printed_figures_rows": len(printed),
        "checked_figures_rows": len(checked),
    }
    out.update(printed_numbers(rec))
    for k, v in out.items():
        print(k, v)


if __name__ == "__main__":
    main()
