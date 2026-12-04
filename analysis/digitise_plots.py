"""Read the simulation curves back off the charts in our report.

The raw simulation exports were not kept, so the only record of the results is the set of
charts in the report (copied to images/). This script reads each curve pixel by pixel:
for every requested time it finds the column of the chart that time falls on, collects the
pixels of the curve's colour in that column, and converts their mean height back to a value
using two gridlines of known value on each axis (measured once, listed in CHARTS below).

Accuracy is about one pixel: roughly 3 mm on the height charts and 0.001 to 0.016 m/s on the
velocity charts, depending on the chart's scale.

Standard library only:  python analysis/digitise_plots.py   ->  data/digitised_curves.csv
"""
import csv
import os
import struct
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_png(path):
    """Decode an 8-bit PNG (any colour type, interlaced or not) to rows of RGB bytes."""
    data = open(path, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", f"{path} is not a PNG"
    pos, idat = 8, b""
    while pos < len(data):
        n = struct.unpack(">I", data[pos:pos + 4])[0]
        kind, body = data[pos + 4:pos + 8], data[pos + 8:pos + 8 + n]
        if kind == b"IHDR":
            w, h, depth, ctype, _, _, interlace = struct.unpack(">IIBBBBB", body)
            assert depth == 8, "only 8-bit PNGs are supported"
        elif kind == b"IDAT":
            idat += body
        pos += 12 + n
    bpp = {0: 1, 2: 3, 4: 2, 6: 4}[ctype]
    raw = zlib.decompress(idat)
    passes = ([(0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4), (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2)]
              if interlace else [(0, 0, 1, 1)])
    rows = [bytearray(w * bpp) for _ in range(h)]
    i = 0
    for xs, ys, dx, dy in passes:
        pw, ph = (w - xs + dx - 1) // dx, (h - ys + dy - 1) // dy
        if pw <= 0 or ph <= 0:
            continue
        stride = pw * bpp
        prev = bytearray(stride)
        for r in range(ph):
            f, line = raw[i], bytearray(raw[i + 1:i + 1 + stride])
            i += 1 + stride
            for x in range(stride):
                a = line[x - bpp] if x >= bpp else 0
                b = prev[x]
                c = prev[x - bpp] if x >= bpp else 0
                if f == 1:
                    line[x] = (line[x] + a) & 255
                elif f == 2:
                    line[x] = (line[x] + b) & 255
                elif f == 3:
                    line[x] = (line[x] + (a + b) // 2) & 255
                elif f == 4:
                    p = a + b - c
                    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                    line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
            prev = line
            for k in range(pw):
                X = xs + k * dx
                rows[ys + r * dy][X * bpp:(X + 1) * bpp] = line[k * bpp:(k + 1) * bpp]
    out = []
    for line in rows:
        px = bytearray()
        for x in range(w):
            s = line[x * bpp:(x + 1) * bpp]
            px += bytes((s[0], s[0], s[0])) if bpp <= 2 else bytes(s[:3])
        out.append(px)
    return w, h, out


def near(rgb, tol):
    return lambda p: sum(abs(p[k] - rgb[k]) for k in range(3)) <= tol


def reddish(p):  # Adams plots its curves in red; across the watermark the line turns pink
    return p[0] > 150 and p[0] - p[1] > 60 and p[0] - p[2] > 40


EXCEL_BLUE, EXCEL_ORANGE = near((91, 155, 213), 90), near((237, 125, 49), 90)


def times(start, stop, step):
    n = int(round((stop - start) / step))
    return [round(start + k * step, 4) for k in range(n + 1)]


# Each chart: file, axis calibration as ((pixel, value), (pixel, value)) taken from two gridlines,
# the band of rows that holds the plot (keeps legends out), and the curves to read.
CHARTS = [
    dict(exercise="free_fall", case="", quantity="ball centre height", unit="m",
         file="ex1_overlay.png", x=((235.5, 0.0), (1031.5, 5.0)), y=((578.5, 0.0), (271.5, 1.0)), band=(205, 582),
         curves=[("simscape", EXCEL_BLUE, times(0.0, 0.40, 0.02) + times(0.44, 1.0, 0.02) + times(1.5, 5.0, 0.5))]),
    # Adams's own plot: read the fall over the whole height, then the rest of the run in a lower band,
    # because the legend ("PART_2_MEA_3", also red) sits in the top band from 0.5 s onwards.
    dict(exercise="free_fall", case="", quantity="ball centre height", unit="m",
         file="ex1_raw_plots.png", x=((942.6, 0.5), (1546.0, 4.5)), y=((404.5, 0.0), (54.5, 1.0)), band=(45, 410),
         curves=[("adams", reddish, times(0.0, 0.42, 0.02))]),
    dict(exercise="free_fall", case="", quantity="ball centre height", unit="m",
         file="ex1_raw_plots.png", x=((942.6, 0.5), (1546.0, 4.5)), y=((404.5, 0.0), (54.5, 1.0)), band=(300, 410),
         curves=[("adams", reddish, times(0.44, 1.0, 0.02) + times(1.5, 5.0, 0.5))]),
    dict(exercise="projectile", case="", quantity="ball centre height", unit="m",
         file="ex2_overlay.png", x=((322.5, 0.0), (1166.5, 2.0)), y=((504.0, 0.0), (125.0, 1.2)), band=(120, 508),
         curves=[("adams", near((230, 0, 0), 90), times(0.02, 1.2, 0.02) + times(1.3, 1.8, 0.1))]),
    dict(exercise="projectile", case="", quantity="ball centre height", unit="m",
         file="ex2_simscape_plot.png", x=((137.0, 0.3), (718.0, 2.0)), y=((491.0, 0.1), (49.0, 1.1)), band=(30, 500),
         curves=[("simscape", near((225, 210, 150), 50), times(0.02, 1.2, 0.02) + times(1.3, 2.0, 0.1))]),
    dict(exercise="incline", case="17", quantity="sliding velocity", unit="m/s",
         file="ex3_17deg_overlay.png", x=((152.5, 0.0), (817.5, 5.0)), y=((447.0, 0.0), (163.0, 0.35)), band=(158, 452),
         curves=[("adams", EXCEL_BLUE, times(0.05, 0.5, 0.05) + times(0.75, 4.75, 0.25) + [4.95]),
                 ("simscape", EXCEL_ORANGE, times(0.05, 0.5, 0.05) + times(0.75, 4.75, 0.25) + [4.95])]),
    dict(exercise="incline", case="20", quantity="sliding velocity", unit="m/s",
         file="ex3_20deg_overlay.png", x=((165.5, 0.0), (933.5, 5.0)), y=((553.5, 0.0), (202.5, 3.5)), band=(197, 558),
         curves=[("adams", EXCEL_BLUE, times(0.25, 4.75, 0.25) + [4.95]),
                 ("simscape", EXCEL_ORANGE, times(0.25, 4.75, 0.25) + [4.95])]),
    dict(exercise="incline", case="22", quantity="sliding velocity", unit="m/s",
         file="ex3_22deg_overlay.png", x=((150.0, 0.0), (846.0, 5.0)), y=((499.0, 0.0), (183.0, 5.0)), band=(178, 503),
         curves=[("adams", EXCEL_BLUE, times(0.25, 4.75, 0.25) + [4.95]),
                 ("simscape", EXCEL_ORANGE, times(0.25, 4.75, 0.25) + [4.95])]),
]


def lin(cal):
    (p0, v0), (p1, v1) = cal
    k = (v1 - v0) / (p1 - p0)
    return (lambda v: p0 + (v - v0) / k), (lambda p: v0 + (p - p0) * k)


def main():
    out_rows = []
    for chart in CHARTS:
        w, h, rows = read_png(os.path.join(ROOT, "images", chart["file"]))
        t_to_px, _ = lin(chart["x"])
        _, px_to_v = lin(chart["y"])
        y0, y1 = chart["band"]
        for program, match, ts in chart["curves"]:
            for t in ts:
                x = int(round(t_to_px(t)))
                ys = []
                for dx in (0, -1, 1):  # fall back to a neighbouring column if this one is empty
                    ys = [y for y in range(y0, y1) if match(rows[y][3 * (x + dx):3 * (x + dx) + 3])]
                    if ys:
                        break
                if not ys:
                    continue
                out_rows.append(dict(exercise=chart["exercise"], case=chart["case"], program=program,
                                     quantity=chart["quantity"], unit=chart["unit"], t_s=f"{t:.2f}",
                                     value=f"{px_to_v(sum(ys) / len(ys)):.4f}", source=f"images/{chart['file']}"))
    path = os.path.join(ROOT, "data", "digitised_curves.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        wr.writeheader()
        wr.writerows(out_rows)
    print(f"wrote {len(out_rows)} points to {os.path.relpath(path, ROOT)}")


if __name__ == "__main__":
    main()
