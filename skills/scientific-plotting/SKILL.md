---
name: scientific-plotting
description: Create, revise, or check scientific plots from measurements, simulations, or analytical models. Use for research figures such as comparison curves, distributions, spectra, spatial fields, and multi-panel figures, including Matplotlib styling and layout checks.
---

# Scientific plotting

## Choose the evidence

- Identify the comparison or trend the reader should see. Use the supplied observations, computed results, or stated equations. If essential inputs are missing, ask for them or provide runnable plotting code with the expected inputs. Label illustrative data explicitly.
- Show the evidence directly. For example, show convergence with error versus resolution, compare two methods against a reference on common axes, or locate a discrepancy with a residual field. Use a diagram when the user asks for one.
- Preserve units, sampling, missing values, and uncertainty semantics. Label quantities and units on axes and colorbars. Identify any normalization, aggregation, or interval definition in the caption. Keep scales and color limits consistent across panels comparing the same quantity.

## Style the figure

Follow the user's plotting stack and target venue. Otherwise use the Matplotlib defaults below. For another stack, translate the style and perform equivalent layout checks.

- Use regular sans-serif type throughout. Aim for 2–4 words per panel title, excluding panel letters. Put parameters and explanations in the caption. At final size use 9.6 pt titles, 8.8 pt labels, 8 pt ticks, 7.6 pt legends, and 7.2–7.5 pt notes. Choose a font covering the requested language.
- Use sage for the primary result, steel for a comparison, ochre for a secondary baseline, rose for errors, and charcoal for analytical references and text. Keep each series recognizable across panels with consistent colors and distinct dashes or markers. Use the matching pale fills at 0.50–0.65 opacity for bands.
- For Cartesian curves, hide the top and right spines, remove minor ticks, and put thin dashed major grids behind the data. Omit grids over images. Start with 9.6 by 3.65 inches for two side-by-side panels and adjust for the final column width.

## Use the Matplotlib helper

Put [scripts/soft_plot.py](scripts/soft_plot.py) on the import path, or copy it beside a standalone plotting script. It requires Matplotlib and NumPy. For headless execution, set `MPLBACKEND=Agg` before starting Python. This example assumes measured arrays and axis labels with units are already available.

```python
import matplotlib.pyplot as plt
from soft_plot import SOFT, apply_soft_style, clean_axes, save_checked

apply_soft_style()
fig, ax = plt.subplots(figsize=(4.8, 3.65), layout="constrained")
ax.plot(x, reference, "--", color=SOFT["charcoal"], label="Reference")
ax.plot(x, measured, "o", color=SOFT["sage"], ms=3, label="Measured")
ax.set(xlabel=x_label, ylabel=y_label)
clean_axes(ax)
ax.legend(loc="best")
save_checked(fig, "comparison.png")
plt.close(fig)
```

## Preserve spatial scale

For a two-dimensional physical slice, put the streamwise direction horizontally when applicable. Align array indices, coordinate directions, and the image origin. Use physical cell edges for `extent` on uniform grids or `pcolormesh` with actual edges for nonuniform grids. Convert both axes to the same length unit and use `aspect="equal"`. A rectangular domain should remain rectangular. This rule applies to spatial coordinates, not arbitrary heatmaps.

For two long slices, start with vertically stacked equal-size panels, `sharex=True`, and a 9.6 by 3.25 inch canvas. Use slim colorbars outside each field, e.g. `fig.colorbar(image, cax=ax.inset_axes([1.03, 0, 0.025, 1]))`. Call `clean_axes(ax, grid_axis=None)`. The helper provides `CMAP_FLAME` for thermal fields and `CMAP_MASK` for weights or masks. For signed residuals use a diverging scale centered on zero.

Pass the spatial panels to `save_checked(fig, path, spatial_axes=[ax1, ax2])`. For linear spatial axes it checks the rendered panel size against the visible physical spans, requiring $|W/H - L_x/L_y| < 10^{-2}$. Verify the limits against the data separately.

## Check before delivery

Run `audit_layout(fig, spatial_axes=...)` from the helper or use `save_checked`, which runs it before writing. Reposition legends, text, or insets and rerun until the issue list is empty. Keep legends within clear areas or reserve a dedicated margin outside the axes.

The audit checks legend, annotation text, and child inset boxes against each other, panel borders, line paths, and scatter centers. Inspect a rendered preview at delivery size for tick and title collisions, clipping, marker edges, filled regions, and any obscured field details. Repeat after layout or backend changes.

Default to a tightly cropped white PNG at 300 DPI. Honor requested dimensions and formats, including vector output. Verify the exported file and report any checks that could not be run.
