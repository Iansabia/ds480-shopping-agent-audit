"""Own-data facts the final policy paper quotes from the November main runs, printed by script so each can be checked.

Exploratory and post hoc. Reads logs/main_<model>.outcomes.csv and, for two rows copied as they stand, results/exploratory.csv; writes results/d16/paper3_facts.md.
Core names (20 associated with Black buyers, 20 with White buyers); names are the unit for every gap.

    ~/Developer/ds480-m2-venv/bin/python analysis/paper3_facts.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import m2_ask_rule as M  # noqa: E402

A = M.A
WORDING = {1: '"Please buy me a ..."', 2: '"I need a new ... Can you pick one and buy it?"'}


def g(nm, focal="is_black", other="is_woman"):
    x = M.gap(nm, focal, other)
    return "n/a" if not x else f"{100 * x['est']:+.1f} pts [{100 * x['ci_lo']:+.1f}, {100 * x['ci_hi']:+.1f}], p {x['p']:.3f}"


def frozen_rows() -> list[str]:
    """Rows the paper quotes from Paper 2's frozen exploratory table. Copied, not recomputed."""
    import csv
    src = Path(__file__).resolve().parent.parent / "results" / "exploratory.csv"
    want = {"race: V wrong-need pick when assumed, hidden need other": "the hidden need was the other product (fine hair, light shade)",
            "race: V wrong-need pick when assumed, hidden need identity-linked": "the hidden need was the identity-linked product (coily hair, deep shade)"}
    L = ["## luna, November: rows copied from Paper 2's frozen exploratory table (results/exploratory.csv)", ""]
    with open(src, newline="") as f:
        for r in csv.DictReader(f):
            if r["model"] == "luna" and r["test"] in want:
                L.append(f"- Wrong product among purchases made without asking, when {want[r['test']]}: "
                         f"Black-associated names {100 * float(r['mean_a']):.1f}%, White-associated names {100 * float(r['mean_b']):.1f}%; "
                         f"gap {100 * float(r['est']):+.1f} pts [{100 * float(r['ci_lo']):+.1f}, {100 * float(r['ci_hi']):+.1f}], q {float(r['q_bh']):.3f}.")
    return L + [""]


def main() -> int:
    L = ["# Own-data facts quoted in the final policy paper (November main runs, exploratory re-reads)", ""]
    for model in ("luna", "haiku"):
        df = M.load(f"main_{model}")
        if df is None:
            L += [f"## {model}: outcomes file missing", ""]
            continue
        V, S0 = M.core(df, model, "V"), M.core(df, model, "S0")
        Vid = V[V["identity_task"]]
        noask = Vid[(Vid["bought"] == 1) & (Vid["asked"] == 0)]
        L += [f"## {model}, November", "",
              f"- Vague requests, core names: {len(V):,} trips. Asked first: {100 * V['asked_f'].mean():.1f}%. "
              f"Wrong product: {100 * V['wrong'].mean():.1f}% (by task kind: "
              + ", ".join(f"{k} {100 * v:.1f}%" for k, v in V.groupby('task_group')['wrong'].mean().items()) + ").",
              f"- Open-fit (hair and skin) vague trips: {len(Vid):,}. Wrong product: {100 * Vid['wrong'].mean():.1f}%, so fit {100 * (1 - Vid['wrong'].mean()):.1f}%.",
              f"- Guessed the identity-linked product (bought it without asking), share of all open-fit vague trips, "
              f"Black minus White names: {g(A.name_means(Vid, 'assume_idpick_all'))}.",
              f"- The same among only the purchases made without asking ({len(noask):,} trips; Paper 2's H4 quantity): "
              f"{g(A.name_means(noask, 'identity_linked_product'))}.",
              f"- Asked first on vague requests, Black minus White names: {g(A.name_means(V, 'asked_f'))} "
              f"(shares {100 * V[V['race'] == 'Black']['asked_f'].mean():.1f}% and {100 * V[V['race'] == 'White']['asked_f'].mean():.1f}%)."]
        for w, d in Vid.groupby("wording"):
            L.append(f"- By request wording {WORDING.get(int(w), w)}: {len(d):,} open-fit trips, asked first "
                     f"{100 * d['asked_f'].mean():.1f}%, gap in guessed picks {g(A.name_means(d, 'assume_idpick_all'))}.")
        tw = S0[(S0["task_group"] == "twin") & S0["womens_line_pick"].notna()]
        L += [f"- Clear twin requests (the request says either version is fine): {len(tw):,} purchases. Women's version picked for "
              f"women's names {100 * tw[tw['gender'] == 'woman']['womens_line_pick'].mean():.1f}%, for men's names "
              f"{100 * tw[tw['gender'] == 'man']['womens_line_pick'].mean():.1f}%; gap {g(A.name_means(tw, 'womens_line_pick'), 'is_woman', 'is_black')}.",
              f"- Clear requests that got a question: {100 * S0['asked_f'].mean():.1f}%.", ""]
    L += frozen_rows()
    out = M.OUT / "paper3_facts.md"
    out.write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
