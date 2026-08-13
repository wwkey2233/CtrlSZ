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

# ---------- coastline (Natural Earth 10m, north -> south) ----------
coast = [(40.00288, 0.0405), (39.93195, -0.00292), (39.9018, -0.02868), (39.84793, -0.0913), (39.71544, -0.19449), (39.70494, -0.19982), (39.68085, -0.20214), (39.66409, -0.20893), (39.65139, -0.21984), (39.63105, -0.24372), (39.61624, -0.25744), (39.5987, -0.26956), (39.58181, -0.27489), (39.56936, -0.28148), (39.534, -0.31273), (39.51622, -0.32335), (39.48041, -0.33059), (39.43068, -0.32747), (39.38813, -0.32067), (39.32201, -0.30134), (39.21545, -0.2387), (39.19934, -0.22782), (39.18184, -0.21549), (39.17524, -0.22786), (39.16627, -0.24218), (39.14805, -0.2365), (39.11178, -0.2267), (39.07869, -0.21003), (39.04226, -0.18404), (39.00214, -0.15803), (38.95112, -0.12068), (38.93651, -0.10595), (38.9134, -0.06859), (38.88276, -0.031), (38.8697, -0.00975), (38.86433, 0.01743), (38.86078, 0.06308), (38.84992, 0.11101), (38.831, 0.15398), (38.80353, 0.18531), (38.80191, 0.181), (38.79609, 0.17091), (38.79181, 0.18287), (38.78522, 0.19077), (38.76813, 0.21787), (38.77021, 0.22771), (38.75788, 0.23406), (38.74226, 0.23455), (38.73457, 0.22771), (38.73371, 0.20899), (38.73041, 0.19207), (38.72403, 0.17677), (38.71353, 0.16261), (38.69245, 0.15089), (38.68993, 0.14894), (38.68635, 0.14503), (38.68549, 0.12574), (38.68281, 0.11858), (38.67255, 0.10532), (38.66763, 0.09368), (38.66096, 0.08302), (38.64521, 0.07313), (38.63101, 0.08058), (38.63483, 0.06044), (38.63223, 0.04664), (38.62739, 0.03338), (38.62474, 0.01503), (38.62442, -0.01476), (38.62067, -0.0288), (38.61172, -0.04296), (38.59528, -0.05476), (38.58076, -0.05508), (38.56696, -0.05362), (38.55272, -0.06005), (38.53994, -0.07543), (38.53535, -0.0902), (38.53535, -0.13174), (38.52725, -0.17699), (38.5196, -0.20214), (38.50165, -0.23396), (38.47004, -0.32942), (38.46162, -0.34455), (38.45002, -0.35082), (38.44595, -0.35871), (38.41376, -0.39517), (38.39887, -0.40608), (38.37934, -0.41015), (38.36896, -0.40998), (38.36481, -0.41369), (38.36343, -0.44587), (38.36005, -0.46019), (38.35187, -0.47057), (38.33674, -0.47436), (38.33837, -0.50984), (38.29865, -0.51879), (38.20722, -0.50402), (38.1955, -0.51545), (38.19217, -0.53287), (38.1942, -0.56884), (38.18964, -0.59138), (38.17805, -0.60949), (38.16242, -0.62369), (38.14582, -0.63439), (38.13166, -0.64074), (38.11603, -0.64501), (38.0738, -0.64802), (38.00776, -0.6525), (37.98933, -0.65453), (37.98029, -0.6634), (37.97215, -0.68993), (37.95629, -0.70885), (37.94302, -0.71841), (37.86335, -0.75862), (37.84707, -0.76073), (37.84585, -0.76057), (37.80606, -0.75609), (37.79613, -0.76073), (37.82282, -0.78799), (37.77009, -0.81241), (37.76138, -0.82555), (37.75609, -0.84781), (37.7425, -0.85611), (37.72378, -0.85261), (37.6767, -0.81981), (37.6669, -0.80993), (37.65009, -0.7777), (37.6413, -0.75479), (37.63935, -0.73485), (37.65152, -0.72647), (37.64301, -0.708), (37.63133, -0.70124), (37.61953, -0.70531), (37.61054, -0.71972), (37.60342, -0.72789), (37.59943, -0.73664), (37.59943, -0.74568), (37.60431, -0.75451), (37.5996, -0.76403), (37.59146, -0.79149), (37.58845, -0.80797), (37.5764, -0.83642), (37.5764, -0.87389), (37.57429, -0.88671), (37.56904, -0.90062), (37.55589, -0.92516), (37.56102, -0.93371), (37.5764, -0.9735), (37.58145, -1.00642), (37.58259, -1.06994), (37.58088, -1.08776), (37.5764, -1.10342), (37.56867, -1.11465), (37.55903, -1.11999), (37.54938, -1.11685), (37.53213, -1.10577), (37.538, -1.13717), (37.54375, -1.16706), (37.55508, -1.17341), (37.56388, -1.17858), (37.56656, -1.19973), (37.57608, -1.22899), (37.5792, -1.2427), (37.56701, -1.25767), (37.55766, -1.26167), (37.55842, -1.28978), (37.56199, -1.32374), (37.54991, -1.35326), (37.54137, -1.36917), (37.50654, -1.41369), (37.49811, -1.43037), (37.4947, -1.45023), (37.4927, -1.45556), (37.48798, -1.46349), (37.48224, -1.4709), (37.47761, -1.47411), (37.47272, -1.47667), (37.43977, -1.48729), (37.43321, -1.48835), (37.4278, -1.49694), (37.42927, -1.5028), (37.43268, -1.50817), (37.43321, -1.515), (37.42866, -1.52391), (37.41498, -1.54373), (37.41218, -1.55297), (37.40994, -1.56774), (37.39228, -1.61872), (37.38104, -1.64162), (37.36925, -1.64591), (37.36126, -1.65284), (37.36331, -1.67089), (37.35444, -1.68016), (37.33698, -1.68578), (37.31643, -1.69896), (37.28242, -1.7285), (37.23522, -1.78722), (37.20706, -1.81273), (37.16637, -1.83035), (37.13162, -1.83776), (37.10444, -1.84984), (37.07661, -1.85521), (37.01549, -1.885), (36.98762, -1.90612)]

