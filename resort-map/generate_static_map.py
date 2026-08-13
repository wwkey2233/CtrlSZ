#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate a stylized static map (SVG) of the Costa Blanca / Murcia coast
with numbered resort pins, similar to a Google Maps terrain screenshot."""
import math

# ---------- projection (Web Mercator) ----------
LON_MIN, LON_MAX = -1.60, 0.32
LAT_TOP, LAT_BOT = 39.65, 37.35
W = 1000

def merc(lat):
    return math.log(math.tan(math.pi/4 + math.radians(lat)/2))

PX_PER_RAD = W / math.radians(LON_MAX - LON_MIN)
Y_TOP = merc(LAT_TOP)
H = round((Y_TOP - merc(LAT_BOT)) * PX_PER_RAD)

def xy(lat, lon):
    x = (lon - LON_MIN) / (LON_MAX - LON_MIN) * W
    y = (Y_TOP - merc(lat)) * PX_PER_RAD
    return round(x, 1), round(y, 1)

def path(points, close=False):
    d = "M" + " L".join(f"{xy(la, lo)[0]},{xy(la, lo)[1]}" for la, lo in points)
    return d + (" Z" if close else "")


def spath(points, close=False):
    pts = [xy(la, lo) for la, lo in points]
    n = len(pts)
    if n < 3:
        return path(points, close)
    def P(i):
        if close:
            return pts[i % n]
        return pts[max(0, min(n - 1, i))]
    d = f"M{pts[0][0]},{pts[0][1]}"
    last = n if close else n - 1
    for i in range(last):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += (f" C{round(c1[0],1)},{round(c1[1],1)}"
              f" {round(c2[0],1)},{round(c2[1],1)}"
              f" {round(p2[0],1)},{round(p2[1],1)}")
    return d + (" Z" if close else "")

# ---------- coastline (north -> south), approximate ----------
coast = [
    (39.65, -0.225), (39.60, -0.255), (39.55, -0.28), (39.50, -0.30),
    (39.46, -0.315), (39.42, -0.325), (39.38, -0.305), (39.33, -0.30),
    (39.28, -0.285), (39.22, -0.26), (39.18, -0.225), (39.16, -0.24),
    (39.10, -0.225), (39.05, -0.20), (38.99, -0.155), (38.93, -0.10),
    (38.89, -0.03), (38.86, 0.03), (38.845, 0.105), (38.82, 0.17),
    (38.805, 0.205), (38.79, 0.185), (38.765, 0.215), (38.735, 0.232),
    (38.71, 0.19), (38.68, 0.155), (38.665, 0.10), (38.645, 0.068),
    (38.635, 0.02), (38.615, -0.02), (38.60, -0.052), (38.575, -0.068),
    (38.555, -0.082), (38.535, -0.115), (38.525, -0.16), (38.51, -0.21),
    (38.50, -0.235), (38.47, -0.30), (38.44, -0.375), (38.425, -0.398),
    (38.40, -0.405), (38.375, -0.408), (38.355, -0.402), (38.345, -0.435),
    (38.335, -0.47), (38.32, -0.49), (38.28, -0.512), (38.245, -0.512),
    (38.21, -0.512), (38.195, -0.55), (38.185, -0.60), (38.155, -0.635),
    (38.115, -0.648), (38.085, -0.652), (38.035, -0.662), (38.00, -0.666),
    (37.975, -0.682), (37.945, -0.70), (37.925, -0.715), (37.895, -0.74),
    (37.865, -0.755), (37.83, -0.765), (37.812, -0.772),
    # La Manga sandbar (outer edge)
    (37.80, -0.752), (37.755, -0.723), (37.71, -0.708), (37.66, -0.694),
    (37.628, -0.688),
    # turn west along the southern coast
    (37.60, -0.745), (37.585, -0.82), (37.575, -0.87), (37.59, -0.92),
    (37.58, -0.975), (37.565, -1.03), (37.545, -1.09), (37.525, -1.17),
    (37.54, -1.24), (37.555, -1.27), (37.53, -1.33), (37.48, -1.42),
    (37.435, -1.50), (37.405, -1.575), (37.38, -1.60),
]

land_d = (
    spath(coast)
    + f" L{xy(37.35, -1.62)[0]},{xy(37.35, -1.62)[1]}"
    + f" L0,{H} L0,0 L{xy(39.65, -0.225)[0]},0 Z"
)

# Mar Menor lagoon (drawn as sea on top of land)
mar_menor = [
    (37.803, -0.772), (37.792, -0.744), (37.758, -0.728), (37.715, -0.712),
    (37.672, -0.700), (37.647, -0.704), (37.635, -0.726), (37.650, -0.772),
    (37.682, -0.818), (37.722, -0.845), (37.757, -0.848), (37.782, -0.828),
]

# salt lagoons near Torrevieja (Laguna de Torrevieja, La Mata)
lagoons = [
    [(38.008, -0.752), (37.999, -0.718), (37.974, -0.713), (37.961, -0.733),
     (37.974, -0.760), (37.997, -0.765)],
    [(38.042, -0.697), (38.030, -0.675), (38.012, -0.680), (38.017, -0.704),
     (38.034, -0.709)],
]

# ---------- rivers (faint) ----------
rivers = [
    # Segura: Archena -> Murcia -> Orihuela -> mouth at Guardamar
    [(38.26, -1.60), (38.18, -1.44), (38.11, -1.30), (38.05, -1.21),
     (37.99, -1.12), (38.02, -1.03), (38.085, -0.945), (38.08, -0.85),
     (38.10, -0.74), (38.11, -0.655)],
]

# ---------- roads (very faint) ----------
roads = [
    # AP-7 / A-7 corridor Valencia -> Alicante -> Murcia
    [(39.65, -0.42), (39.45, -0.43), (39.15, -0.35), (38.95, -0.22),
     (38.82, 0.01), (38.70, 0.02), (38.62, -0.09), (38.52, -0.27),
     (38.42, -0.45), (38.36, -0.55), (38.27, -0.72), (38.20, -0.82),
     (38.09, -0.95), (38.00, -1.09), (37.95, -1.16)],
    # A-30 Murcia -> Cartagena
    [(37.95, -1.16), (37.83, -1.10), (37.70, -1.03), (37.62, -1.00)],
    # A-7 Murcia -> Archena -> NW
    [(37.99, -1.15), (38.08, -1.26), (38.13, -1.33), (38.22, -1.45),
     (38.30, -1.58)],
    # N-332 coastal Alicante -> Torrevieja -> Cartagena
    [(38.32, -0.52), (38.20, -0.57), (38.09, -0.66), (37.98, -0.70),
     (37.86, -0.78), (37.78, -0.83), (37.70, -0.90), (37.62, -0.98)],
    # A-31 Alicante -> inland NW
    [(38.36, -0.55), (38.45, -0.75), (38.55, -0.95), (38.65, -1.15),
     (38.75, -1.35)],
]

# ---------- terrain green patches (lat, lon, rx_px, ry_px, rot) ----------
greens = [
    (39.45, -1.20, 110, 68, -20), (39.30, -0.80, 85, 50, -30),
    (39.10, -0.55, 65, 42, -35), (38.88, -0.48, 58, 35, -30),
    (38.74, -0.28, 62, 33, -25), (38.60, -0.30, 44, 25, -20),
    (38.62, -0.58, 50, 30, -15), (38.95, -1.10, 72, 46, -25),
    (38.60, -1.10, 58, 35, -20), (38.35, -1.30, 46, 30, -20),
    (38.15, -1.52, 60, 38, -25), (37.92, -1.45, 48, 30, -20),
    (37.56, -1.13, 44, 20, -8), (37.48, -1.44, 48, 24, -15),
    (39.58, -0.68, 72, 42, -25), (38.40, -0.90, 44, 28, -25),
]

# ---------- cities ----------
cities = [
    # name, lat, lon, size, anchor, dx, dy, dot
    ("Valencia",    39.4699, -0.3763, 24, "middle",  0, -14, True),
    ("Alicante",    38.3452, -0.4810, 24, "end",   -14,  38, True),
    ("Elche",       38.2655, -0.6981, 19, "end",   -12,   5, True),
    ("Murcia City", 37.9922, -1.1307, 21, "middle",  0,  28, False),
    ("Cartagena",   37.6257, -0.9966, 21, "middle",  0, -16, True),
    ("Torrevieja",  37.9787, -0.6480, 18, "start",  14,   5, False),
    ("Benidorm",    38.5410, -0.1220, 18, "start",   8,  -8, True),
    ("Finestrat",   38.5564, -0.2039, 16, "end",   -22,   2, False),
    ("San Juan",    38.4027, -0.4393, 16, "start",  16,   5, False),
    ("Archena",     38.1160, -1.3009, 16, "middle",  0,  32, True),
]

# ---------- resorts (numbered pins), south -> north ----------
resorts = [
    (1,  "Sun Bay",                      37.9769182,  -0.6802871,  12,  14),
    (2,  "Alegria XXVI",                 37.9774993,  -0.6891009, -14,   6),
    (3,  "Alegria 24",                   37.98033674, -0.68980776, -4, -20),
    (4,  "Alegria 25",                   37.980528,   -0.675000,   20, -12),
    (5,  "Spa Valley II",                38.1253082,  -1.3114261,   0,   0),
    (6,  "Alegria Alicante Centro 2",    38.3453,     -0.4815,    -16,  10),
    (7,  "Alegria Alicante IV Viravens", 38.3539152,  -0.4819012,  16,   0),
    (8,  "Alegria Alicante III Jazmin",  38.3553696,  -0.4828247,  -4, -20),
    (9,  "Alegria San Juan",             38.4027084,  -0.4392979,   0,   0),
    (10, "Alegría &amp; Savo Benidorm",  38.5280807,  -0.182062,    8,   8),
    (11, "Puig Campana",                 38.5564444,  -0.2039444,  -8,  -8),
]

# ---------- colors ----------
SEA    = "#9ec3ea"
LAND   = "#f2efe6"
GREEN  = "#c5d8a6"
ROAD   = "#dcd8cd"
RIVER  = "#aecbe8"
LABEL  = "#5b6167"
PIN    = "#1a1a1a"

svg = []
svg.append(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
    f'viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">'
)
svg.append('<defs>'
           f'<clipPath id="landclip"><path d="{land_d}"/></clipPath>'
           '<filter id="soft" x="-60%" y="-60%" width="220%" height="220%">'
           '<feGaussianBlur stdDeviation="14"/></filter>'
           '<filter id="pinshadow" x="-40%" y="-40%" width="180%" height="180%">'
           '<feDropShadow dx="0" dy="1.5" stdDeviation="1.2" flood-opacity="0.35"/>'
           '</filter>'
           '</defs>')
svg.append(f'<rect width="{W}" height="{H}" fill="{SEA}"/>')
# land
svg.append(f'<path d="{land_d}" fill="{LAND}" stroke="#bccfe4" stroke-width="1.4"/>')
# green terrain, rivers, roads clipped to land
svg.append('<g clip-path="url(#landclip)">')
for la, lo, rx, ry, rot in greens:
    cx, cy = xy(la, lo)
    svg.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" '
               f'transform="rotate({rot} {cx} {cy})" fill="{GREEN}" '
               f'opacity="0.55" filter="url(#soft)"/>')
for r in rivers:
    svg.append(f'<path d="{spath(r)}" fill="none" stroke="{RIVER}" '
               f'stroke-width="2" stroke-linecap="round" opacity="0.8"/>')
for r in roads:
    svg.append(f'<path d="{spath(r)}" fill="none" stroke="{ROAD}" '
               f'stroke-width="2.5" stroke-linecap="round"/>')
svg.append('</g>')
# Mar Menor + lagoons (over land)
svg.append(f'<path d="{spath(mar_menor, close=True)}" fill="{SEA}"/>')
for lg in lagoons:
    svg.append(f'<path d="{spath(lg, close=True)}" fill="{SEA}" opacity="0.8"/>')

# city labels
halo = 'stroke="#ffffff" stroke-width="4.5" stroke-linejoin="round" opacity="0.85"'
for name, la, lo, size, anchor, dx, dy, dot in cities:
    cx, cy = xy(la, lo)
    if dot:
        svg.append(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="#ffffff" '
                   f'stroke="#8a9099" stroke-width="1.6"/>')
    tx, ty = cx + dx, cy + dy
    for extra in (halo, f'fill="{LABEL}"'):
        svg.append(f'<text x="{tx}" y="{ty}" font-size="{size}" '
                   f'text-anchor="{anchor}" {extra}>{name}</text>')

# pins
PIN_PATH = ("M0 0 C -3 -9, -13 -11, -13 -24 "
            "A 13 13 0 1 1 13 -24 C 13 -11, 3 -9, 0 0 Z")
for num, name, la, lo, dx, dy in resorts:
    cx, cy = xy(la, lo)
    px, py = cx + dx, cy + dy
    svg.append(f'<g transform="translate({px} {py})" filter="url(#pinshadow)">'
               f'<path d="{PIN_PATH}" fill="{PIN}"/>'
               f'<text x="0" y="-19" font-size="14" font-weight="bold" '
               f'text-anchor="middle" fill="#ffffff">{num}</text></g>')

# legend (bottom right, over the sea)
LW_ = 330
row_h = 27
LH = 20 + row_h * len(resorts) + 12
LX, LY = W - LW_ - 30, H - LH - 30
svg.append(f'<rect x="{LX}" y="{LY}" width="{LW_}" height="{LH}" rx="10" '
           f'fill="#ffffff" opacity="0.95" stroke="#d5d9de"/>')
for i, (num, name, *_rest) in enumerate(resorts):
    ry = LY + 20 + row_h * i + 8
    svg.append(f'<circle cx="{LX + 24}" cy="{ry}" r="10.5" fill="{PIN}"/>')
    svg.append(f'<text x="{LX + 24}" y="{ry + 4}" font-size="12" '
               f'font-weight="bold" text-anchor="middle" fill="#ffffff">{num}</text>')
    svg.append(f'<text x="{LX + 44}" y="{ry + 4.5}" font-size="14" '
               f'fill="#3c4043">{name}</text>')

svg.append('</svg>')

out = "\n".join(svg)
with open("resorts-map.svg", "w", encoding="utf-8") as f:
    f.write(out)
with open("preview.html", "w", encoding="utf-8") as f:
    f.write(f'<!doctype html><meta charset="utf-8">'
            f'<style>html,body{{margin:0;padding:0;background:{SEA}}}'
            f'svg{{display:block}}</style>'
            f'<body>{out}</body>')
print(f"SVG written: {W}x{H}")
