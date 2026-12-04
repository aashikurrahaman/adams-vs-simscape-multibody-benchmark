"""Check the Adams View and Simscape Multibody results from our report against hand calculations.

The simulation exports were not kept, so the input is data/digitised_curves.csv: the curves read
back off the report's charts by analysis/digitise_plots.py. For each exercise this script works out
the textbook answer, compares both programs with it, prints the numbers quoted in the README,
writes data/check_results.csv and draws figures/fall_and_projectile.svg and figures/friction_check.svg.

Standard library only:  python analysis/check_against_theory.py
"""
import csv
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

G = 9.81                                  # m/s^2, as set in both programs
RHO, R_BALL, CUBE = 7850.0, 0.10, 0.10    # steel density, ball radius, cube edge
MU = 0.30                                 # static = dynamic friction coefficient, both programs
V0, LAUNCH_DEG = 5.0, 60.0                # projectile launch speed and angle
PLATE_LENGTH = 10.0                       # m, the inclined plate
ANGLES = (17, 20, 22)
E_EXAMPLE = 0.5                           # restitution used only to sketch what a bounce would look like
PROGRAMS = ("adams", "simscape")
NAME = {"adams": "Adams View", "simscape": "Simscape Multibody"}


# ---------------------------------------------------------------- small numerical helpers

def load():
    curves = {}
    with open(os.path.join(ROOT, "data", "digitised_curves.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            key = (r["exercise"], r["case"], r["program"])
            curves.setdefault(key, []).append((float(r["t_s"]), float(r["value"])))
    for pts in curves.values():
        pts.sort()
    return curves


def det3(a):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))


def fit_quadratic(pts):
    """Least squares z = a + b t + c t^2 (normal equations, Cramer's rule).
    Returns a, b, c and the standard errors of b and c."""
    s = [sum(t ** k for t, _ in pts) for k in range(5)]
    m = [[s[0], s[1], s[2]], [s[1], s[2], s[3]], [s[2], s[3], s[4]]]
    y = [sum(z * t ** k for t, z in pts) for k in range(3)]
    d = det3(m)
    coef = []
    for k in range(3):
        mk = [row[:] for row in m]
        for i in range(3):
            mk[i][k] = y[i]
        coef.append(det3(mk) / d)
    a, b, c = coef
    var = sum((z - (a + b * t + c * t * t)) ** 2 for t, z in pts) / (len(pts) - 3)
    se_b = math.sqrt(var * (s[0] * s[4] - s[2] * s[2]) / d)   # diagonal cofactors of the normal matrix
    se_c = math.sqrt(var * (s[0] * s[2] - s[1] * s[1]) / d)
    return a, b, c, se_b, se_c


def fit_line(pts):
    n = len(pts)
    mt, mv = sum(t for t, _ in pts) / n, sum(v for _, v in pts) / n
    slope = sum((t - mt) * (v - mv) for t, v in pts) / sum((t - mt) ** 2 for t, _ in pts)
    return slope, mv - slope * mt


