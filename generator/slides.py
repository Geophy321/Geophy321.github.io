"""Extra photos for the "Research and professional work" slideshow.

Drop photos into images/hero/ named fig022.jpg, fig023.jpg, fig024.jpg ... (any
text after the number is fine, e.g. fig022-dam-survey.jpg; jpg/jpeg/png/webp).
Any figure numbered 22 or higher is picked up automatically, in number order.
At build time each photo is cropped to the same size as the first photo and
colour-enhanced (needs Pillow; without it the originals are used and CSS crops
them to the same frame). Results go to dist/images/slides/, originals untouched.
"""
import re
from pathlib import Path

SIZE = (1910, 915)  # same frame as images/hero/fig02-research.jpg
EXT = {".jpg", ".jpeg", ".png", ".webp"}
PAT = re.compile(r"^fig(?:ure)?[-_ ]?0*(\d+)", re.I)


def find(root):
    found = []
    for f in (Path(root) / "images" / "hero").iterdir():
        m = PAT.match(f.stem)
        if m and f.suffix.lower() in EXT and int(m.group(1)) >= 22:
            found.append((int(m.group(1)), f))
    return [f for _, f in sorted(found)]


def find_paths(root):
    """Site paths the slides will have after process() (only names; no image work)."""
    try:
        import PIL  # noqa: F401
        return [f"images/slides/{f.stem}.jpg" for f in find(root)]
    except ImportError:
        return [f"images/slides/{f.name}" for f in find(root)]


def process(root, out):
    """Write equal-size enhanced copies to out/images/slides/; return their site paths."""
    files = find(root)
    dest = Path(out) / "images" / "slides"
    if files:
        dest.mkdir(parents=True, exist_ok=True)
    paths = []
    for f in files:
        target = dest / (f.stem + ".jpg")
        try:
            from PIL import Image, ImageOps
            from enhance_covers import enhance
            im = enhance(Image.open(f))
            im = ImageOps.fit(im, SIZE, Image.LANCZOS, centering=(0.5, 0.4))
            im.save(target, quality=90, optimize=True)
        except ImportError:  # shortcut: no Pillow, ship the original; CSS object-fit keeps the frame equal
            target = dest / f.name
            target.write_bytes(f.read_bytes())
        paths.append(f"images/slides/{target.name}")
    return paths
