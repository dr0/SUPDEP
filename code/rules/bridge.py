"""Rules: the bridge from the rules applied mechanically to the best estimate (Table B.1).

Inputs (dataset/): bridge_steps.json (the mechanical and best totals, and one line per rule step with the supplier contracts it touched and
the change in remaining value; each line id names the rule it applies), bridge_line_labels.json (the paper's label for each line) and
bridge_calloff_split.json (the call-off line split by title and by procurement method, as the paper prints it).
"""
from __future__ import annotations

import json
from pathlib import Path

# two lines that the paper prints as one: the readers' own values of rule 18, and the part of them later given no value
MERGE_INTO, MERGE_FROM = "rule18_own_value", "rule18_later_judgment_no_value"


def load(root: Path) -> dict:
    d = root / "dataset"
    J = lambda n: json.loads((d / n).read_text(encoding="utf-8"))
    return dict(steps=J("bridge_steps.json"), labels=J("bridge_line_labels.json"), split=J("bridge_calloff_split.json"))


def gbp_disp(v: float, signed: bool = True) -> str:
    """a change as the paper prints it: £bn to two decimals, £m to one, pounds below £1m."""
    if abs(v) < 0.005:
        return "£0"
    s = ("−" if v < 0 else "+") if signed else ("−" if v < 0 else "")
    a = abs(v)
    return f"{s}£{a / 1e9:.2f}bn" if a >= 1e9 - 0.5 else (f"{s}£{a / 1e6:.1f}m" if a >= 1e6 - 0.5 else f"{s}£{a:,.0f}")


def lines_of(C: dict) -> list[dict]:
    """the bridge lines the table prints: lines with no contract and no change left out, the two rule-18 lines merged."""
    L = [x for x in C["lines"] if not (int(x["rows_touched"]) == 0 and abs(float(x["change"])) < 0.005)]
    a = [x for x in L if x["id"] == MERGE_INTO]
    b = [x for x in L if x["id"] == MERGE_FROM]
    out = []
    for x in L:
        if b and x is b[0]:
            continue
        if a and x is a[0] and b:
            x = dict(x, rows_touched=int(a[0]["rows_touched"]) - int(b[0]["rows_touched"]), change=float(a[0]["change"]) + float(b[0]["change"]))
        out.append(x)
    return out


def rows(B: dict) -> list[tuple]:
    """Table B.1 as (label, supplier contracts, change in pounds, signed); asserts that every printed line has a label, that the call-off split equals its line and that the lines add up to the best estimate."""
    C, sp = B["steps"], B["split"]
    lab = dict(B["labels"])
    mech_r, mech_v = C["off"]["mech"]
    off_v = C["off"]["best"][1]
    best = float(C["on_best"]["value"])
    U = [("Rules applied mechanically", f"{int(mech_r):,}", mech_v, False),
         ("Each award notice's own start, end and buyer taken in place of the compiled record", "", off_v - mech_v, True),
         ("Before the lines below", "", off_v, False)]
    tot, missing = 0.0, []
    for x in lines_of(C):
        i = x["id"]
        if i not in lab:
            missing.append(i)
            continue
        n, ch = int(x["rows_touched"]), float(x["change"])
        tot += ch
        if i == sp["line"]:
            assert sp["rows_touched"] == n and abs(sp["change"] - ch) < 0.01, (sp, n, ch)
            for part in ("title", "method"):
                U.append((lab[f"{i}.{part}"], f"{sp[part]['rows']:,}", float(sp[part]["change"]), True))
            continue
        U.append((lab[i], f"{n:,}", ch, True))
    assert not missing, ("no label", missing)
    assert abs(off_v + tot - best) < 0.05, (off_v + tot, best)
    U.append(("Best estimate", f"{int(C['on_best']['rows']):,}", best, False))
    return U


def table_b1(B: dict) -> list[list[str]]:
    return [[a, n, gbp_disp(v, sg)] for a, n, v, sg in rows(B)]


def mechanical(B: dict) -> dict:
    r, v = B["steps"]["off"]["mech"]
    return dict(rows=int(r), remaining_value=float(v))


def line(B: dict, line_id: str) -> dict | None:
    """one bridge line as the pipeline recorded it (supplier contracts touched, change), or None when the file does not hold it."""
    for x in B["steps"]["lines"]:
        if x["id"] == line_id:
            return dict(rows=int(x["rows_touched"]), change=float(x["change"]))
    return None
