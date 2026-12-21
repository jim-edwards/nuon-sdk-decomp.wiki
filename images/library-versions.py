# Regenerate with: python3 images/library-versions.py images/library-versions.svg
"""Writes images/library-versions.svg: each library's version in each SDK
release, from VM Labs' release notes, the SDKs we have and the games."""
import html
import sys

COLS = [
    ("Feb 2000", "18 Feb 2000", "have"),
    ("0.82", "25 Oct 2000", "notes"),
    ("0.831 / 0.832", "1-14 Dec 2000", "notes"),
    ("0.84", "19 Dec 2000", "notes"),
    ("0.85 beta", "12 Feb 2001", "notes"),
    ("0.85", "12 Mar 2001", "notes"),
    ("May 2001", "in SI-XL, IS3", "games"),
    ("0.86.2", "14 Jun 2001", "have"),
    ("Release 1", "29 Oct 2001", "have"),
    ("Release 2", "19 Dec 2001", "have"),
]
# None: not known; "-": didn't exist; "*x": x, a change with no version
ROWS = [
    ("Tools", None),
    ("mgcc", ["egcs 1.1.1", "egcs", "egcs", "egcs", "gcc 2.95.2", "gcc 2.95.2", "2.95.2 ?", "gcc 2.95.3", "gcc 2.95.3", "gcc 2.95.3"]),
    ("llama", ["2.51", "2.59", "2.6.4", "2.6.8", "2.74", None, None, "2.80", "2.83", "2.84"]),
    ("vmld", ["2.8.1", None, None, None, "2.9.10", None, None, "2.9.14", "2.9.15", "2.9.15"]),
    ("Runtime", None),
    ("newlib 1.7.0", ["nuon 6", None, "*file fix", None, "nuon 10", "nuon 11", None, "nuon 12", "nuon 13", "nuon 13"]),
    ("libgcc", ["egcs", None, None, None, "2.95.2", "2.95.2", "2.95.2 sjlj", "2.95.2 sjlj", "2.95.3 dwarf", "2.95.3 dwarf"]),
    ("crt0 (crtcore)", [None, None, "*comm fix", "*nuon57 fix", None, "*CVS tags", "1.24", "1.24", "1.27", "1.27"]),
    ("crt0 (c_patches)", ["-", None, None, None, None, None, "1.12.2.5", "1.14", "1.21", "1.21"]),
    ("crt0 (patch.s)", ["-", None, None, None, None, None, "1.24.2.6", "1.31", "1.43", "1.43"]),
    ("Libraries", None),
    ("libmutil", ["1.25", "*changed", None, "1.27", "1.29", "1.29", None, "1.31", "1.31", "1.31"]),
    ("libmml2d", ["2.08", "*for mGL", "2.21", "2.22", "2.23", "2.24", None, "2.24", "2.27", "2.28"]),
    ("libmml3d", ["1.08", None, None, "1.09", "1.09", "1.09", None, "1.09", "1.10", "1.10"]),
    ("libmltxt", ["2.3", "*for mGL", "2.4", None, "2.4", "2.4", None, "2.4", "2.4", "2.4"]),
    ("libmgl", [".72", "*major", ".83", ".84", ".84", ".84", None, ".86", ".87", ".87"]),
    ("libm3dl", ["2.98", None, None, "3.05", "3.05", "3.05", "3.05", "3.05", "3.05", "3.05"]),
    ("libnise", ["0.95", None, None, "1.51", "1.51", "1.52", "1.54", "1.52", "1.552", "1.552"]),
    ("librombios", ["0.62", None, "*r15 fix", None, "1.03.15", "1.03.16", None, "1.04.00.86", "3.0.0.87", "3.0.0.88"]),
    ("libpe", ["-", None, "*r15 fix", None, None, "*HostPutString", None, "1.04.00.86", "< 3.0.0.88", "3.0.0.88"]),
    ("libjpeg", ["6a", None, None, None, "6a", "6a", None, "6a", "6a", "6a"]),
    ("libsynth", ["1.2", None, None, None, "1.4", "1.4", None, "1.4", "1.43", "1.43"]),
    ("Impulse / AGL", ["-", "*new", None, None, "*glyph cache", None, None, "AlphaMask 2.2", "AGL 1.15", "AGL 1.15"]),
    ("libmovie", ["-", None, None, None, None, "*updated", None, "yes", "yes", "yes"]),
    ("libsprite", ["-", "-", "-", "-", "-", "-", "-", "-", "-", "new"]),
    ("libbios", ["0.62", None, "*r15 fix", None, "removed", "-", "-", "-", "-", "-"]),
    ("Headers", None),
    ("VidDisplay", [None, None, None, None, None, None, "36 bytes", "40 bytes", "40 bytes", "40 bytes"]),
]