def median(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


# ---------------------------------------------------------------- the three exercises

def free_fall(curves):
    out = {}
    for p in PROGRAMS:
        pts = curves[("free_fall", "", p)]
        start = median([z for t, z in pts if t <= 0.02])
        rest = median([z for t, z in pts if t >= 1.5])
        drop = start - rest
        t_hit = math.sqrt(2 * drop / G)
        flight = [(t, z) for t, z in pts if t <= 0.85 * t_hit]
        a, b, c, se_b, se_c = fit_quadratic(flight)
        rms = math.sqrt(sum((z - (start - G * t * t / 2)) ** 2 for t, z in flight) / len(flight))
        after = [z for t, z in pts if t_hit < t <= t_hit + 0.6]
        out[p] = dict(start=start, rest=rest, drop=drop, t_hit=t_hit, v_hit=math.sqrt(2 * G * drop),
                      g_fit=-2 * c, g_se=2 * se_c, v0_fit=b, rms_mm=1000 * rms, n=len(flight),
                      dip_mm=1000 * (rest - min(after)), hop_mm=1000 * (max(after) - rest),
                      bounce_example_m=E_EXAMPLE ** 2 * drop)
    return out


def projectile(curves):
    vz, vx = V0 * math.sin(math.radians(LAUNCH_DEG)), V0 * math.cos(math.radians(LAUNCH_DEG))
    theory = dict(vz=vz, vx=vx, t_apex=vz / G, rise=vz * vz / (2 * G), t_flight=2 * vz / G,
                  range=vx * 2 * vz / G, v_land=V0)
    out = {}
    for p in PROGRAMS:
        pts = curves[("projectile", "", p)]
        rest = median([z for t, z in pts if t >= 1.3])
        flight = [(t, z) for t, z in pts if t < 0.86 and z > rest + 0.08]
        a, b, c, se_b, se_c = fit_quadratic(flight)
        t_land = -b / c
        rms = math.sqrt(sum((z - (a + vz * t - G * t * t / 2)) ** 2 for t, z in flight) / len(flight))
        after = [z for t, z in pts if t_land + 0.03 < t < t_land + 0.4]
        out[p] = dict(launch=a, rest=rest, g_fit=-2 * c, g_se=2 * se_c, vz_fit=b, vz_se=se_b,
                      t_apex=-b / (2 * c), z_apex=a - b * b / (4 * c),
                      t_land=t_land, rms_mm=1000 * rms, hop_mm=1000 * (max(after) - rest), n=len(flight))
    return theory, out


def incline(curves):
    rows = []
    for ang in ANGLES:
        th = math.radians(ang)
        s, c = math.sin(th), math.cos(th)
        a_along = G * (s - MU * c)
        row = dict(angle=ang, a_along=a_along, a_horiz=a_along * c, v5_along=5 * a_along, v5_horiz=5 * a_along * c,
                   s5=0.5 * a_along * 25, t_end=math.sqrt(2 * (PLATE_LENGTH - CUBE / 2) / a_along))
        for p in PROGRAMS:
            pts = curves[("incline", str(ang), p)]
            v_end, plateau = pts[-1][1], None
            # the curve ends flat if its last steps rise far less than a typical step: the block stopped speeding up
            rate = [(pts[k][1] - pts[k - 1][1]) / (pts[k][0] - pts[k - 1][0]) for k in range(1, len(pts))]
            typical = median(rate)
            if rate[-1] < 0.2 * typical:
                plateau = v_end
            t_lo = 0.5 if ang == 17 else 1.0
            rising = [(t, v) for t, v in pts if t >= t_lo and (plateau is None or v < plateau - 0.1)]
            slope, icept = fit_line(rising)
            row[p] = dict(slope=slope, icept=icept, v_end=v_end, t_last=pts[-1][0],
                          mu_if_along=(s - slope / G) / c, mu_if_horiz=(s - slope / (G * c)) / c)
            if plateau is not None:
                t_p = (plateau - icept) / slope
                row[p].update(plateau=plateau, t_plateau=t_p,
                              s_if_along=0.5 * slope * t_p ** 2, s_if_horiz=0.5 * slope / c * t_p ** 2)
        rows.append(row)
    return rows


# ---------------------------------------------------------------- charts (light surface, recessive grid)

FONT = "system-ui, -apple-system, 'Segoe UI', sans-serif"
SURFACE, INK, INK2, GRID, AXIS = "#ffffff", "#191919", "#666666", "#e7e7e7", "#c2c2c2"
COLOR = {"adams": "#257de0", "simscape": "#f47230"}   # validated categorical pair, fixed order


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg_open(w, h, title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="{FONT}" font-size="12">',
            f'<title>{esc(title)}</title>', f'<rect width="{w}" height="{h}" fill="{SURFACE}"/>']


def text(x, y, s, size=12, color=INK2, anchor="start", weight=None, extra=""):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{w}{extra}>{esc(s)}</text>'


def dot(x, y, color, tip, r=4.5, hollow=False):
    if hollow:
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 1}" fill="{SURFACE}"/>'
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 0.5}" fill="{SURFACE}" stroke="{color}" stroke-width="2">'
                f'<title>{esc(tip)}</title></circle>')
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="{SURFACE}" stroke-width="2">'
            f'<title>{esc(tip)}</title></circle>')


