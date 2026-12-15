"""Knowledge: concentration of remaining value across supplier groups and supplier contracts (Section 5.1, Appendix C, Figure 3).

Input: dataset/supplier_contracts.parquet (the stock), with `group_id`, the supplier group the paper's concentration figures use (rule 13,
main grouping). The unit of the measure is a supplier contract with remaining value that is not a public body's, not excluded from the
remaining value and not a placeholder or unattributed supplier; a group's value is the sum of its contracts' remaining value.

kappa(1,30) is Taleb's measure: kappa(m, n) = 2 - (log n - log m) / log(M(n) / M(m)), where M(n) is the mean absolute deviation of the sum of
n values drawn with replacement, around n times the sample mean, estimated from 20,000 resamples. Each estimate draws its random numbers from
numpy's SeedSequence with the entropy and spawn key given below, so a run gives the same value each time.

The draws index into the array of group values. For the estimates over groups that the paper reports as "100 resampling runs", the
pipeline ordered that array by its own group names. This repository's group codes are in a
random order (so that a code's number does not follow the group's name), so those estimates come out as other draws of the same estimator: equal in distribution,
not digit for digit. Every figure computed on values sorted by size or on the contracts in the stock's order (the exact-M(1) estimate and its
interval, the tail estimates, the shares, the threshold lines and the estimates over supplier contracts) is reproduced exactly.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

R_RESAMPLES = 20000
SEED = 69103                 # the seed for kappa (spawn key (0, 0, i) for seed i)
SEED_EXACT_BOOT = 38001      # the bootstrap of the exact-M(1) estimate (spawn key (1,))
SEED_LINES, LINE_REPS = 69102, 1000   # the threshold lines: median kappa of Pareto samples at the data's size (the two children of spawn(2): tail exponents 3 and 4)
BOOT = 1000


def _b(s: pd.Series) -> pd.Series:
    return s.astype(str).str.lower().isin(["true", "1"])


def unit_mask(st: pd.DataFrame) -> pd.Series:
    live = pd.to_numeric(st["live_value"], errors="coerce")
    return ~_b(st["earlier_live_excluded"]) & ~_b(st["public_body_supplier"]) & ~_b(st["unit_excluded"]) & live.notna() & (live > 0)


def group_values(st: pd.DataFrame, col: str = "group_id") -> pd.Series:
    """remaining value per group (groups with positive value), indexed by group, in the order of the group ids."""
    k = unit_mask(st)
    live = pd.to_numeric(st["live_value"], errors="coerce")
    g = pd.DataFrame({"g": st.loc[k, col].to_numpy(), "v": live[k].to_numpy()}).groupby("g").v.sum()
    return g[g > 0]


def mean_abs_dev_of_sum(x: np.ndarray, n: int, rng: np.random.Generator, r: int = R_RESAMPLES) -> float:
    x = np.asarray(x, dtype=float)
    mu = x.mean()
    if n == 1:
        return float(np.abs(x[rng.integers(0, x.size, size=r)] - mu).mean())
    s = np.zeros(r)
    for _ in range(n):
        s += x[rng.integers(0, x.size, size=r)]
    return float(np.abs(s - n * mu).mean())


def kappa_1_30(x, rng: np.random.Generator, r: int = R_RESAMPLES) -> float:
    mad_one = mean_abs_dev_of_sum(x, 1, rng, r)
    mad_thirty = mean_abs_dev_of_sum(x, 30, rng, r)
    if not (mad_one > 0 and mad_thirty > mad_one):
        return float("nan")
    return float(2.0 - (math.log(30) - math.log(1)) / math.log(mad_thirty / mad_one))


def kappa_exact_m1(x, rng, r: int = R_RESAMPLES) -> float:
    mad_one = float(np.abs(x - x.mean()).mean())
    mad_thirty = mean_abs_dev_of_sum(x, 30, rng, r)
    return float(2.0 - math.log(30) / math.log(mad_thirty / mad_one)) if mad_thirty > mad_one > 0 else float("nan")


def boot_kappa(x: np.ndarray, seq) -> dict:
    """point kappa, then BOOT bootstrap resamples on the same generator; 2.5 and 97.5 percentiles."""
    rng = np.random.default_rng(seq)
    kp = kappa_1_30(x, rng)
    n = x.size
    bs = np.array([kappa_1_30(x[rng.integers(0, n, size=n)], rng) for _ in range(BOOT)])
    bs = bs[~np.isnan(bs)]
    return dict(kappa=kp, kappa_lo=float(np.percentile(bs, 2.5)), kappa_hi=float(np.percentile(bs, 97.5)), N=int(n))


def kappa_seeds(x: np.ndarray, n: int = 100) -> np.ndarray:
    return np.array([kappa_1_30(x, np.random.default_rng(np.random.SeedSequence(SEED, spawn_key=(0, 0, i)))) for i in range(n)])


def lines_at(n: int, reps: int = LINE_REPS) -> dict:
    """the threshold lines: median kappa of `reps` Pareto samples of size n with tail exponent 3 and 4."""
    kids = np.random.SeedSequence(SEED_LINES).spawn(2)
    out = {}
    for a, kid in zip((3, 4), kids):
        rng = np.random.default_rng(kid)
        v = np.array([kappa_1_30((1.0 - rng.random(n)) ** (-1.0 / a), rng) for _ in range(reps)])
        out[f"alpha{a}"] = float(np.median(v[~np.isnan(v)]))
    return out


def tie_share(tail: np.ndarray) -> float:
    _, inv, cnt = np.unique(tail, return_inverse=True, return_counts=True)
    return float((cnt[inv] > 1).mean())


def tails(xs_desc: np.ndarray) -> dict:
    """Hill estimates over the largest 5% of groups and the 50 largest (xmin = the k-th largest value)."""
    out = {}
    n = xs_desc.size
    for nm, k in (("top_5pct", int(math.ceil(0.05 * n))), ("top_50", 50)):
        tail = xs_desc[:k]
        ts = tie_share(tail)
        hill = k / float(np.sum(np.log(tail / tail[-1])))
        out[nm] = dict(k=k, tie_share=ts, hill_survival_index=hill, hill_se=hill / math.sqrt(k),
                       density_alpha=(1.0 + hill) if ts <= 0.05 else float("nan"))   # continuous estimator; not computed (nan) where more than 5% of the tail's values are tied
    return out


def figures(st: pd.DataFrame, col: str = "group_id", seeds: int = 100, boot: bool = True, lines: bool = True) -> dict:
    """the concentration figures of Section 5.1 and Appendix C that the stock allows."""
    g = group_values(st, col)
    x = g.to_numpy(float)                       # in group-id order (the order the seeded estimates draw from)
    xs = np.sort(x)[::-1]                       # by size, largest first
    n = xs.size
    tot = float(xs.sum())
    n_top_1pct = int(math.ceil(0.01 * n))
    r = dict(groups=n, total=tot, top_1pct_n=n_top_1pct, top_1pct_share=float(xs[:n_top_1pct].sum() / tot), top_10_share=float(xs[:10].sum() / tot),
             next_10_share_without_largest=float(xs[1:11].sum() / (tot - xs[0])))
    ks = kappa_seeds(x, seeds)
    r["kappa_seeds"] = dict(seeds=seeds, first_seed=float(ks[0]), mean=float(ks.mean()), sd=float(ks.std(ddof=1)), min=float(ks.min()), max=float(ks.max()))
    # exact M(1): M(1) from the sample, M(30) simulated on the pipeline's stream (M(1) simulated first, then M(30)), values by size
    rng = np.random.default_rng(np.random.SeedSequence(SEED, spawn_key=(0, 0, 0)))
    mean_abs_dev_of_sum(xs, 1, rng)
    mad_thirty = mean_abs_dev_of_sum(xs, 30, rng)
    mad_one = float(np.abs(xs - xs.mean()).mean())
    r["kappa_exact_m1"] = 2 - math.log(30) / math.log(mad_thirty / mad_one)
    if boot:
        rg = np.random.default_rng(np.random.SeedSequence(SEED_EXACT_BOOT, spawn_key=(1,)))
        bs = np.array([kappa_exact_m1(xs[rg.integers(0, n, size=n)], rg) for _ in range(BOOT)])
        bs = bs[~np.isnan(bs)]
        r["kappa_exact_m1_lo"], r["kappa_exact_m1_hi"] = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
    r["tails"] = tails(xs)
    # supplier contracts: the same measure over the contracts in the stock's order
    k = unit_mask(st)
    xr = pd.to_numeric(st["live_value"], errors="coerce")[k].to_numpy(float)
    r["rows"] = dict(N=int(xr.size))
    if boot:
        r["rows"].update(boot_kappa(xr, np.random.SeedSequence(SEED, spawn_key=(0, 0, 0))))
    kr = kappa_seeds(xr, seeds)
    r["rows"].update(seeds_mean=float(kr.mean()), seeds_min=float(kr.min()), seeds_max=float(kr.max()))
    if lines:
        r["lines_groups"] = lines_at(n)
        r["lines_rows"] = lines_at(int(xr.size))
        r["kappa_seeds"]["every_seed_above_alpha3"] = bool((ks > r["lines_groups"]["alpha3"]).all())
    return r
