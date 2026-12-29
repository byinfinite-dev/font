"""Checks the UFO sources: all weights must contain the same glyphs with the same structure, or they cannot be interpolated."""
import sys
from pathlib import Path

import ufoLib2
from fontTools.designspaceLib import DesignSpaceDocument

ROOT = Path(__file__).resolve().parent.parent
version = tuple(int(x) for x in (ROOT / "sources" / "VERSION").read_text().strip().split("."))
errors = []


def structure(glyph):
    return [tuple(p.type for p in contour) for contour in glyph], [c.baseGlyph for c in glyph.components]


for path in sorted((ROOT / "sources").glob("*/*.designspace")):
    document = DesignSpaceDocument.fromfile(path)
    masters = [(s.filename, ufoLib2.Font.open(path.parent / s.filename)) for s in document.sources]
    first_name, first = masters[0]
    for name, font in masters:
        if (font.info.versionMajor, font.info.versionMinor) != version:
            errors.append(f'{name}: version does not match sources/VERSION, run "node scripts/sync-version.mjs"')
        for missing in set(first.keys()) ^ set(font.keys()):
            errors.append(f"{name}: glyph {missing} does not exist in every weight")
        for glyph in font:
            if glyph.name not in first:
                continue
            other = first[glyph.name]
            if structure(glyph) != structure(other):
                errors.append(f"{name}: {glyph.name} has other contours or points than in {first_name}")
            if sorted(glyph.unicodes) != sorted(other.unicodes):
                errors.append(f"{name}: {glyph.name} has other Unicode values than in {first_name}")
            if {a.name for a in glyph.anchors} != {a.name for a in other.anchors}:
                errors.append(f"{name}: {glyph.name} has other anchors than in {first_name}")
            if path.parent.name == "InfiniteMono" and glyph.width not in (0, 1200):
                errors.append(f"{name}: {glyph.name} is {glyph.width} units wide, expected 1200")

if errors:
    print("\n".join(errors[:60]))
    sys.exit(f"{len(errors)} problem(s) found in the sources")
print("All sources passed.")
