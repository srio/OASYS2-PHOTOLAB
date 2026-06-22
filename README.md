# OASYS2-PHOTOLAB

OASYS2 extension to process photographies, by srio.

Ported from [OASYS1-photolab](https://github.com/srio/OASYS1-photolab) to the
OASYS2 framework (PyQt6 / `oasys2.*` API).

## Widgets

- **Tools**
  - *File reader* — read an image file (matplotlib) and emit it as a numpy array / `PLPhoto`.
  - *File Selector* — browse and select an image file.
- **Viewers**
  - *Viewer (matplotlib)* — display an image, optional axes / colormap / info.
- **Filters**
  - *Sketch* — image filter widget.

## Install (developer / editable)

```
git clone https://github.com/srio/OASYS2-PHOTOLAB
cd OASYS2-PHOTOLAB
python -m pip install -e . --no-deps --no-build-isolation
```

## License

MIT — see [LICENSE](LICENSE).
