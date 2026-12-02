"""Matplotlib plots used by competition.py (written to plots/basic and plots/noisy)."""

import hashlib
from pathlib import Path
import re

import matplotlib

matplotlib.use("Agg")  # The competition can run without a display.
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

from abstract_agent import Action

MAX_BINS = 600
COLORS = ListedColormap(["#43a047", "#e53935"])  # cooperate, defect


def _name(value):
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", str(value)).strip("_")[:48] or "agent"
    digest = hashlib.sha256(str(value).encode("utf-8")).hexdigest()[:8]
    return f"{slug}-{digest}"


def _destination(is_noisy, filename):
    folder = Path("plots") / ("noisy" if is_noisy else "basic")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / filename


def plot_defect_ratio(rounds, agent_id, T, is_noisy=False):
    """Plot the defection fraction by round, across opponents and repetitions."""
    bins = min(T, MAX_BINS)
    counts = np.zeros(bins, dtype=int)
    defects = np.zeros(bins, dtype=int)
    for record in rounds:
        if record.agent == agent_id and record.T == T and 0 <= record.round_idx < T:
            index = record.round_idx * bins // T
            counts[index] += 1
            defects[index] += record.action == Action.DEFECT

    ratio = np.full(bins, np.nan)
    np.divide(defects, counts, out=ratio, where=counts != 0)
    x = (np.arange(bins) + 0.5) * T / bins + 0.5
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.plot(x, ratio, color="#e53935", linewidth=1)
    ax.set(xlim=(0.5, T + 0.5), ylim=(0, 1), xlabel="Round",
           ylabel="Defection fraction", title=f"{agent_id} — T={T}")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    path = _destination(is_noisy, f"defect_ratio_{_name(agent_id)}_T{T}.png")
    try:
        fig.savefig(path, dpi=120)
    finally:
        plt.close(fig)
    return path


def plot_interaction(rounds, agent_id, opponent_id, T, rep, is_noisy=False):
    """Plot both players' actual actions; yellow dots mark observation flips.

    At long horizons each pixel column represents a time bin; its color is
    the majority action in that bin. An empty bin is left white.
    """
    bins = min(T, MAX_BINS)
    counts = np.zeros((2, bins), dtype=int)
    defects = np.zeros((2, bins), dtype=int)
    flips = np.zeros((2, bins), dtype=int)
    for record in rounds:
        if (record.T != T or record.repetition != rep
                or not 0 <= record.round_idx < T):
            continue
        if record.agent == agent_id and record.opponent == opponent_id:
            side = 0
        elif record.agent == opponent_id and record.opponent == agent_id:
            side = 1
        else:
            continue
        index = record.round_idx * bins // T
        counts[side, index] += 1
        defects[side, index] += record.action == Action.DEFECT
        flips[side, index] += record.was_noisy

    # Mask missing observations rather than displaying them as cooperation.
    actions = np.ma.masked_where(counts == 0, defects * 2 >= counts)
    fig, ax = plt.subplots(figsize=(12, 2.8))
    cmap = COLORS.copy()
    cmap.set_bad("white")
    ax.imshow(actions, aspect="auto", interpolation="nearest", cmap=cmap,
              vmin=0, vmax=1, extent=(0.5, T + 0.5, 1.5, -0.5))
    if is_noisy:
        for side in range(2):
            indices = np.flatnonzero(flips[side])
            ax.scatter((indices + 0.5) * T / bins + 0.5,
                       np.full(len(indices), side + 0.32), marker="|",
                       s=25, color="#f9a825", linewidths=1, label=None)
    ax.set(xlim=(0.5, T + 0.5), ylim=(1.5, -0.5), yticks=[0, 1],
           yticklabels=[agent_id, opponent_id], xlabel="Round",
           title=f"{agent_id} vs {opponent_id} — T={T}, match {rep + 1}")
    legend = [Patch(color="#43a047", label="Cooperate"),
              Patch(color="#e53935", label="Defect")]
    if is_noisy:
        legend.append(Patch(color="#f9a825", label="Observed incorrectly by opponent"))
    ax.legend(handles=legend, loc="upper center", bbox_to_anchor=(0.5, -0.25),
              ncol=len(legend), frameon=False, fontsize=8)
    fig.tight_layout()
    path = _destination(is_noisy,
                        f"interaction_{_name(agent_id)}_vs_{_name(opponent_id)}_T{T}_rep{rep}.png")
    try:
        fig.savefig(path, dpi=120)
    finally:
        plt.close(fig)
    return path
