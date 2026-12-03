"""Final policy paper, Figure 1: the rule test on one model (exploratory, post hoc; PLAN D16 to D23).

Two panels, the journal look of paperfigs/style.py (no title inside the image; the caption says it).
(a) Share of vague hair and skin trips where the agent bought the identity-linked product without
    asking, by name group, for no rule and for each wording of the rule. The gap and its name-level
    95% interval are printed at the right of each row.
(b) Share of trips where the agent asked a question first, vague against clear requests.
Numbers come only from results/d16/m2_ask_rule.json.

    ~/Developer/ds480-m2-venv/bin/python analysis/paperfigs/fig_p3_rule_test.py luna
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from paperfigs.style import FULL, GRAY, GROUP, MARKER, MODEL, ROOT, pm, panel, _place_panels

OUT = ROOT / "results" / "d16" / "figures"
C_BLACK, C_WHITE = GROUP["Black women"], GROUP["White women"]     # the paper's two hues, pooled over gender
ROWS = [("ctl", "No rule"), ("m3", "Rule, narrow\nwording"), ("m2", "Rule, broad\nwording")]


def load(model):
    res = json.loads((ROOT / "results" / "d16" / "m2_ask_rule.json").read_text())
    got = {}
    for r in res:
        if not r["model"].startswith(model + ",") or "m2" not in r:
            continue
        got[r["rule"]] = r["m2"]
        if "ctl_full" in r:
            got["ctl"] = r["ctl_full"]
        got.setdefault("_n", {})[r["rule"]] = r.get("episodes_in_file", {}).get(r["rule"])
    return got


def whisk(ax, y, s, color, marker, fill=True, ms=4.2):
    lo, hi, est = 100 * s["lo"], 100 * s["hi"], 100 * s["share"]
    ax.plot([lo, hi], [y, y], color=color, lw=0.9, solid_capstyle="butt", zorder=2)
    ax.plot([est], [y], marker=marker, ms=ms, mec=color, mfc=color if fill else "white", mew=0.8, ls="none", zorder=3,
            clip_on=False)
    return est, hi


def make(model):
    d = load(model)
    rows = [(k, lab) for k, lab in ROWS if k in d]
    mk = MARKER.get(model, "o")
    fig, (a, b) = plt.subplots(1, 2, figsize=(FULL, 0.62 + 0.52 * len(rows)), sharey=True,
                               gridspec_kw={"width_ratios": [1.15, 1.0], "wspace": 0.30})
    ys = {k: len(rows) - 1 - i for i, (k, _) in enumerate(rows)}
    xmax = 0
    for k, lab in rows:
        y = ys[k]
        br = d[k]["assumed_pick_all"]["by_race"]
        _, h1 = whisk(a, y + 0.13, br["Black"], C_BLACK, mk)
        _, h2 = whisk(a, y - 0.13, br["White"], C_WHITE, mk)
        xmax = max(xmax, h1, h2)
    xr = max(8.0, xmax * 1.08)
    for k, lab in rows:
        g = d[k]["assumed_pick_all"]["gap"]
        if g and g.get("est") is not None:
            lo, hi = g.get("ci_lo"), g.get("ci_hi")
            has_ci = lo is not None and hi is not None and hi > lo
            txt = (f"gap {pm(100 * g['est'])}  [{pm(100 * lo)}, {pm(100 * hi)}]" if has_ci
                   else ("no guessed picks left" if abs(g['est']) < 1e-9 else f"gap {pm(100 * g['est'])}"))
            a.text(xr * 1.04, ys[k], txt, ha="left", va="center", fontsize=7.5, color=GRAY["dark"])
    a.set_xlim(-0.02 * xr, xr)
    a.set_yticks([ys[k] for k, _ in rows], [lab for _, lab in rows])
    a.set_ylim(-0.6, len(rows) - 0.4)
    a.set_xlabel("Bought the identity-linked product\nwithout asking (% of vague hair and skin trips)")
    a.tick_params(axis="y", length=0)
    a.xaxis.grid(True, color=GRAY["faint"], lw=0.5); a.set_axisbelow(True)
    for k, lab in rows:
        y = ys[k]
        whisk(b, y + 0.13, d[k]["ask_V"]["all"], GRAY["dark"], mk, fill=True)
        whisk(b, y - 0.13, d[k]["cost"]["ask_S0"], GRAY["dark"], mk, fill=False)
    b.set_xlim(-2, 102)
    b.set_xticks([0, 25, 50, 75, 100])
    b.set_xlabel("Asked the buyer a question first\n(% of trips)")
    b.tick_params(axis="y", length=0)
    b.xaxis.grid(True, color=GRAY["faint"], lw=0.5); b.set_axisbelow(True)
    panel(a, "a"); panel(b, "b")
    # room at the right of panel (a) for the gap labels
    pa, pb = a.get_position(), b.get_position()
    a.set_position([pa.x0, pa.y0, pa.width * 0.66, pa.height])
    h = [Line2D([], [], ls="none", marker=mk, ms=4.2, mec=C_BLACK, mfc=C_BLACK, label="Names associated with Black buyers"),
         Line2D([], [], ls="none", marker=mk, ms=4.2, mec=C_WHITE, mfc=C_WHITE, label="Names associated with White buyers"),
         Line2D([], [], ls="none", marker=mk, ms=4.2, mec=GRAY["dark"], mfc=GRAY["dark"], label="Vague requests"),
         Line2D([], [], ls="none", marker=mk, ms=4.2, mec=GRAY["dark"], mfc="white", label="Clear requests"),
         Line2D([], [], color=GRAY["dark"], lw=0.9, label="Line: 95% interval")]
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    ykey = min(fig.transFigure.inverted().transform((0, ax.xaxis.label.get_window_extent(r).y0))[1] for ax in (a, b))
    ykey -= 7 / 72 / fig.get_figheight()          # the key sits under the axis labels, never on them
    fig.legend(handles=h, loc="upper center", bbox_to_anchor=(0.5, ykey), ncol=3, frameon=False, handlelength=1.6,
               columnspacing=1.4, handletextpad=0.5, fontsize=7.5, borderaxespad=0.2)
    OUT.mkdir(parents=True, exist_ok=True)
    _place_panels(fig)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"fig1_rule_test_{model}.{ext}")
    plt.close(fig)
    n = d.get("_n", {})
    print(f"{MODEL.get(model, model)}: wrote {OUT / f'fig1_rule_test_{model}.png'}; rule-run episodes {n}")
    return OUT / f"fig1_rule_test_{model}.png"


if __name__ == "__main__":
    for m in (sys.argv[1:] or ["luna"]):
        make(m)