def path(points, color, width=2, dash=None):
    d = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(points))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{da} '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


class Panel:
    def __init__(self, x, y, w, h, xr, yr):
        self.x, self.y, self.w, self.h, self.xr, self.yr = x, y, w, h, xr, yr

    def px(self, v):
        return self.x + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w

    def py(self, v):
        return self.y + self.h - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h

    def frame(self, xticks, yticks, xfmt, yfmt, xlabel, ylabel=None):
        out = []
        for v in yticks:
            out.append(f'<line x1="{self.x}" y1="{self.py(v):.1f}" x2="{self.x + self.w}" y2="{self.py(v):.1f}" '
                       f'stroke="{GRID}" stroke-width="1"/>')
            out.append(text(self.x - 8, self.py(v) + 4, yfmt(v), 11, INK2, "end"))
        out.append(f'<line x1="{self.x}" y1="{self.y + self.h}" x2="{self.x + self.w}" y2="{self.y + self.h}" '
                   f'stroke="{AXIS}" stroke-width="1"/>')
        for v in xticks:
            out.append(f'<line x1="{self.px(v):.1f}" y1="{self.y + self.h}" x2="{self.px(v):.1f}" '
                       f'y2="{self.y + self.h + 5}" stroke="{AXIS}" stroke-width="1"/>')
            out.append(text(self.px(v), self.y + self.h + 19, xfmt(v), 11, INK2, "middle"))
        out.append(text(self.x + self.w / 2, self.y + self.h + 40, xlabel, 12, INK2, "middle"))
        if ylabel:
            cx, cy = self.x - 46, self.y + self.h / 2
            out.append(text(cx, cy, ylabel, 12, INK2, "middle", extra=f' transform="rotate(-90 {cx:.1f} {cy:.1f})"'))
        return out


def legend_items(x, y, items):
    """items: (kind, colour, label) with kind in line / dash / dot / ring / dotted."""
    out = []
    for kind, col, label in items:
        if kind in ("line", "dash", "dotted"):
            dash = {"line": None, "dash": "6 4", "dotted": "1.5 4"}[kind]
            out.append(path([(x, y - 4), (x + 24, y - 4)], col, 2, dash))
            x += 32
        else:
            out.append(dot(x + 6, y - 4, col, label, hollow=(kind == "ring")))
            x += 18
        out.append(text(x, y, label, 12, INK))
        x += 7.2 * len(label) + 26
    return out


