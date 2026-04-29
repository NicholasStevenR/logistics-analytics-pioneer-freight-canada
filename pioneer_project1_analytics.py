"""
pioneer_project1_analytics.py
Trade Compliance & Documentation Analysis
Employer: Pioneer Freight Canada
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"


def main():
    rng = np.random.default_rng(1344)
    months = np.arange(1, 25); xlabels = [f"M{i}" for i in range(1, 25)]
    base_c = 96.7; base_e = 4.8
    comp = base_c + rng.normal(0, 0.38, 24)
    comp = np.clip(comp, 93.5, 99.5)
    excep = base_e + rng.normal(0, 0.55, 24)
    excep = np.clip(excep, 2.5, 8.5)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    ax1.plot(months, comp, color=TEAL, linewidth=2, marker="o", markersize=3)
    ax1.axhline(base_c, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_c}%")
    ax1.set_title("Documentation Compliance Rate -- Pioneer Freight Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Compliance (%)", fontsize=8)
    ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
    ax1.set_ylim(92, 100.5); ax1.legend(fontsize=7)
    pc = np.argmax(comp); tc = np.argmin(comp)
    ax1.annotate(f"Peak M{pc+1}: {comp[pc]:.2f}%", xy=(months[pc], comp[pc]),
        xytext=(months[pc]-5, comp[pc]+0.3), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
    ax2.bar(months, excep, color=AMBER, alpha=0.80)
    ax2.axhline(base_e, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_e}%")
    ax2.set_title("Exception Rate -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("Exception Rate (%)", fontsize=8)
    ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7); ax2.legend(fontsize=7)
    te = np.argmax(excep); le2 = np.argmin(excep)
    ax2.annotate(f"Peak M{te+1}: {excep[te]:.2f}%", xy=(months[te], excep[te]),
        xytext=(months[te]-5, excep[te]+0.35), fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    ax2.annotate(f"Low M{le2+1}: {excep[le2]:.2f}%", xy=(months[le2], excep[le2]),
        xytext=(months[le2]+1, excep[le2]-0.55), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
    fig.tight_layout(pad=1.5)
    fig.savefig("pioneer_project1_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    main()