LABEL_W, COL_W, ROW_H, HEAD_H, PAD = 150, 112, 26, 64, 16
W = PAD * 2 + LABEL_W + COL_W * len(COLS)
H = PAD * 2 + HEAD_H + ROW_H * len(ROWS) + 60

INK, MUTED, LINE = "#1f2328", "#59636e", "#d1d9e0"
CHANGE, SAME, GONE = "#cfe4ff", "#eef2f6", "#f6f8fa"
HAVE = {"have": "#1a7f37", "games": "#bf8700", "notes": "#8c959f"}


def text(x, y, s, size=12, weight="normal", fill=INK, anchor="middle"):
    return ('<text x="%g" y="%g" font-size="%d" font-weight="%s" fill="%s" '
            'text-anchor="%s">%s</text>' % (x, y, size, weight, fill, anchor,
                                            html.escape(s)))


def main(out):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
         'viewBox="0 0 %d %d" font-family="-apple-system, Segoe UI, '
         'Helvetica, Arial, sans-serif">' % (W, H, W, H),
         '<rect width="100%%" height="100%%" rx="10" fill="#ffffff" '
         'stroke="%s"/>' % LINE]
    x0, y0 = PAD + LABEL_W, PAD
    for i, (name, date, have) in enumerate(COLS):
        cx = x0 + COL_W * i + COL_W / 2
        o.append('<circle cx="%g" cy="%g" r="5" fill="%s"/>'
                 % (cx, y0 + 12, HAVE[have]))
        o.append(text(cx, y0 + 34, name, 13, "600"))
        o.append(text(cx, y0 + 51, date, 11, fill=MUTED))
    y = y0 + HEAD_H
    for label, vals in ROWS:
        if vals is None:
            o.append(text(PAD, y + 18, label.upper(), 11, "700", MUTED,
                          "start"))
            o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>'
                     % (PAD, y + ROW_H - 2, W - PAD, y + ROW_H - 2, LINE))
            y += ROW_H
            continue
        o.append(text(PAD + 4, y + 17, label, 12, "600", INK, "start"))
        last = None
        for i, v in enumerate(vals):
            x = x0 + COL_W * i
            if v is None:
                o.append('<rect x="%g" y="%g" width="%d" height="%d" rx="4" '
                         'fill="none" stroke="%s" stroke-dasharray="3 3"/>'
                         % (x + 3, y + 2, COL_W - 6, ROW_H - 4, LINE))
                o.append(text(x + COL_W / 2, y + 17, "?", 11, fill="#afb8c1"))
                continue
            if v == "-":
                o.append('<rect x="%g" y="%g" width="%d" height="%d" rx="4" '
                         'fill="%s"/>' % (x + 3, y + 2, COL_W - 6, ROW_H - 4,
                                          GONE))
                o.append(text(x + COL_W / 2, y + 17, "–", 11,
                              fill="#afb8c1"))
                continue
            changed = v.startswith("*") or v != last
            shown = v.lstrip("*")
            o.append('<rect x="%g" y="%g" width="%d" height="%d" rx="4" '
                     'fill="%s"/>' % (x + 3, y + 2, COL_W - 6, ROW_H - 4,
                                      CHANGE if changed else SAME))
            o.append(text(x + COL_W / 2, y + 17, shown, 11,
                          "600" if changed else "normal",
                          INK if changed else MUTED))
            if not v.startswith("*"):
                last = v
        y += ROW_H
    # legend
    ly = y + 22
    items = [("rect", CHANGE, "first seen, new or changed"),
             ("rect", SAME, "same as before"),
             ("dash", None, "not known"),
             ("dot", HAVE["have"], "we have a copy"),
             ("dot", HAVE["games"], "seen only inside games"),
             ("dot", HAVE["notes"], "known from VM Labs' notes")]
    lx = PAD
    for kind, color, label in items:
        if kind == "rect":
            o.append('<rect x="%d" y="%d" width="22" height="14" rx="3" '
                     'fill="%s"/>' % (lx, ly - 11, color))
        elif kind == "dash":
            o.append('<rect x="%d" y="%d" width="22" height="14" rx="3" '
                     'fill="none" stroke="%s" stroke-dasharray="3 3"/>'
                     % (lx, ly - 11, LINE))
        else:
            o.append('<circle cx="%d" cy="%d" r="5" fill="%s"/>'
                     % (lx + 11, ly - 4, color))
        o.append(text(lx + 28, ly, label, 11, fill=MUTED, anchor="start"))
        lx += 28 + 7 * len(label) + 22
    o.append('</svg>')
    with open(out, "w") as f:
        f.write("\n".join(o) + "\n")


main(sys.argv[1])
