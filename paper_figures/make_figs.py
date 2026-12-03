"""Figures 2-4 of the CLDT-Net journal draft.

All values are copied from the Q1 run output tables (Kaggle notebook notebookda_v2,
q1_table_main / q1_table_ablation / q1_table_hard / q1_table_family_recall /
q1_table_family_path), 5 seeds, mean and 95% t-CI half-width.
Run:  python make_figs.py   (writes ../figures/fig2_*.pdf, fig3_*.pdf, fig4_*.pdf)
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
plt.rcParams.update({"font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "legend.fontsize": 7,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.dpi": 300, "savefig.bbox": "tight"})
C_STD, C_HARD = "#9db4cf", "#1f4e79"


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"))
    plt.close(fig)


# ---------------- Fig. 2: F1 on DTSim vs DTSim-Hard ----------------
base = [  # name, std mean, std ci, hard mean, hard ci
    ("CLDT-Net", .965, .006, .877, .042),
    ("Random graph", .947, .009, .854, .035),
    ("FlatTCN+Edge", .905, .035, .588, .082),
    ("FlatTCN", .870, .027, .533, .069),
    ("GDN", .582, .013, .411, .085),
    ("USAD$^{*}$", .032, .033, .313, .005),
]
abl = [
    ("Full", .965, .006, .877, .042),
    ("$-$typed rel.", .971, .004, .912, .035),
    ("$-$contract", .965, .012, .866, .130),
    ("$-$twin", .964, .006, .888, .067),
    ("$-$descriptors", .972, .008, .840, .049),
    ("Contract-only\ntiming", .921, .032, .884, .026),
    ("No timing", .794, .094, .496, .282),
]
fig, axes = plt.subplots(1, 2, figsize=(7.16, 2.4), gridspec_kw={"width_ratios": [6, 7]})
for ax, rows, title in ((axes[0], base, "(a) Model and baselines"), (axes[1], abl, "(b) CLDT-Net ablations")):
    x = np.arange(len(rows)); w = 0.38
    ax.bar(x - w / 2, [r[1] for r in rows], w, yerr=[r[2] for r in rows], color=C_STD, capsize=2,
           error_kw={"lw": 0.7}, label="DTSim")
    ax.bar(x + w / 2, [r[3] for r in rows], w, yerr=[r[4] for r in rows], color=C_HARD, capsize=2,
           error_kw={"lw": 0.7}, label="DTSim-Hard")
    ax.set_xticks(x); ax.set_xticklabels([r[0] for r in rows], rotation=30, ha="right")
    ax.set_ylim(0, 1.05); ax.set_title(title); ax.grid(axis="y", alpha=0.3, lw=0.5)
axes[0].set_ylabel("F1 at conformal threshold")
axes[0].legend(loc="upper right", frameon=False)
fig.tight_layout()
save(fig, "fig2_f1_std_vs_hard")

# ---------------- Fig. 3: DTSim-Hard per-family recall and false-alarm rates ----------------
models = ["CLDT-Net", "FlatTCN+Edge", "FlatTCN", "Random graph", "$-$typed rel.", "$-$contract",
          "$-$twin", "$-$descriptors", "No timing", "Contract-only timing", "GDN"]
rec = np.array([  # A1 A2 A3 A4 A6 A7
    [.929, .995, 1.00, 1.00, .981, 1.00],
    [.340, .238, .847, .772, .311, .641],
    [.142, .252, .674, .814, .438, .017],
    [.342, .986, 1.00, .967, .975, .884],
    [.896, .995, 1.00, 1.00, .977, 1.00],
    [.908, .995, .980, 1.00, .976, .783],
    [.871, .995, 1.00, 1.00, .981, 1.00],
    [.935, .995, 1.00, 1.00, .981, 1.00],
    [.681, .598, .091, .809, .503, .103],
    [.993, .891, 1.00, 1.00, .764, 1.00],
    [.230, .694, .672, .104, .645, .318],
])
fpr = np.array([  # Clean, Nuis (A5), OpChange (B0)
    [.038, .339, .024], [.046, .029, .038], [.015, .000, .017], [.031, .069, .048], [.027, .174, .021],
    [.057, .008, .049], [.034, .273, .015], [.058, .351, .033], [.059, .043, .062], [.038, .005, .025],
    [.206, .203, .243],
])
fig, axes = plt.subplots(1, 2, figsize=(7.16, 3.0), gridspec_kw={"width_ratios": [6, 3.2]})
for ax, M, cols, cmap, vmax, title in (
        (axes[0], rec, ["A1", "A2", "A3", "A4", "A6", "A7"], "Blues", 1.0, "(a) Recall (higher is better)"),
        (axes[1], fpr, ["Clean", "A5", "B0"], "Reds", 0.4, "(b) False-alarm rate (lower is better)")):
    im = ax.imshow(M, cmap=cmap, vmin=0, vmax=vmax, aspect="auto")
    ax.set_xticks(range(len(cols))); ax.set_xticklabels(cols)
    ax.set_yticks(range(len(models))); ax.set_yticklabels(models if ax is axes[0] else [])
    ax.set_title(title)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=6.3,
                    color="white" if v > 0.6 * vmax else "black")
    for s in ax.spines.values():
        s.set_visible(False)
fig.tight_layout()
save(fig, "fig3_hard_family")

# ---------------- Fig. 4: path attribution, topology vs relation typing ----------------
fams = ["A1", "A2", "A3", "A4", "A6", "A7"]
path = {
    "CLDT-Net": [.829, .961, .982, .941, .942, .766],
    "Random type-preserving graph": [.197, .392, .676, .353, .503, .456],
    "$-$typed relations": [.835, .969, .982, .968, .948, .818],
}
cols = ["#1f4e79", "#c1121f", "#9db4cf"]
fig, ax = plt.subplots(figsize=(3.5, 2.2))
x = np.arange(len(fams)); w = 0.27
for k, ((name, v), c) in enumerate(zip(path.items(), cols)):
    ax.bar(x + (k - 1) * w, v, w, color=c, label=name)
ax.set_xticks(x); ax.set_xticklabels(fams); ax.set_ylim(0, 1.15)
ax.set_ylabel("Path F1 (DTSim-Hard)"); ax.grid(axis="y", alpha=0.3, lw=0.5)
ax.legend(loc="upper center", ncol=2, frameon=False, fontsize=6.3, bbox_to_anchor=(0.5, 1.13))
fig.tight_layout()
save(fig, "fig4_path_topology")
print("figures written to", os.path.abspath(OUT))
