"""Enhance the blog/news cover photos named in content/*/*.md ("Cover:" lines).

Moderate, realistic look: brighter, more contrast, warmer, richer greens and
blues (sky/water), a little sharpening. Conventional edits only; no AI
regeneration, so every original pixel relationship is preserved.

Originals are copied once to images/originals/ and every run starts from that
copy, so running it again never enhances twice. Delete a file in images/originals/
to re-enhance from a new photo. Needs Pillow only.
"""
import glob, os, shutil
from PIL import Image, ImageEnhance, ImageFilter, ImageOps, ImageChops

STRENGTH = 1.0  # 0.5 = subtle, 1.0 = default, 1.5 = stronger


def enhance(im, k=STRENGTH):
    im = ImageOps.exif_transpose(im).convert("RGB")
    im = ImageOps.autocontrast(im, cutoff=0.4)
    im = ImageEnhance.Brightness(im).enhance(1 + 0.06 * k)
    im = ImageEnhance.Contrast(im).enhance(1 + 0.10 * k)
    r, g, b = im.split()  # warmer, sunnier white balance
    im = Image.merge("RGB", (r.point(lambda x: min(255, int(x * (1 + 0.035 * k)))),
                             g, b.point(lambda x: int(x * (1 - 0.03 * k)))))
    h, s, v = im.convert("HSV").split()
    def band(lo, hi):  # soft mask on a hue range
        return h.point(lambda x: 255 if lo <= x <= hi else 0).filter(ImageFilter.GaussianBlur(4))
    s = Image.composite(s.point(lambda x: min(255, int(x * (1 + 0.20 * k)))), s, band(130, 190))  # blues
    s = Image.composite(s.point(lambda x: min(255, int(x * (1 + 0.14 * k)))), s, band(45, 115))   # greens
    s = s.point(lambda x: min(255, int(x * (1 + 0.06 * k))))
    im = Image.merge("HSV", (h, s, v)).convert("RGB")
    return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=int(70 * k), threshold=3))


def covers():
    seen = set()
    for f in glob.glob("content/*/*.md"):
        for line in open(f, encoding="utf-8"):
            if line.startswith("Cover:"):
                seen.add(line.split(":", 1)[1].strip())
    return sorted(c for c in seen if c)


if __name__ == "__main__":
    os.makedirs("images/originals", exist_ok=True)
    for c in covers():
        if not os.path.exists(c):
            print("missing:", c); continue
        orig = os.path.join("images/originals", os.path.basename(c))
        if not os.path.exists(orig):
            shutil.copy2(c, orig)
        out = enhance(Image.open(orig))
        out.save(c, quality=92, optimize=True) if c.lower().endswith((".jpg", ".jpeg")) else out.save(c)
        print("enhanced:", c)
