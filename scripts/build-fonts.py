"""Compiles the UFO sources to variable, static and web fonts.

    python3 scripts/build-fonts.py                 everything
    python3 scripts/build-fonts.py --family=mono   one family
    python3 scripts/build-fonts.py --fast          variable fonts only
    python3 scripts/build-fonts.py --out=build     write to another folder
"""
import json
import os
import shutil
import sys
from pathlib import Path

os.environ.setdefault("SOURCE_DATE_EPOCH", "1798502400")      # reproducible timestamps

import ufoLib2
from fontTools.designspaceLib import DesignSpaceDocument
from fontTools.fontBuilder import FontBuilder
from fontTools.otlLib.builder import buildStatTable
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.removeOverlaps import removeOverlaps
from fontTools.ttLib.tables.ttProgram import Program
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"
VERSION = (SOURCES / "VERSION").read_text().strip()
FAMILIES = {"sans": "Infinite Sans", "serif": "Infinite Serif", "mono": "Infinite Mono"}
WEIGHTS = [(100, "Thin"), (200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold"), (900, "Black")]
COPYRIGHT = "Copyright 2026 The Infinite Project Authors (https://github.com/byinfinite-dev/font)"
LICENSE = "This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org"

args = sys.argv[1:]
option = lambda name, default=None: next((a.split("=", 1)[1] for a in args if a.startswith(f"--{name}=")), default)
FAST, OUT = "--fast" in args, Path(option("out", ROOT / "fonts"))


def style(name, ital):
    return (name + " Italic").replace("Regular Italic", "Italic") if ital else name


def names(sub_weight, ital):
    rib = sub_weight in ("Regular", "Bold"); sub = style(sub_weight, ital); ps = f"{FILE}-{sub.replace(' ', '')}"
    d = dict(copyright=COPYRIGHT, familyName=FAMILY if rib else f"{FAMILY} {sub_weight}", styleName=sub if rib else ("Italic" if ital else "Regular"), uniqueFontIdentifier=f"{VERSION};BYIN;{ps}",
             fullName=f"{FAMILY} {sub}", version=f"Version {VERSION}", psName=ps, manufacturer="byInfinite", designer="byInfinite", vendorURL="https://github.com/byinfinite-dev",
             designerURL="https://github.com/byinfinite-dev", licenseDescription=LICENSE, licenseInfoURL="https://openfontlicense.org")
    if not rib: d["typographicFamily"], d["typographicSubfamily"] = FAMILY, sub
    return d


def rename(font, sub_weight, ital):
    keep = [r for r in font["name"].names if r.nameID > 255]
    font["name"].names = []
    FontBuilder(font=font).setupNameTable(names(sub_weight, ital), mac=False)
    font["name"].names += [r for r in keep if r.platformID == 3]
    bold = sub_weight == "Bold"
    font["OS/2"].fsSelection = 0x80 | (0x20 if bold else 0) | (0x01 if ital else 0) | (0x40 if not bold and not ital else 0)
    font["head"].macStyle = (1 if bold else 0) | (2 if ital else 0)


def smooth(font):
    """ask rasterizers for smooth edges at every size"""
    g = newTable("gasp"); g.version = 1; g.gaspRange = {0xFFFF: 0x000F}; font["gasp"] = g
    pr = newTable("prep"); pr.program = Program(); pr.program.fromBytecode(bytes([0xB8, 0x01, 0xFF, 0x85, 0xB0, 0x04, 0x8D])); font["prep"] = pr
    font["maxp"].maxStackElements = max(font["maxp"].maxStackElements, 256); font["head"].flags |= 8


def despeckle(font):
    """drop microscopic contours left over from merging overlaps"""
    gs, glyf = font.getGlyphSet(), font["glyf"]
    for n in font.getGlyphOrder():
        rec = DecomposingRecordingPen(gs); gs[n].draw(rec); cs, cur = [], []
        for op in rec.value:
            cur.append(op)
            if op[0] == "closePath": cs.append(cur); cur = []
        good = []
        for c in cs:
            a = AreaPen()
            for o, v in c: getattr(a, o)(*v)
            if abs(a.value) > 500: good.append(c)
        if len(good) < len(cs):
            pen = TTGlyphPen(None)
            for c in good:
                for o, v in c: getattr(pen, o)(*v)
            glyf[n] = pen.glyph()


def hint(path):
    """vertical hinting for crisp small text on low resolution Windows screens"""
    from ttfautohint import ttfautohint
    tmp = str(path) + ".hinted"
    ttfautohint(in_file=str(path), out_file=tmp, hinting_range_min=8, hinting_range_max=50, hinting_limit=200, increase_x_height=14, default_script="latn", fallback_script="latn", no_info=True)
    os.replace(tmp, path)


def woff2(src, dst):
    f = TTFont(src); f.flavor = "woff2"; f.save(dst)


def compile_fonts(path, ital):
    from ufo2ft import compileVariableTTF
    ds = DesignSpaceDocument.fromfile(path); ds.loadSourceFonts(ufoLib2.Font.open)
    vf = compileVariableTTF(ds, useProductionNames=False, optimizeGvar=True, flattenComponents=True)
    smooth(vf); rename(vf, "Regular", ital)
    vf["name"].setName(FILE + ("Italic" if ital else ""), 25, 3, 1, 0x409)
    for n in vf.getGlyphOrder():                               # overlapping outlines are intentional in variable fonts
        g = vf["glyf"][n]
        if g.numberOfContours > 0: g.flags[0] |= 0x40
    buildStatTable(vf, [dict(tag="wght", name="Weight", values=[dict(value=w, name=n, **({"flags": 2, "linkedValue": 700} if w == 400 else {})) for w, n in WEIGHTS]),
                        dict(tag="ital", name="Italic", values=[dict(value=1, name="Italic") if ital else dict(value=0, name="Roman", flags=2, linkedValue=1)])], elidedFallbackName=2, macNames=False)
    vf["OS/2"].recalcUnicodeRanges(vf); vf["OS/2"].recalcCodePageRanges(vf)
    base = OUT / FILE; dirs = {k: base / k for k in ("variable", "ttf", "webfonts")}
    for d in dirs.values(): d.mkdir(parents=True, exist_ok=True)
    vpath = dirs["variable"] / f"{FILE}{'-Italic' if ital else ''}[wght].ttf"
    vf.save(vpath); woff2(vpath, dirs["webfonts"] / f"{FILE}-Variable{'Italic' if ital else ''}.woff2")
    if FAST: return
    split(vpath, "Italic" if ital else "", dirs["webfonts"] / "subsets")
    for w, n in WEIGHTS:
        f = instancer.instantiateVariableFont(TTFont(vpath), {"wght": w}); removeOverlaps(f); despeckle(f)
        for t in ("STAT", "prep"):
            if t in f: del f[t]
        rename(f, n, ital); f["OS/2"].usWeightClass = w
        sub = style(n, ital).replace(" ", ""); q = dirs["ttf"] / f"{FILE}-{sub}.ttf"
        f.save(q); hint(q); woff2(q, dirs["webfonts"] / f"{FILE}-{sub}.woff2")


SUBSETS = dict(
    vietnamese=[(0x102, 0x103), (0x110, 0x111), (0x128, 0x129), (0x168, 0x169), (0x1A0, 0x1A1), (0x1AF, 0x1B0), (0x300, 0x301), (0x303, 0x304), (0x308, 0x309), (0x323, 0x323), (0x329, 0x329), (0x1EA0, 0x1EF9), (0x20AB, 0x20AB)],
    greek=[(0x370, 0x3FF)],
    cyrillic=[(0x301, 0x301), (0x400, 0x45F), (0x490, 0x491), (0x4B0, 0x4B1), (0x20B4, 0x20B4), (0x20BD, 0x20BD), (0x2116, 0x2116)],
    latin=[(0x0, 0xFF), (0x131, 0x131), (0x152, 0x153), (0x2BB, 0x2BC), (0x2C6, 0x2C6), (0x2DA, 0x2DA), (0x2DC, 0x2DC), (0x304, 0x304), (0x308, 0x308), (0x329, 0x329), (0x2000, 0x206F), (0x20AC, 0x20AC),
           (0x2122, 0x2122), (0x2190, 0x2199), (0x2212, 0x2212), (0x2215, 0x2215), (0x221E, 0x221E), (0x2713, 0x2713)],
)


def split(vpath, tail, folder):
    """one small web font per script, with the unicode-range each one covers"""
    from fontTools import subset
    everything = set(TTFont(vpath).getBestCmap()); done, out = set(), {}
    pick = lambda rs: {c for c in everything if any(a <= c <= b for a, b in rs)}
    sets = {k: pick(v) for k, v in SUBSETS.items()}
    rest = everything - set().union(*sets.values())
    sets["cyrillic-ext"] = {c for c in rest if 0x400 <= c < 0x530} | {0x301}
    sets["latin-ext"] = {c for c in rest if c < 0x370 or 0x1D00 <= c < 0x2000 or 0x2C60 <= c < 0x2C80 or c >= 0xA700 or 0x20A0 <= c < 0x20D0}
    sets["symbols"] = rest - sets["cyrillic-ext"] - sets["latin-ext"]
    folder.mkdir(parents=True, exist_ok=True)
    for name in ("symbols", "cyrillic-ext", "cyrillic", "greek", "vietnamese", "latin-ext", "latin"):
        o = subset.Options(); o.layout_features = ["*"]; o.name_IDs = ["*"]; o.notdef_outline = True; o.flavor = "woff2"
        f = TTFont(vpath); s = subset.Subsetter(o); s.populate(unicodes=sets[name] | {0x20}); s.subset(f); f.flavor = "woff2"
        f.save(folder / f"{FILE}-Variable{tail}-{name}.woff2")
        cs, runs = sorted(sets[name]), []
        for c in cs:
            if runs and c == runs[-1][1] + 1: runs[-1][1] = c
            else: runs.append([c, c])
        out[name] = ", ".join(f"U+{a:04X}" if a == b else f"U+{a:04X}-{b:04X}" for a, b in runs)
    (folder / f"ranges{tail}.json").write_text(json.dumps(out, indent=2) + "\n")


for key in [option("family")] if option("family") else FAMILIES:
    FAMILY = FAMILIES[key]
    FILE = FAMILY.replace(" ", "")
    if not FAST:
        shutil.rmtree(OUT / FILE, ignore_errors=True)
    for ital in (False, True):
        source = SOURCES / FILE / f"{FILE}{'-Italic' if ital else ''}.designspace"
        if source.exists():
            compile_fonts(source, ital)
    print(f"{FAMILY}: done")
