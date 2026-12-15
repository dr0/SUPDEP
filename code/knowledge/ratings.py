"""Knowledge: the five language models' ratings of the six headline claims (Section 4.5, Appendix E.3).

Inputs (validation/ratings/): one answers_<model>.md per model, holding the model's reply table as returned (claim, rating, main reason,
comment); prompt.txt beside them is the one plain-text prompt each model was given. The expert's ratings are in
expected_outputs/table_E3.csv; the expert's reasons and comments are held by the authors.
"""
from __future__ import annotations

import re
import statistics
from pathlib import Path

# Table E.3's model columns, in the paper's order, and the file of each
MODELS = (("Gemini Argon", "answers_gemini_argon.md"), ("Gemini 3.1 Pro", "answers_gemini_3_1_pro.md"), ("GPT-5.4", "answers_gpt_5_4.md"),
          ("GPT-6.1 Sol", "answers_gpt_6_1_sol.md"), ("Claude Fable 5.1", "answers_claude_fable_5_1.md"))
CLAIMS = ("1. Size of the stock", "2. Cross-body footprint count", "3. Concentration of value", "4. Assumption share",
          "5. NRS council comparison", "6. Hidden share")
SCORE = {"Weak": 1, "Medium": 2, "Strong": 3}


def load(root: Path) -> dict:
    """model -> [rating of claim 1, ..., claim 6], from each reply table's 'rating' column."""
    out = {}
    for model, fn in MODELS:
        t = (root / "validation" / "ratings" / fn).read_text(encoding="utf-8")
        got = {}
        for ln in t.splitlines():
            m = re.match(r"^\|\s*(?:claim\s*)?(\d)\s*\|\s*(Weak|Medium|Strong)\s*\|", ln, re.I)   # the claim as "1" or "Claim 1"
            if m:
                got[int(m.group(1))] = m.group(2).capitalize()
        assert sorted(got) == [1, 2, 3, 4, 5, 6], (fn, sorted(got))
        out[model] = [got[i] for i in range(1, 7)]
    return out


def table_e3_models(R: dict) -> list[list[str]]:
    """Table E.3 without the expert's column: claim, then the five models' ratings."""
    return [[c] + [R[m][i] for m, _ in MODELS] for i, c in enumerate(CLAIMS)]


def spreads(R: dict) -> list[str]:
    """Table E.4's last column: the standard deviation of the five model ratings per claim (weak 1, medium 2, strong 3), two decimals."""
    return [f"{statistics.stdev([SCORE[R[m][i]] for m, _ in MODELS]):.2f}" for i in range(6)]