def fall_and_projectile_svg(path_out, curves, ff, pj_theory, pj):
    w, h = 960, 450
    ml, mr, mt, mb, gap = 72, 20, 122, 60, 64
    pw, ph = (w - ml - mr - gap) / 2, h - mt - mb
    out = svg_open(w, h, "Ball height against time in both programs, compared with the hand calculation")
    out.append(text(ml - 8, 30, "Free fall and projectile: both programs follow the textbook curve", 16, INK, weight="600"))
    out.append(text(ml - 8, 52, "Height of the ball's centre, read back off our report's charts (dots, every 0.04 s), "
                                "and the hand calculation (line).", 13))
    out += legend_items(ml - 8, 84, [("line", INK, "Hand calculation"), ("dot", COLOR["adams"], NAME["adams"]),
                                     ("dot", COLOR["simscape"], NAME["simscape"]),
                                     ("dotted", INK2, f"What a bounce with e = {E_EXAMPLE} would look like")])
    a = Panel(ml, mt, pw, ph, (0, 1.4), (0, 1.2))
    b = Panel(ml + pw + gap, mt, pw, ph, (0, 1.2), (0, 1.2))
    yt = [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2]
    out.append(text(a.x, mt - 12, "1  Ball dropped onto the plate", 13, INK, weight="600"))
    out.append(text(b.x, mt - 12, "2  Ball launched at 5 m/s, 60° above horizontal", 13, INK, weight="600"))
    out += a.frame([0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4], yt, lambda v: f"{v:.1f}", lambda v: f"{v:.1f}", "time (s)",
                   "height of ball centre (m)")
    out += b.frame([0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yt, lambda v: f"{v:.1f}", lambda v: f"{v:.1f}", "time (s)")

    # panel 1: theory down to contact for each set-up, then the example bounce for the Adams set-up
    for p in PROGRAMS:
        r = ff[p]
        ts = [k * r["t_hit"] / 60 for k in range(61)]
        out.append(path([(a.px(t), a.py(1.0 - G * t * t / 2)) for t in ts], INK, 2))
    r = ff["adams"]
    v_up, t0, z0, pts_b = E_EXAMPLE * r["v_hit"], r["t_hit"], r["rest"], []
    while t0 < 1.0 and v_up > 0.05:
        tf = 2 * v_up / G
        for k in range(41):
            t = t0 + tf * k / 40
            if t <= 1.0:
                pts_b.append((a.px(t), a.py(z0 + v_up * (t - t0) - G * (t - t0) ** 2 / 2)))
        t0, v_up = t0 + tf, v_up * E_EXAMPLE
    out.append(path(pts_b, INK2, 2, "1.5 4"))
    for i, p in enumerate(PROGRAMS):
        for t, z in curves[("free_fall", "", p)]:
            if t <= 1.0 and round(t / 0.02) % 2 == i:
                out.append(dot(a.px(t), a.py(z), COLOR[p], f"{NAME[p]}: {z:.3f} m at {t:.2f} s"))
    out.append(text(a.px(1.03), a.py(ff["simscape"]["rest"]) - 2, "Simscape: 0.15 m", 11, INK))
    out.append(text(a.px(1.03), a.py(ff["adams"]["rest"]) + 13, "Adams: 0.10 m", 11, INK))
    out.append(text(a.px(0.66), a.py(r["rest"] + r["bounce_example_m"]) - 10, "no bounce in either program", 11, INK))

    # panel 2: theory parabola from each program's own launch height
    th = pj_theory
    z_launch = sum(pj[p]["launch"] for p in PROGRAMS) / 2
    ts = [k * th["t_flight"] / 80 for k in range(81)]
    out.append(path([(b.px(t), b.py(z_launch + th["vz"] * t - G * t * t / 2)) for t in ts], INK, 2))
    for i, p in enumerate(PROGRAMS):
        for t, z in curves[("projectile", "", p)]:
            if t <= 1.2 and round(t / 0.02) % 2 == i:
                out.append(dot(b.px(t), b.py(z), COLOR[p], f"{NAME[p]}: {z:.3f} m at {t:.2f} s"))
    apex_z = z_launch + th["rise"]
    out.append(text(b.px(th["t_apex"]), b.py(apex_z) - 14,
                    f"top: {apex_z:.2f} m at {th['t_apex']:.2f} s", 11, INK, "middle"))
    out.append(text(b.px(th["t_flight"]) + 10, b.py(0.36),
                    f"lands at {th['t_flight']:.2f} s", 11, INK))
    out.append("</svg>")
    open(path_out, "w", encoding="utf-8").write("\n".join(out))


def friction_svg(path_out, rows):
    w, h = 960, 492
    ml, mr, mt, mb, gap = 72, 24, 156, 60, 80
    pw, ph = (w - ml - mr - gap) / 2, h - mt - mb
    out = svg_open(w, h, "Block on a slope: accelerations and the friction coefficient each run implies")
    out.append(text(ml - 8, 30, "Block on a slope: the two programs agree once you compare like with like", 16, INK,
                    weight="600"))
    out.append(text(ml - 8, 52, "Slopes of the velocity curves in our report, against the hand calculation for "
                                "μ = 0.3.", 13))
    out += legend_items(ml - 8, 82, [("line", INK, "Hand calculation, along the slope"),
                                     ("dash", INK2, "Its horizontal part (× cos θ)")])
    out += legend_items(ml - 8, 104, [("dot", COLOR["adams"], "Adams View"),
                                      ("dot", COLOR["simscape"], "Simscape, read as horizontal speed"),
                                      ("ring", COLOR["simscape"], "Simscape, read as speed along the slope")])
    a = Panel(ml, mt, pw, ph, (15, 23), (0, 1.2))
    b = Panel(ml + pw + gap, mt, pw, ph, (15, 23), (0.294, 0.310))
    out.append(text(a.x, mt - 14, "1  Acceleration down the slope", 13, INK, weight="600"))
    out.append(text(b.x, mt - 14, "2  Friction coefficient each run implies", 13, INK, weight="600"))
    xt = [15, 17, 19, 21, 23]
    out += a.frame(xt, [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], lambda v: f"{v:.0f}°", lambda v: f"{v:.1f}",
                   "incline angle θ", "acceleration (m/s²)")
    out += b.frame(xt, [0.295, 0.300, 0.305, 0.310], lambda v: f"{v:.0f}°", lambda v: f"{v:.3f}", "incline angle θ")

    slip = math.degrees(math.atan(MU))
    out.append(f'<line x1="{a.px(slip):.1f}" y1="{a.y}" x2="{a.px(slip):.1f}" y2="{a.y + a.h}" stroke="{AXIS}" '
               f'stroke-width="1" stroke-dasharray="3 3"/>')
    out.append(text(a.px(slip) - 6, a.y + 14, f"starts to slide", 11, INK2, "end"))
    out.append(text(a.px(slip) - 6, a.y + 28, f"at {slip:.1f}°", 11, INK2, "end"))
    angs = [slip + k * (23 - slip) / 60 for k in range(61)]
    along = [(a.px(t), a.py(G * (math.sin(math.radians(t)) - MU * math.cos(math.radians(t))))) for t in angs]
    horiz = [(a.px(t), a.py(G * (math.sin(math.radians(t)) - MU * math.cos(math.radians(t))) * math.cos(math.radians(t))))
             for t in angs]
    out.append(path([(a.px(15), a.py(0)), (a.px(slip), a.py(0))], INK, 2))
    out.append(path(along, INK, 2))
    out.append(path(horiz, INK2, 2, "6 4"))
    for r in rows:
        out.append(dot(a.px(r["angle"]) - 5, a.py(r["adams"]["slope"]), COLOR["adams"],
                       f"Adams View, {r['angle']}°: {r['adams']['slope']:.3f} m/s² "
                       f"(theory along the slope {r['a_along']:.3f})"))
        out.append(dot(a.px(r["angle"]) + 5, a.py(r["simscape"]["slope"]), COLOR["simscape"],
                       f"Simscape, {r['angle']}°: {r['simscape']['slope']:.3f} m/s² "
                       f"(theory, horizontal part {r['a_horiz']:.3f})"))

    out.append(f'<line x1="{b.x}" y1="{b.py(MU):.1f}" x2="{b.x + b.w}" y2="{b.py(MU):.1f}" stroke="{INK}" '
               f'stroke-width="2"/>')
    out.append(text(b.px(15.2), b.py(MU) - 8, "μ = 0.3, entered in both programs", 11, INK))
    for r in rows:
        x = b.px(r["angle"])
        s = r["simscape"]
        out.append(dot(x + 9, b.py(s["mu_if_along"]), COLOR["simscape"],
                       f"Simscape {r['angle']}°, if the curve were speed along the slope: μ = {s['mu_if_along']:.4f}",
                       hollow=True))
        out.append(dot(x + 9, b.py(s["mu_if_horiz"]), COLOR["simscape"],
                       f"Simscape {r['angle']}°, read as horizontal speed: μ = {s['mu_if_horiz']:.4f}"))
        out.append(dot(x - 9, b.py(r["adams"]["mu_if_along"]), COLOR["adams"],
                       f"Adams View {r['angle']}°: μ = {r['adams']['mu_if_along']:.4f}"))
    out.append("</svg>")
    open(path_out, "w", encoding="utf-8").write("\n".join(out))


# ---------------------------------------------------------------- report

def main():
    curves = load()
    ff = free_fall(curves)
    pj_theory, pj = projectile(curves)
    inc = incline(curves)
    res = []

    def add(ex, qty, unit, theory, adams, simscape, note=""):
        res.append(dict(exercise=ex, quantity=qty, unit=unit, theory=theory, adams=adams, simscape=simscape, note=note))

    m_ball = RHO * 4 / 3 * math.pi * R_BALL ** 3
    print(f"Ball: {m_ball:.2f} kg   cube: {RHO * CUBE ** 3:.2f} kg\n")
    print("1  FREE FALL")
    for p in PROGRAMS:
        r = ff[p]
        print(f"  {NAME[p]:<19} start {r['start']:.3f} m, rests at {r['rest']:.3f} m -> drop {r['drop']:.3f} m; "
              f"contact after {r['t_hit']:.3f} s at {r['v_hit']:.2f} m/s (theory for this set-up)")
        print(f"  {'':<19} fitted g = {r['g_fit']:.2f} ± {r['g_se']:.2f} m/s2, initial speed {r['v0_fit']:+.2f} m/s, "
              f"rms from theory {r['rms_mm']:.1f} mm over {r['n']} points; after impact: dips {r['dip_mm']:.0f} mm, "
              f"hops {r['hop_mm']:.0f} mm (a bounce with e = {E_EXAMPLE} would rise {1000 * r['bounce_example_m']:.0f} mm)")
    A, S = ff["adams"], ff["simscape"]
    add("free fall", "start height of ball centre", "m", "1.00 (both)", f"{A['start']:.3f}", f"{S['start']:.3f}")
    add("free fall", "resting height of ball centre", "m", "0.10 if the plate top is at 0", f"{A['rest']:.3f}",
        f"{S['rest']:.3f}", "the 0.05 m offset matches half the plate thickness")
    add("free fall", "drop before contact", "m", "", f"{A['drop']:.3f}", f"{S['drop']:.3f}")
    add("free fall", "time to first contact", "s", f"{A['t_hit']:.3f} / {S['t_hit']:.3f}", "", "",
        "theory for each program's own set-up")
    add("free fall", "fitted g from the falling part", "m/s2", f"{G}", f"{A['g_fit']:.2f} ± {A['g_se']:.2f}", f"{S['g_fit']:.2f} ± {S['g_se']:.2f}")
    add("free fall", "rms difference from free fall", "mm", "0", f"{A['rms_mm']:.1f}", f"{S['rms_mm']:.1f}")
    add("free fall", "largest rise after impact", "mm", f"{1000 * A['bounce_example_m']:.0f} if e = {E_EXAMPLE}",
        f"{A['hop_mm']:.0f}", f"{S['hop_mm']:.0f}", "no real bounce in either program")

    t = pj_theory
    print(f"\n2  PROJECTILE  theory: vz {t['vz']:.3f}, vx {t['vx']:.3f} m/s; top {t['rise']:.4f} m above launch "
          f"at {t['t_apex']:.4f} s; back at launch height after {t['t_flight']:.4f} s; range {t['range']:.3f} m")
    for p in PROGRAMS:
        r = pj[p]
        print(f"  {NAME[p]:<19} launch {r['launch']:.3f} m, fitted g {r['g_fit']:.2f} ± {r['g_se']:.2f}, "
              f"vz {r['vz_fit']:.3f} ± {r['vz_se']:.3f}; "
              f"top {r['z_apex']:.3f} m at {r['t_apex']:.3f} s; lands {r['t_land']:.3f} s; "
              f"rms {r['rms_mm']:.1f} mm ({r['n']} pts); hop after landing {r['hop_mm']:.0f} mm")
    A, S = pj["adams"], pj["simscape"]
    add("projectile", "fitted g", "m/s2", f"{G}", f"{A['g_fit']:.2f} ± {A['g_se']:.2f}", f"{S['g_fit']:.2f} ± {S['g_se']:.2f}")
    add("projectile", "vertical launch speed", "m/s", f"{t['vz']:.3f}", f"{A['vz_fit']:.3f}", f"{S['vz_fit']:.3f}")
    add("projectile", "time to the top", "s", f"{t['t_apex']:.3f}", f"{A['t_apex']:.3f}", f"{S['t_apex']:.3f}")
    add("projectile", "rise above launch height", "m", f"{t['rise']:.3f}", f"{A['z_apex'] - A['launch']:.3f}",
        f"{S['z_apex'] - S['launch']:.3f}")
    add("projectile", "back at launch height", "s", f"{t['t_flight']:.3f}", f"{A['t_land']:.3f}", f"{S['t_land']:.3f}")
    add("projectile", "range", "m", f"{t['range']:.3f}", "", "", "x was not plotted in the report")
    add("projectile", "rms difference from the parabola", "mm", "0", f"{A['rms_mm']:.1f}", f"{S['rms_mm']:.1f}")

    slip = math.degrees(math.atan(MU))
    print(f"\n3  INCLINE  slides above atan({MU}) = {slip:.2f} deg")
    for r in inc:
        Ad, Si = r["adams"], r["simscape"]
        print(f"  {r['angle']} deg: theory a = {r['a_along']:.4f} along the slope, {r['a_horiz']:.4f} horizontal; "
              f"v(5 s) {r['v5_along']:.3f} / {r['v5_horiz']:.3f}; travel in 5 s {r['s5']:.2f} m; "
              f"reaches the end of a {PLATE_LENGTH:.0f} m plate after {r['t_end']:.2f} s")
        print(f"     Adams    slope {Ad['slope']:.4f} (start {Ad['icept']:+.3f} m/s), ends {Ad['v_end']:.3f} m/s; "
              f"mu = {Ad['mu_if_along']:.4f}")
        extra = ""
        if "plateau" in Si:
            extra = (f"; flat at {Si['plateau']:.2f} m/s from {Si['t_plateau']:.2f} s, by then the block has slid "
                     f"{Si['s_if_horiz']:.2f} m (if horizontal) or {Si['s_if_along']:.2f} m (if along the slope)")
        print(f"     Simscape slope {Si['slope']:.4f} (start {Si['icept']:+.3f} m/s), ends {Si['v_end']:.3f} m/s; "
              f"mu = {Si['mu_if_horiz']:.4f} if horizontal, {Si['mu_if_along']:.4f} if along the slope{extra}")
        add("incline", f"acceleration at {r['angle']} deg", "m/s2",
            f"{r['a_along']:.4f} along / {r['a_horiz']:.4f} horizontal", f"{Ad['slope']:.4f}", f"{Si['slope']:.4f}")
        add("incline", f"friction coefficient implied at {r['angle']} deg", "-", f"{MU}",
            f"{Ad['mu_if_along']:.4f}", f"{Si['mu_if_horiz']:.4f} (horizontal) / {Si['mu_if_along']:.4f} (along)")
    ratio = [r["simscape"]["slope"] / r["adams"]["slope"] for r in inc]
    print("  Simscape/Adams slope ratio: " + ", ".join(f"{x:.3f} (cos = {math.cos(math.radians(r['angle'])):.3f})"
                                                    for x, r in zip(ratio, inc)))
    for p, key in (("adams", "mu_if_along"), ("simscape", "mu_if_horiz"), ("simscape", "mu_if_along")):
        v = [r[p][key] for r in inc]
        print(f"  mu implied, {p} {key}: {min(v):.4f} to {max(v):.4f}")

    with open(os.path.join(ROOT, "data", "check_results.csv"), "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(res[0]))
        wr.writeheader()
        wr.writerows(res)
    fall_and_projectile_svg(os.path.join(ROOT, "figures", "fall_and_projectile.svg"), curves, ff, pj_theory, pj)
    friction_svg(os.path.join(ROOT, "figures", "friction_check.svg"), inc)
    print("\nwrote data/check_results.csv, figures/fall_and_projectile.svg, figures/friction_check.svg")


if __name__ == "__main__":
    main()
