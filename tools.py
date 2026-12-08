#!/usr/bin/env python3
"""One script for the site's chores. Run from the repo root (the folder with build.py).

  python tools.py brochures ~/graphical_abstracts [--apply]   copy each paper's *_brochure.png/pdf into abstract_fig/,
                                                              point content/abstracts/<id>.md at them, shrink the PNG to 1100 px
  python tools.py clean [--apply]                             delete the old one-time scripts and *.bak* backups
Without --apply nothing changes (dry run).
"""
import re
import shutil
import sys
from pathlib import Path

APPLY = "--apply" in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith("--")]
say = lambda *a: print("DO  " if APPLY else "PLAN", *a)
WIDTH = 1100


def brochures(src):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    fig, md_dir = Path("abstract_fig"), Path("content/abstracts")
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    dests = {norm(d.name): d for d in fig.iterdir() if d.is_dir()}
    n = 0
    for folder in sorted(p for p in Path(src).expanduser().iterdir() if p.is_dir()):
        pdf = next(folder.glob("*_brochure.pdf"), None)
        png = next(folder.glob("*_brochure.png"), None)
        dest = dests.get(norm(folder.name))
        if not (pdf and png and dest):
            print(f"SKIP {folder.name}: no matching abstract_fig folder or brochure files")
            continue
        say(f"{folder.name}: copy brochure.pdf + brochure.png ({WIDTH}px)")
        if APPLY:
            shutil.copy2(pdf, dest / "brochure.pdf")
            with Image.open(png) as im:
                im = im.convert("RGB")
                if im.width > WIDTH:
                    im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)
                im.save(dest / "brochure.png", optimize=True)
        md = md_dir / f"{dest.name}.md"
        if md.exists():
            t = md.read_text(encoding="utf-8")
            t = re.sub(r"(?mi)^(Figures|Brochure):.*\n?", "", t)
            t = re.sub(r"(?mi)^Cover:.*$", f"Cover: abstract_fig/{dest.name}/brochure.png\nBrochure: abstract_fig/{dest.name}/brochure.pdf", t, count=1)
            if APPLY:
                md.write_text(t, encoding="utf-8")
        else:
            print(f"NOTE no {md}: create it or the card will not appear")
        n += 1
    print(f"{n} papers done.")


def clean():
    old = ["reorganize_repo.py", "add_brochures.py", "shrink_brochures.py", "card_simple.py", "card_direct.py", "card_mobile.py"]
    files = [Path(f) for f in old if Path(f).exists()]
    files += sorted(Path(".").glob("card_patch*.py")) + sorted(Path(".").glob("*.bak*")) + sorted(Path("generator").glob("*.bak*"))
    for f in files:
        say("delete", f)
        if APPLY:
            f.unlink()
    print(f"{len(files)} files." + ("" if APPLY else " Add --apply to delete them."))


if args[:1] == ["brochures"] and len(args) == 2 and Path("build.py").exists():
    brochures(args[1])
elif args[:1] == ["clean"] and Path("build.py").exists():
    clean()
else:
    sys.exit(__doc__)
