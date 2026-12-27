"""Matplotlib styling and pre-export checks for scientific figures."""

from itertools import combinations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import PathCollection
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.path import Path
from matplotlib.text import Text
from matplotlib.transforms import Bbox

SOFT = {
    "charcoal": "#3F4A59", "slate": "#7C8A99",
    "sage": "#3D8B80",     "sage_fill": "#D8ECE9",
    "steel": "#557FA6",    "steel_fill": "#DDE8F3",
    "rose": "#C26A70",     "rose_fill": "#F5DFE1",
    "ochre": "#C49145",    "grid": "#D8E0E8", "spine": "#94A3B8",
}

CMAP_FLAME = LinearSegmentedColormap.from_list(
    "soft_flame", ["#E8EFF5", "#F4E5CE", "#E0A47B", "#BD6356", "#8C3B3E"]
)
CMAP_MASK = LinearSegmentedColormap.from_list(
    "soft_sage", ["#F7F9FB", "#CBE3DF", "#7AB5AC", "#3D8B80"]
)


def apply_soft_style() -> None:
    """Apply compact, regular typography and muted axes before creating figures."""
    plt.rcParams.update({
        "figure.dpi": 300, "text.color": SOFT["charcoal"],
        "axes.prop_cycle": plt.cycler(color=[SOFT[k] for k in ("sage", "steel", "rose", "ochre", "charcoal")]),
        "font.family": "sans-serif",
        "font.sans-serif": ["Liberation Sans", "Arial", "DejaVu Sans"],
        "font.weight": "normal",
        "mathtext.fontset": "stixsans",
        "axes.titlesize": 9.6,    "axes.titleweight": "normal", "axes.titlepad": 7.0,
        "axes.labelsize": 8.8,    "axes.labelweight": "normal",
        "axes.labelcolor": SOFT["charcoal"], "axes.edgecolor": SOFT["spine"],
        "axes.linewidth": 0.8,
        "xtick.labelsize": 8.0,   "ytick.labelsize": 8.0,
        "xtick.color": SOFT["charcoal"], "ytick.color": SOFT["charcoal"],
        "legend.fontsize": 7.6,   "legend.frameon": True, "legend.facecolor": "#FFFFFF",
        "legend.framealpha": 0.94, "legend.edgecolor": "#E2E8F0",
        "lines.linewidth": 1.75,  "savefig.dpi": 300,
        "savefig.facecolor": "#FFFFFF", "savefig.bbox": "tight", "savefig.pad_inches": 0.06,
    })


def clean_axes(ax, grid_axis="both") -> None:
    """Style Cartesian axes. Pass grid_axis=None for image panels."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.minorticks_off()
    ax.grid(False, which="both")
    if grid_axis is not None:
        ax.grid(True, which="major", axis=grid_axis, color=SOFT["grid"], ls="--", lw=0.6, alpha=0.75)
    ax.set_axisbelow(True)


def _hits_line(path, box):
    # intersects_bbox can connect across missing samples. Test each run separately.
    valid = np.isfinite(path.vertices).all(axis=1)
    if valid.all():
        return len(valid) > 1 and path.intersects_bbox(box, filled=False)
    edges = np.flatnonzero(np.diff(valid, prepend=False, append=False))
    return any(
        Path(path.vertices[start:end]).intersects_bbox(box, filled=False)
        for start, end in edges.reshape(-1, 2) if end - start > 1
    )


def _hits_data(ax, box):
    """Intersect rendered paths, including sparse segments and unlabeled series."""
    for line in ax.lines:
        if not line.get_visible() or line.get_alpha() == 0:
            continue
        path = line.get_transform().transform_path(line.get_path())
        if line.get_linestyle() != "None" and _hits_line(path, box):
            return True
        if line.get_marker() not in (None, "None", "", " "):
            if _contains_point(box, path.vertices):
                return True
    for points in ax.collections:
        if not isinstance(points, PathCollection) or not points.get_visible():
            continue
        if np.all(points.get_alpha() == 0):
            continue
        offsets = points.get_offset_transform().transform(points.get_offsets())
        if _contains_point(box, offsets):
            return True
    return False


def _contains_point(box, points):
    x, y = np.ma.filled(points, np.nan).T
    return np.any((box.x0 <= x) & (x <= box.x1) & (box.y0 <= y) & (y <= box.y1))


def audit_layout(fig, *, spatial_axes=()):
    """Report collisions and distorted spatial axes on a drawn Agg canvas."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    issues = []
    boxes = []
    panels = []

    def add_text(text, owner):
        if text.get_visible() and text.get_text().strip():
            # Exclude the arrow pointing to the data from an annotation's text box.
            boxes.append((f"{owner} {text.get_text()!r}", Text.get_window_extent(text, renderer)))

    for text in fig.texts:
        add_text(text, "figure")
    for legend in fig.legends:
        if legend.get_visible():
            boxes.append(("figure legend", legend.get_window_extent(renderer)))

    for i, ax in enumerate(fig.axes):
        if not ax.get_visible():
            continue
        name = f"ax{i}"
        frame = ax.get_window_extent(renderer)
        panels.append((name, ax, frame))
        if ax in spatial_axes:
            width = abs(np.ptp(ax.get_xlim()))
            height = abs(np.ptp(ax.get_ylim()))
            if abs(frame.width / frame.height - width / height) >= 1e-2:
                issues.append(f"{name} has unequal physical scales")
        legend = ax.get_legend()
        if legend is not None and legend.get_visible():
            boxes.append((f"{name} legend", legend.get_window_extent(renderer)))
        for text in ax.texts:
            add_text(text, name)
        for inset in ax.child_axes:
            if inset.get_visible():
                boxes.append((f"{name} inset", inset.get_tightbbox(renderer)))

    for (first, a), (second, b) in combinations(boxes, 2):
        if a.fully_overlaps(b):
            issues.append(f"{first} overlaps {second}")
    for label, box in boxes:
        for name, ax, frame in panels:
            if not frame.fully_overlaps(box):
                continue
            if not (frame.contains(*box.min) and frame.contains(*box.max)):
                issues.append(f"{label} crosses {name} border")
            if _hits_data(ax, Bbox.intersection(frame, box)):
                issues.append(f"{label} overlaps {name} data")
    return issues


def save_checked(fig, filename, *, spatial_axes=(), **kwargs):
    """Fail before writing if the layout needs adjustment."""
    issues = audit_layout(fig, spatial_axes=spatial_axes)
    if issues:
        raise ValueError("Fix figure layout before export\n" + "\n".join(issues))
    fig.savefig(filename, **kwargs)
