"""Coefficient plot of Effect_1 across specifications (from results/robustness_summary.csv)."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "results" / "robustness_summary.csv")
# ICT share is on a different scale (share, not log per capita), so it is left out of the plot
df = df[df["specification"] != "ICT share outcome"].iloc[::-1].reset_index(drop=True)

fig, ax = plt.subplots(figsize=(8, 4.8))
for i, r in df.iterrows():
    preferred = r["specification"].startswith("Preferred")
    color = "#1f4e79" if preferred else "#6b7b8c"
    ax.plot([r["ci_low"], r["ci_high"]], [i, i], color=color, lw=2.2 if preferred else 1.6)
    ax.plot(r["effect_1"], i, "o", color=color, ms=8 if preferred else 6)
ax.axvline(0, color="#c0392b", ls="--", lw=1)
ax.set_yticks(range(len(df)))
ax.set_yticklabels(df["specification"])
ax.set_xlabel("Effect_1 on log ICT patents per capita (95% CI)\nper 1 p.p. increase in R&D tax support")
ax.set_title("Short-run effect of R&D tax support on ICT patenting\n(did_multiplegt_dyn, 31 OECD countries, 2015–2020)", fontsize=11)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
fig.tight_layout()
out = ROOT / "figures" / "robustness_effect1.png"
fig.savefig(out, dpi=200)
print("saved", out)