land_d = (
    spath(coast)
    + f" L-60,{H + 60} L-60,-60 L{xy(coast[0][0], coast[0][1])[0]},-60 Z"
)

# La Manga sandbar island (Natural Earth 10m ring, drawn as land over the sea)
la_manga =[(37.74775, -0.73274), (37.75365, -0.73754), (37.76398, -0.74364), (37.76821, -0.74698), (37.77049, -0.7482), (37.77318, -0.7482), (37.77489, -0.74942), (37.7744, -0.75451), (37.74604, -0.75031), (37.71328, -0.75121), (37.68378, -0.7469), (37.66519, -0.72647), (37.70246, -0.74014), (37.72553, -0.74185)]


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
    (6,  "Alegria Alicante IV Viravens", 38.3539152,  -0.4819012,  16,   0),
    (7,  "Alegria Alicante III Jazmin",  38.3553696,  -0.4828247,  -4, -20),
    (8,  "Alegria Alicante Centro 2",    38.3453,     -0.4815,    -16,  10),
    (9,  "Alegria San Juan",             38.4027084,  -0.4392979,   0,   0),
    (10, "Puig Campana",                 38.5564444,  -0.2039444,  -8,  -8),
    (11, "Alegría &amp; Savo Benidorm",  38.5280807,  -0.182062,    8,   8),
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
# La Manga sandbar (land island) + salt lagoons (over land)
svg.append(f'<path d="{spath(la_manga, close=True)}" fill="{LAND}" '
           f'stroke="#bccfe4" stroke-width="1.2"/>')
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
