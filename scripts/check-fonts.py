"""Checks the compiled fonts: coverage, names, metrics, fixed width, and that they match the sources.

    python3 scripts/check-fonts.py                     check fonts/
    python3 scripts/check-fonts.py --compare=PATH      also compare with a fresh build in PATH
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from glyphsets import unicodes_per_glyphset

ROOT = Path(__file__).resolve().parent.parent
FAMILIES = {"InfiniteSans": 18, "InfiniteSerif": 9, "InfiniteMono": 18}
SETS = ["GF_Latin_Core", "GF_Latin_Kernel", "GF_Latin_Vietnamese", "GF_Latin_Plus", "GF_Latin_African", "GF_Cyrillic_Core", "GF_Cyrillic_Plus", "GF_Greek_Core"]
WEIGHTS = {"Thin": 100, "ExtraLight": 200, "Light": 300, "Regular": 400, "Medium": 500, "SemiBold": 600, "Bold": 700, "ExtraBold": 800, "Black": 900}
compare = next((Path(a.split("=", 1)[1]) for a in sys.argv[1:] if a.startswith("--compare=")), None)
version = float((ROOT / "sources" / "VERSION").read_text())
errors = []


def expect(ok, message):
    if not ok:
        errors.append(message)


def check(path, family):
    font = TTFont(path)
    name, os2, hhea = font["name"], font["OS/2"], font["hhea"]
    label = path.name
    cmap = set(font.getBestCmap())
    for s in SETS:
        missing = set(unicodes_per_glyphset(s)) - cmap
        expect(not missing, f"{label}: {len(missing)} characters missing from {s}")
    expect(abs(font["head"].fontRevision - version) < 0.0006, f"{label}: version {font['head'].fontRevision:.3f}, expected {version}")
    expect(name.getDebugName(9) == "byInfinite", f"{label}: designer name is wrong")
    expect("SIL Open Font License" in (name.getDebugName(13) or ""), f"{label}: licence text is missing")
    expect((os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap) == (hhea.ascent, hhea.descent, hhea.lineGap), f"{label}: vertical metrics disagree")
    tallest = font["glyf"][font.getBestCmap()[0x1EAE]].yMax
    expect(tallest <= hhea.ascent, f"{label}: Vietnamese capitals do not fit the line height")
    glyf = font["glyf"]
    boxes = [glyf[g] for g in font.getGlyphOrder() if glyf[g].numberOfContours]
    expect(max(b.yMax for b in boxes) <= os2.usWinAscent and -min(b.yMin for b in boxes) <= os2.usWinDescent, f"{label}: glyphs would be clipped on Windows")
    if family == "InfiniteMono":
        widths = {w for w, _ in font["hmtx"].metrics.values()}
        expect(widths <= {0, 1200}, f"{label}: widths differ, {sorted(widths)}")
        expect(font["post"].isFixedPitch == 1, f"{label}: not marked as fixed pitch")
    if "fvar" in font:
        axis = font["fvar"].axes[0]
        expect((axis.axisTag, axis.minValue, axis.defaultValue, axis.maxValue) == ("wght", 100, 400, 900), f"{label}: weight axis is wrong")
    else:
        style = path.stem.split("-")[1].replace("Italic", "") or "Regular"
        expect(os2.usWeightClass == WEIGHTS[style], f"{label}: weight class {os2.usWeightClass}")


def same(a, b):
    """compare what matters for users: characters, widths and shapes, with a rounding tolerance"""
    x, y = TTFont(a), TTFont(b)
    if x.getBestCmap() != y.getBestCmap() or x["hmtx"].metrics.keys() != y["hmtx"].metrics.keys():
        return False
    for g in x.getGlyphOrder():
        if abs(x["hmtx"][g][0] - y["hmtx"][g][0]) > 2:
            return False
        p, q = x["glyf"][g], y["glyf"][g]
        if bool(p.numberOfContours) != bool(q.numberOfContours):
            return False
        if p.numberOfContours and any(abs(getattr(p, k) - getattr(q, k)) > 3 for k in ("xMin", "yMin", "xMax", "yMax")):
            return False
    return True


for family, count in FAMILIES.items():
    base = ROOT / "fonts" / family
    statics = sorted((base / "ttf").glob("*.ttf"))
    expect(len(statics) == count, f"{family}: {len(statics)} static fonts, expected {count}")
    expect(len(list((base / "webfonts").glob("*.woff2"))) == count + count // 9, f"{family}: web fonts are missing")
    for path in [*sorted((base / "variable").glob("*.ttf")), *statics]:
        check(path, family)
    if compare:
        for path in sorted((base / "variable").glob("*.ttf")):
            fresh = compare / family / "variable" / path.name
            expect(fresh.exists() and same(path, fresh), f"{path.name}: differs from a fresh build, run \"npm run build:fonts\" and commit the result")

if errors:
    print("\n".join(errors))
    sys.exit(f"{len(errors)} problem(s) found")
print("All fonts passed.")
