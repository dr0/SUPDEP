"""Checks: compare a recomputed figure with the registered value the paper prints (expected_outputs/printed_figures.csv, or expected_outputs/checked_figures.csv for a figure the first file does not list), and load the
expected tables (expected_outputs/table_*.csv)."""
from __future__ import annotations

import csv
from pathlib import Path


def printed_figures(root: Path) -> dict:
    with open(root / "expected_outputs" / "printed_figures.csv", encoding="utf-8", newline="") as fh:
        return {r["key"]: r for r in csv.DictReader(fh)}


def checked_figures(root: Path) -> dict:
    """the registered value of each figure code/reproduce.py checks that expected_outputs/printed_figures.csv does not list
    (expected_outputs/checked_figures.csv): the paper prints these at places that file does not state, or does not print them."""
    p = root / "expected_outputs" / "checked_figures.csv"
    if not p.exists():
        return {}
    with open(p, encoding="utf-8", newline="") as fh:
        return {r["key"]: dict(r, printed_in="") for r in csv.DictReader(fh)}


def expected_table(root: Path, name: str) -> list[list[str]]:
    with open(root / "expected_outputs" / f"{name}.csv", encoding="utf-8", newline="") as fh:
        return [r for r in csv.reader(fh)][1:]


def same(computed, registered: str, unit: str) -> bool:
    """counts exactly; pounds to the penny; other numbers to the decimals of the registered value (or 1e-9 relative when it has more than six); a registered value that is not a number is compared as text."""
    reg = registered.strip()
    try:
        r = float(reg)
    except ValueError:
        return str(computed) == reg
    if unit.upper() == "GBP" or unit.lower() in ("gbp", "pounds"):
        return abs(float(computed) - r) < 0.005
    if "." not in reg and "e" not in reg.lower():
        return float(computed) == r
    d = len(reg.split(".", 1)[1])
    if d <= 6:
        return abs(round(float(computed), d) - r) < 10 ** (-d) / 2
    return abs(float(computed) - r) <= 1e-9 * max(1.0, abs(r))
