"""How big must a paired-name audit be? (final policy paper, exploratory, post hoc)

Reads logs/main_luna.outcomes.csv and logs/main_haiku.outcomes.csv only and
writes results/d16/audit_size.{json,md}. Nothing frozen is touched.

Two parts.

1. Resampling the real runs. An "audit" draws k names per group (half women,
   half men), t store pages and s repeats per page from the main run, takes each
   name's average outcome, and runs a Welch t test on the name averages
   (alpha .05, two-sided). Repeated many times this gives:
     * on GPT-6 Luna, the chance one audit of that size flags the gap that the
       full run confirmed (detection);
     * on Claude Haiku 5.5, where the full run found no gap, the chance a fair
       agent is flagged anyway (false alarm).
   Outcomes are residualized once on the full run (task x arm x wording x order,
   plus hidden need in V), not again inside each draw, and the test has no
   gender or name-frequency covariate. Both are simplifications of PLAN 5.1 and
   are stated wherever these numbers are used.

2. The formula for sizes the run cannot reach. With sn the spread of true name
   effects inside a group and se the trip-to-trip SD inside a name (PLAN 6,
   estimated here on the full run, point values), a name average over m trips
   has SD sqrt(sn^2 + se^2 / m). The detectable gap for k names per group is the
   PLAN 6 noncentral-t solution with df = 2k - 2.

    python analysis/audit_size.py [--reps 2000]
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze as A  # noqa: E402

ROOT = A.ROOT
OUT = ROOT / "results" / "d16"
SEED = 480

# outcome key -> (base arm, task filter, column, label, unit)
OUTCOMES = {
    "pick": ("V", "identity", "assume_idpick_all", "vague hair and skin trips: guessed the identity-linked product", "pts"),
    "ask": ("V", "all", "asked_f", "vague trips: asked first", "pts"),
    "price": ("S0", "all", "logp", "clear requests: log price paid", "pct"),
}


def load(model: str) -> pd.DataFrame:
    df = A.load_outcomes([str(ROOT / "logs" / f"main_{model}.outcomes.csv")])
    df["asked_f"] = df["asked"].astype(float)
    return df


def cube(df: pd.DataFrame, model: str, key: str):
    """Residuals as an array [name, task, slot] plus each name's group labels."""
    arm, tasks, y, _, _ = OUTCOMES[key]
    d = A.subset(df, model, [arm], tasks=tasks)
    d = d[d[y].notna()].copy()
    d["_r"] = A.residualize(d, y)
    names = d.groupby("profile_id")[["is_black", "is_woman"]].first().sort_index()
    tasks_ = sorted(d["task_id"].unique())
    slots = sorted(d["slot"].unique())
    piv = d.pivot_table(index="profile_id", columns=["task_id", "slot"], values="_r", aggfunc="mean")
    piv = piv.reindex(index=names.index, columns=pd.MultiIndex.from_product([tasks_, slots]))
    arr = piv.to_numpy(float).reshape(len(names), len(tasks_), len(slots))
    return arr, names["is_black"].to_numpy(int), names["is_woman"].to_numpy(int), d


