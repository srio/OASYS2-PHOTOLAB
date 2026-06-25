# OASYS2-PHOTOLAB

OASYS2 add-on for processing photographs as drag-and-drop workflows. Port of
OASYS1-photolab to the OASYS2 framework (PyQt6 / `oasys2.*` API). Widgets live on
the Orange3/OASYS canvas; each is an `OWWidget` that receives an image, transforms
it, and passes the result to the next widget. End goal: a Lightroom-like toolbox
(thumbnail browser, interactive viewer, adjustments, artistic filters) where the
"document" is the saved workflow.

## Commands
- Install (editable, dev): `python -m pip install -e . --no-deps --no-build-isolation`
- Test a widget standalone: `python orangecontrib/photolab/widgets/<category>/<ow_file>.py`
  (each widget has a `__main__` block that opens it in a bare QApplication)
- On the canvas, widgets appear under the **PHOTO LAB** category.

## Project layout
- `orangecontrib/photolab/util/photolab_objects.py` — core data objects:
  `PLPhoto` (image + url) and `PLFilter` (operations + `to_python_code()`).
- `orangecontrib/photolab/widgets/gui/ow_photolab_widget.py` — shared base class
  `OWPhotolabWidget` (control area + tabbed main area Preview/Info/Script,
  `process()` -> `process_specific()` template method, matplotlib preview).
- `orangecontrib/photolab/widgets/{tools,viewers,filters}/` — widget categories,
  each a separate `oasys2.widgets` entry point in `setup.py`.
- Icons in `<category>/icons/`, registered via `package_data` in `setup.py`.

## Widget conventions (match the existing widgets exactly)
- Qt imports go through `AnyQt` (`from AnyQt.QtWidgets import ...`), never `PyQt6` directly.
- Use `oasys2.widget.gui as oasysgui` and `orangewidget.gui as gui` for controls.
- Declare sockets with `Input`/`Output` from `orangewidget.widget`, `auto_summary=False`.
- Persisted fields use `Setting(...)`. Set `want_main_area = 1` for widgets with a preview.
- Every widget module ends with `add_widget_parameters_to_module(__name__)`.
- New widget => register it: place it in the right category package, give it a unique
  `priority`, and make sure the category is in `setup.py` ENTRY_POINTS.

## Architecture decisions (do not drift from these)
- `PLPhoto` is the unit passed between widgets; images are always numpy arrays, RGB.
- Non-destructive = `PLPhoto` carries an ordered list of operations (the "recipe").
  Saving a workflow serializes that list; filters append an operation instead of only
  baking pixels. This is the core mechanism — keep it intact.
- Two viewer backends by role: keep **matplotlib** for the inspection viewer; use
  **pyqtgraph** `ImageView` for the interactive editor (numpy-native, built-in level
  controls, and `RectROI` + `getArrayRegion()` for crop).
- Every artistic filter subclasses `PLFilter` (name, params, `apply(ndarray)->ndarray`,
  `to_python_code()`). The widget is thin GUI over the filter object.

## Gotchas
- OpenCV is BGR; matplotlib/Pillow/pyqtgraph are RGB — convert at the boundaries.
- OpenCV NPR functions want uint8 [0,255]; much of scikit-image wants float [0,1].
  Centralize all conversions in `util/image_convert.py`.
- numpy -> QImage: respect row stride (`bytesPerLine`) or images shear.
- Generate thumbnails off the GUI thread (`QThreadPool` / `QRunnable`).
- Install `opencv-contrib-python` (needed for `cv2.xphoto.oilPainting`), NOT plain
  `opencv-python`, and never both at once.

## Roadmap
Phased plan in @./DEVELOPMENT_PLAN.md. Current status: Phase 0 (foundation refactor)
not started. Work one phase at a time and update the status checkboxes there.
