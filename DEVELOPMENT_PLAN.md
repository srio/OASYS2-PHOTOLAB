# OASYS2-PHOTOLAB — Development Plan

A phased roadmap to grow OASYS2-PHOTOLAB into a Lightroom-style, workflow-based
image toolbox on the OASYS2 canvas. Read alongside `CLAUDE.md`, which holds the
durable conventions and gotchas. Work one phase at a time; check items off as they land.

## Goals
1. Thumbnail grid to browse images in a selected folder.
2. Viewers: keep the matplotlib one; add a pyqtgraph interactive viewer. Image is
   always numpy-compatible.
3. Basic viewer controls (intensity, contrast, gamma, saturation, clarity) + crop.
4. A collection of artistic / canvas-like filters, each as a widget.
5. Non-destructive editing via saved workflows (deferred RAW support).

## Libraries
| Library | Role | Notes |
|---|---|---|
| numpy | image lingua franca | every image is an ndarray (RGB) |
| Pillow | I/O + simple filters | `ImageFilter`, `ImageOps.posterize`, format breadth |
| opencv-contrib-python | artistic filters + fast ops | NPR: `stylization`, `pencilSketch`, `edgePreservingFilter`, `detailEnhance`; `xphoto.oilPainting`. Use the **contrib** build; do not also install `opencv-python`. |
| scikit-image | scientific/artistic filters | `filters.unsharp_mask` (clarity), `exposure.adjust_gamma` |
| pyqtgraph | interactive editor viewer | PyQt6-native, numpy-native `ImageView`, built-in levels + `RectROI` crop |
| matplotlib | inspection viewer | keep the existing widget |
| rawpy | RAW (deferred) | `rawpy.imread().postprocess()` -> numpy |

Add `pyqtgraph`, `opencv-contrib-python`, `scikit-image`, `Pillow` to
`INSTALL_REQUIRES` in `setup.py` as their phases land.

---

## Phase 0 — Foundation refactor (no new widgets, unblocks everything)
- [ ] Extend `PLPhoto` with an `operations` list + `source` reference, and a
      `render()` that replays operations from the source.
- [ ] Add `PLPhoto.to_dict()` / `from_dict()` (JSON) for workflow save/load.
- [ ] Generalize `PLFilter` into a base class: `name`, `params` dict,
      `apply(ndarray) -> ndarray`, `to_python_code()`.
- [ ] Create `util/image_convert.py`: numpy<->QImage, RGB<->BGR, float[0,1]<->uint8[0,255].
- [ ] Keep backward compatibility with the existing `PLPhoto(url=...)` usage.

## Phase 1 — Thumbnail grid directory browser (Tools)
- [ ] New widget: pick a folder, show thumbnails in a `QListView` (IconMode) or `QListWidget`.
- [ ] Thumbnail generation on a `QThreadPool` / `QRunnable`; cache with `QPixmapCache`.
- [ ] On selection, emit a `PLPhoto` (and filename) on the existing output sockets.
- [ ] Replaces the single-file `QTreeView` selector for browsing; keep the old one too.
- [ ] Remove the hardcoded `/Users/srio/Desktop/` root; default to home or last-used dir.

## Phase 2 — pyqtgraph interactive viewer (Viewers)
- [ ] New viewer wrapping `pyqtgraph.ImageView`, input `numpy.ndarray` / `PLPhoto`.
- [ ] Same socket types as the matplotlib viewer so it drops into existing workflows.
- [ ] Verify RGB handling (pyqtgraph expects RGB; transpose/axis order as needed).

## Phase 3 — Adjustments + crop (on the pyqtgraph viewer or a dedicated Adjust widget)
- [ ] Sliders: brightness/intensity, contrast (scale around mid-gray), gamma
      (`skimage.exposure.adjust_gamma`), saturation (HSV scale).
- [ ] Clarity = local-contrast: `skimage.filters.unsharp_mask` with large radius, low amount.
- [ ] Crop via `pyqtgraph.RectROI`; on confirm, `roi.getArrayRegion(image, imageItem)`.
- [ ] Each adjustment appends an operation to the `PLPhoto` recipe (Phase 0).

## Phase 4 — Artistic filter collection (Filters)
One thin widget per filter, all subclassing `PLFilter`. Starter set:
- [ ] Watercolor — `cv2.stylization`
- [ ] Pencil sketch (gray + color) — `cv2.pencilSketch`
- [ ] Oil painting — `cv2.xphoto.oilPainting` (needs contrib build)
- [ ] Cartoon — bilateral filter + adaptive-threshold edge overlay
- [ ] Edge-preserving smooth — `cv2.edgePreservingFilter`
- [ ] Emboss / Contour — Pillow `ImageFilter`
- [ ] Posterize / color-quantize — Pillow or k-means for a flat painterly look
- [ ] (stretch) Pointillism / mosaic / halftone — custom

## Phase 5 — Workflow save/load + batch (the non-destructive payoff)
- [ ] Widget to serialize the current `PLPhoto.operations` to JSON and reload it.
- [ ] Batch widget: folder (Phase 1) + saved recipe -> apply to every image, write out.
- [ ] Confirm OASYS canvas-level workspace save still round-trips these widgets.

---

## Status
Phase 0: not started · Phases 1–5: pending. Update this section as phases complete.