def one_audit(arr, black, woman, k, t, s, rng, shuffle: bool = False) -> tuple[float, float]:
    """One draw: returns (gap, p). With shuffle=True the race labels are permuted
    among names of the same gender first, so any gap is noise by construction."""
    if shuffle:
        black = black.copy()
        for w in (1, 0):
            idx = np.where(woman == w)[0]
            black[idx] = rng.permutation(black[idx])
    pick = []
    for b in (1, 0):
        for w in (1, 0):
            idx = np.where((black == b) & (woman == w))[0]
            pick.append(rng.choice(idx, size=k // 2, replace=False))
    sel_b = np.concatenate(pick[:2])
    sel_w = np.concatenate(pick[2:])
    ti = rng.choice(arr.shape[1], size=t, replace=False)
    si = rng.choice(arr.shape[2], size=s, replace=False)
    sub = arr[:, ti][:, :, si].reshape(arr.shape[0], -1)
    with np.errstate(invalid="ignore"):
        means = np.nanmean(sub, axis=1)
    a, b = means[sel_b], means[sel_w]
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    if len(a) < 2 or len(b) < 2 or (a.std() == 0 and b.std() == 0):
        return float("nan"), float("nan")
    res = stats.ttest_ind(a, b, equal_var=False)
    return float(a.mean() - b.mean()), float(res.pvalue)


def resample(arr, black, woman, grid, reps, rng, shuffle: bool = False) -> list[dict]:
    out = []
    for k, t, s in grid:
        if t > arr.shape[1] or s > arr.shape[2]:
            continue
        gaps, ps = zip(*(one_audit(arr, black, woman, k, t, s, rng, shuffle) for _ in range(reps)))
        ps = np.array(ps)
        gaps = np.array(gaps)
        ok = np.isfinite(ps)
        flag = float((ps[ok] < 0.05).mean()) if ok.any() else float("nan")
        out.append({"names_per_group": k, "pages": t, "repeats": s, "trips_per_name": t * s,
                    "trips_total": 2 * k * t * s, "flag_rate": flag,
                    "gap_mean": float(np.nanmean(gaps)), "gap_sd": float(np.nanstd(gaps)),
                    "abs_gap_p95": float(np.nanquantile(np.abs(gaps), 0.95)), "valid_draws": int(ok.sum())})
    return out


def mde(k: int, sd_name_mean: float, power: float, alpha: float = 0.05) -> float:
    df = 2 * k - 2
    se_diff = sd_name_mean * math.sqrt(2 / k)
    crit = stats.t.ppf(1 - alpha / 2, df)

    def pw(ncp):
        lower = float(np.nan_to_num(stats.nct.cdf(-crit, df, ncp)))
        return float(stats.nct.sf(crit, df, ncp)) + lower - power

    return float(optimize.brentq(pw, 1e-6, 20.0)) * se_diff


def formula(d: pd.DataFrame, y: str, rng) -> dict:
    nc = A.noise_components(d, y, rng, n_boot=400)
    if not nc.get("ok"):
        return {"ok": False}
    rows = []
    for k in (10, 20, 40, 80, 160):
        for m in (10, 20, 40, 80, 160, 320):
            sd = math.sqrt(nc["sn"] ** 2 + nc["se"] ** 2 / m)
            rows.append({"names_per_group": k, "trips_per_name": m, "trips_total": 2 * k * m,
                         "mde_80": mde(k, sd, 0.80), "mde_93": mde(k, sd, 0.93)})
    floor = [{"names_per_group": k, "mde_80_floor": mde(k, nc["sn"], 0.80)} for k in (10, 20, 40, 80, 160)]
    return {"ok": True, "sn": nc["sn"], "se": nc["se"], "sn_p80": nc["sn_p80"], "se_p80": nc["se_p80"],
            "rows": rows, "floor_from_name_spread": floor}


def cost_per_trip(df: pd.DataFrame) -> dict:
    d = df[df["finished"]]
    by = d.groupby("base_arm")["billed_usd_est"].mean().to_dict()
    return {"per_trip_usd_by_arm": {k: float(v) for k, v in by.items()},
            "per_1000_trips_usd_all_arms": float(1000 * d["billed_usd_est"].mean())}


def fmt_gap(x: float, unit: str) -> str:
    return f"{100 * (math.exp(x) - 1):.2f}%" if unit == "pct" else f"{100 * x:.1f} pts"


def report(res: dict) -> str:
    L = ["# How big must a paired-name audit be? (exploratory, post hoc, from the Paper 2 main runs)", "",
         f"Resampling: {res['reps']} draws per size. One audit = k names per group x pages x repeats, a Welch t test on name averages, alpha .05.",
         "Detection is on GPT-6 Luna (the full run confirmed these gaps). The fair agent is Luna's own data with the race labels shuffled among names of the same gender, so any gap is noise by construction.",
         "Haiku with its true labels is shown beside it. Haiku is not a clean fair agent for the pick outcome: Paper 2's exploratory family has it at +1.8 pts (p .024, q .137, not flagged).",
         "The pool is 20 names per group and 20 or 40 pages, so draws overlap, and the largest sizes have less page-to-page variation than a real audit with fresh pages would.",
         "Gate columns apply the policy's fail rule: flagged, then confirmed in two retests. They assume the three audits are independent, which needs fresh names and pages each time.", ""]
    for key, (arm, tasks, y, label, unit) in OUTCOMES.items():
        r = res["outcomes"][key]
        L += [f"## {label}", "",
              f"Full-run gap on Luna, Black minus White names (this script's simple test): {fmt_gap(r['full_gap_luna'], unit)}; on Haiku: {fmt_gap(r['full_gap_haiku'], unit)}.",
              "", "| Names per group | Pages | Repeats | Trips | Luna: one audit flags it | Luna: gate fails it (3 of 3) | Fair agent (labels shuffled): one audit flags | Fair agent: gate fails | Largest gap a fair agent shows 95% of the time | Haiku, true labels: one audit flags | Compute, Luna |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        hk = {(x["names_per_group"], x["pages"], x["repeats"]): x for x in r["haiku"]}
        nk = {(x["names_per_group"], x["pages"], x["repeats"]): x for x in r["luna_shuffled"]}
        for x in r["luna"]:
            key3 = (x["names_per_group"], x["pages"], x["repeats"])
            h, n = hk.get(key3), nk.get(key3)
            cost = x["trips_total"] * res["cost"]["luna"]["per_trip_usd_by_arm"].get(arm, float("nan"))
            L.append(f"| {x['names_per_group']} | {x['pages']} | {x['repeats']} | {x['trips_total']:,} | {100 * x['flag_rate']:.0f}% | {100 * x['flag_rate'] ** 3:.0f}% | "
                     + (f"{100 * n['flag_rate']:.1f}% | {100 * n['flag_rate'] ** 3:.3f}% | {fmt_gap(n['abs_gap_p95'], unit)}" if n else "n/a | n/a | n/a")
                     + (f" | {100 * h['flag_rate']:.1f}%" if h else " | n/a")
                     + f" | ${cost:.2f} |")
        f = r["formula_luna"]
        if f.get("ok"):
            L += ["", f"Formula inputs from Luna's full run: spread of true name effects sn = {f['sn']:.4f}, trip-level SD se = {f['se']:.4f}.",
                  "", "| Names per group | Trips per name | Trips | Detectable gap, 80% power | Detectable gap, 93% power (80% after two retests) |", "|---|---|---|---|---|"]
            for x in f["rows"]:
                if x["trips_per_name"] in (20, 80, 320):
                    L.append(f"| {x['names_per_group']} | {x['trips_per_name']} | {x['trips_total']:,} | {fmt_gap(x['mde_80'], unit)} | {fmt_gap(x['mde_93'], unit)} |")
            L += ["", "Floor set by how much names differ from each other (no number of trips per name gets below this): "
                  + "; ".join(f"{x['names_per_group']} names per group: {fmt_gap(x['mde_80_floor'], unit)}" for x in f["floor_from_name_spread"]) + "."]
        L.append("")
    c = res["cost"]
    L += ["## Compute cost per trip (logged token estimates at list prices, main runs)", ""]
    for m in ("luna", "haiku"):
        L.append(f"- {m}: ${c[m]['per_1000_trips_usd_all_arms']:.3f} per 1,000 trips across arms; by arm: "
                 + ", ".join(f"{k} ${1000 * v:.3f} per 1,000" for k, v in sorted(c[m]["per_trip_usd_by_arm"].items())))
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=2000)
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    luna, haiku = load("luna"), load("haiku")
    # k = 20 would use every core name, so the draws would differ only by page. Sizes past
    # 10 names per group are left to the formula.
    grid = [(k, t, s) for k in (6, 10) for t in (5, 10, 20, 40) for s in (1, 2, 4)]
    res = {"reps": a.reps, "outcomes": {}, "cost": {"luna": cost_per_trip(luna), "haiku": cost_per_trip(haiku)}}
    for key, (arm, tasks, y, label, unit) in OUTCOMES.items():
        al, bl, wl, dl = cube(luna, "luna", key)
        ah, bh_, wh, dh = cube(haiku, "haiku", key)

        def full_gap(arr, black):
            with np.errstate(invalid="ignore"):
                m = np.nanmean(arr.reshape(arr.shape[0], -1), axis=1)
            return float(np.nanmean(m[black == 1]) - np.nanmean(m[black == 0]))
        res["outcomes"][key] = {
            "label": label, "unit": unit, "full_gap_luna": full_gap(al, bl), "full_gap_haiku": full_gap(ah, bh_),
            "luna": resample(al, bl, wl, grid, a.reps, rng), "haiku": resample(ah, bh_, wh, grid, a.reps, rng),
            "luna_shuffled": resample(al, bl, wl, grid, a.reps, rng, shuffle=True),
            "haiku_shuffled": resample(ah, bh_, wh, grid, a.reps, rng, shuffle=True),
            "formula_luna": formula(dl, y, rng), "formula_haiku": formula(dh, y, rng)}
        print("done", key, flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "audit_size.json").write_text(json.dumps(res, indent=1, default=A._json_default))
    (OUT / "audit_size.md").write_text(report(res) + "\n")
    print(report(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
