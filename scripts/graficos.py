#!/usr/bin/env python3
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "graficos"

W = 720
PAD = 28
FONT = "Satoshi, -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif"

LIGHT = {
    "bg": "#ffffff", "ink": "#0b0620", "ink2": "#4a4660", "muted": "#7a768c",
    "grid": "#eeedf3", "base": "#cdcad8", "box": "#e4e1ec",
    "s1": "#683cfe", "s2": "#0f8f80", "s3": "#d9822b", "cmp": "#b4b0c5", "cmpl": "#8f8aa3",
}
DARK = {
    "bg": "#0b0620", "ink": "#f2f0f7", "ink2": "#c8c4d6", "muted": "#938ea6",
    "grid": "#1c1631", "base": "#3a3450", "box": "#2a2340",
    "s1": "#7b5cff", "s2": "#169c8c", "s3": "#d47a2c", "cmp": "#4f4868", "cmpl": "#6f6889",
}


def palette(p):
    return ":root{" + ";".join(f"--{k}:{v}" for k, v in p.items()) + "}"


STYLE = (
    palette(LIGHT)
    + "@media (prefers-color-scheme:dark){" + palette(DARK) + "}"
    + f"text{{font-family:{FONT};fill:var(--ink)}}"
    ".bg{fill:var(--bg)}"
    ".t{font-size:17px;font-weight:600;letter-spacing:-.01em}"
    ".st{font-size:12.5px;fill:var(--ink2)}"
    ".ax{font-size:11px;fill:var(--muted)}"
    ".lb{font-size:12px;fill:var(--ink2)}"
    ".lbb{font-size:12px;font-weight:600}"
    ".v{font-size:12px;font-weight:600}"
    ".vs{font-size:11px;fill:var(--muted)}"
    ".h{font-size:12.5px;font-weight:600}"
    ".big{font-size:24px;font-weight:600;letter-spacing:-.02em}"
    ".note{font-size:10.5px;fill:var(--muted)}"
    ".brand{font-size:9.5px;font-weight:700;letter-spacing:.2em;fill:var(--muted)}"
    ".grid{stroke:var(--grid);stroke-width:1}"
    ".base{stroke:var(--base);stroke-width:1}"
    ".box{fill:none;stroke:var(--box);stroke-width:1}"
    ".f1{fill:var(--s1)}.f2{fill:var(--s2)}.f3{fill:var(--s3)}.fc{fill:var(--cmp)}.fcl{fill:var(--cmpl)}"
    ".k1{stroke:var(--s1)}.k2{stroke:var(--s2)}.k3{stroke:var(--s3)}.kc{stroke:var(--cmpl)}"
    ".ln{fill:none;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}"
    ".ring{stroke:var(--bg);stroke-width:2}"
)

YEARS = list(range(2011, 2026))

ARAGON = {
    "hechos": [1212, 1424, 1468, 1926, 2013, 2066, 2426, 3769, 5163, 7826, 8461, 9620, 12185, 12497, 14140],
    "fraude": [631, 984, 927, 1426, 1470, 1437, 1860, 3131, 4536, 6970, 7310, 8732, 10891, 11081, 12594],
    "esclarecidos": [482, 468, 506, 537, 540, 627, 648, 773, 843, 983, 1290, 1345, 1733, 1748, 2020],
    "detenciones": [188, 150, 220, 194, 159, 144, 133, 110, 338, 297, 345, 368, 558, 524, 453],
    "victimizaciones": [1007, 1192, 1186, 1536, 1532, 1589, 1749, 2854, 3924, 6085, 6640, 6918, 8115, 9124, 10965],
}

PROVINCIAS = {
    "Zaragoza": [956, 1182, 1187, 1568, 1546, 1608, 1894, 2963, 4099, 6057, 6463, 7227, 8783, 8907, 10250],
    "Huesca": [167, 149, 177, 208, 274, 285, 354, 516, 768, 1240, 1248, 1539, 2113, 2295, 2496],
    "Teruel": [89, 93, 104, 150, 193, 173, 178, 290, 296, 529, 750, 854, 1289, 1295, 1394],
}

MUNICIPIOS = {
    "Zaragoza": {2019: 2918, 2021: 4848, 2022: 4965, 2023: 5635, 2024: 5700, 2025: 6705},
    "Huesca": {2019: 210, 2021: 422, 2022: 345, 2023: 419, 2024: 535, 2025: 636},
    "Teruel": {2019: 61, 2021: 157, 2022: 158, 2023: 276, 2024: 364, 2025: 316},
}

SEMESTRE = [
    ("Comunidad y provincias", [
        ("Aragón", 6560, 7275),
        ("Provincia de Zaragoza", 4783, 5092),
        ("Provincia de Huesca", 1120, 1354),
        ("Provincia de Teruel", 657, 829),
    ]),
    ("Municipios de más de 20.000 habitantes", [
        ("Zaragoza", 3063, 3593),
        ("Huesca", 261, 343),
        ("Teruel", 149, 198),
        ("Calatayud", 87, 106),
    ]),
]

INCIBE = [("Zaragoza", 61370, 83301), ("Huesca", 9259, 15932), ("Teruel", 5564, 6453)]
INCIBE_ESPANA = {2022: 3309302, 2023: 4180840}

PROBLEMAS = [
    ("2003*", 24.4, 33.9), ("2004-05*", 26.3, 27.3), ("2005-06", 17.4, 19.8),
    ("2006-07", 15.7, 15.9), ("2007-08", 9.5, 11.2), ("2008-09", 15.1, 12.6),
]

EDICIONES = ["2002", "2003", "2004-05", "2005-06", "2006-07", "2007-08", "2008-09"]
HERRAMIENTAS = [
    ("Antivirus", [94.8, 96.9, 96.9, 95.2, 96.9, 96.6, 97.5], [93.3, 96.3, 96.2, 97.0, 97.0, 97.1, 96.8]),
    ("Cortafuegos", [44.9, 35.4, 55.2, 69.0, 72.5, 76.8, 82.7], [45.4, 46.4, 59.3, 68.8, 71.1, 76.8, 79.9]),
    ("Servidor seguro", [57.1, 46.4, 37.2, 45.2, 54.6, 48.9, 56.0], [59.0, 52.9, 36.6, 44.0, 45.9, 49.1, 53.2]),
]

SISTEMAS = [("2016", 48.5, 85.8), ("2017", 40.2, 86.5), ("2018", 43.8, 84.2)]

MEDIDAS_2019 = [
    ("Software actualizado", 94.9, 92.5),
    ("Copia de seguridad en otra ubicación", 90.3, 71.9),
    ("Autenticación con contraseña fuerte", 76.6, 63.8),
    ("Control de acceso a la red", 75.8, 39.0),
    ("Red privada virtual (VPN)", 41.9, 10.4),
    ("Registros para analizar incidentes", 40.5, 14.4),
    ("Técnicas de encriptación", 28.2, 22.8),
    ("Test de seguridad TIC", 27.4, 9.8),
    ("Evaluación de riesgos TIC", 25.8, 11.5),
    ("Autenticación biométrica", 19.2, 18.2),
]

CESA = [
    ("Medidas y formación", [
        ("Pymes con medidas de seguridad", 52.8, 55.3),
        ("Formación TIC voluntaria", 37.4, 41.6),
        ("Formación TIC obligatoria", 16.9, 20.1),
    ]),
    ("Empresas afectadas por cibersucesos", [
        ("Total", 15.7, 16.9),
        ("Industria", 12.7, 15.8),
        ("Construcción", 10.4, 12.7),
        ("Servicios", 19.1, 18.6),
    ]),
]

SRC_PORTAL = "Fuente: Ministerio del Interior, Portal Estadístico de Criminalidad (series anuales de cibercriminalidad)."


def fmt(n, dec=0):
    return f"{n:,.{dec}f}".replace(",", " ").replace(".", ",").replace(" ", ".")


def pct(x, dec=1, sign=False):
    s = fmt(abs(x), dec) + "%"
    if sign:
        s = ("+" if x >= 0 else "-") + s
    return s


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tw(s, size=12, bold=False):
    return len(str(s)) * size * (0.58 if bold else 0.54)


def nice(vmax, n=3):
    best = None
    for p in range(-1, 8):
        for m in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8):
            step = m * 10 ** p
            k = math.ceil(vmax / step - 1e-9)
            if 2 <= k <= n and (best is None or (k * step, k) < (best[0] * best[1], best[0])):
                best = (k, step)
    k, step = best
    return [i * step for i in range(k + 1)], k * step


def count_label(v, top):
    if v == 0:
        return "0"
    if top >= 10000:
        return fmt(v / 1000, 0 if v % 1000 == 0 else 1) + " mil"
    return fmt(v)


class Chart:
    def __init__(self, name, h, title, subtitle, source, desc, notes=()):
        self.name, self.h, self.title, self.desc = name, h, title, desc
        self.parts = []
        self.text(PAD, 40, title, "t")
        y = 62
        for line in subtitle:
            self.text(PAD, y, line, "st")
            y += 18
        self.top = y + 8
        y = h - 20
        self.text(PAD, y, source, "note")
        self.text(W - PAD, y, "ARAINTEL", "brand", "end")
        for line in reversed(notes):
            y -= 15
            self.text(PAD, y, line, "note")
        self.bottom = y - 30

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, cls, anchor="start"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}"{a}>{esc(s)}</text>')

    def runs(self, x, y, items, anchor="start"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        dx = ' dx="5"'
        spans = "".join(
            f'<tspan class="{cls}"{dx if i else ""}>{esc(s)}</tspan>' for i, (s, cls) in enumerate(items)
        )
        self.add(f'<text x="{x:.1f}" y="{y:.1f}"{a}>{spans}</text>')

    def hline(self, x1, x2, y, cls):
        y = round(y) + 0.5
        self.add(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" class="{cls}"/>')

    def vline(self, x, y1, y2, cls):
        x = round(x) + 0.5
        self.add(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" class="{cls}"/>')

    def column(self, x, y, w, base, cls, r=4):
        if base - y <= 0:
            return
        r = min(r, base - y, w / 2)
        self.add(
            f'<path class="{cls}" d="M{x:.1f},{base:.1f}V{y + r:.1f}Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f}'
            f'H{x + w - r:.1f}Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f}V{base:.1f}Z"/>'
        )

    def bar(self, x0, y, length, th, cls, r=4):
        if length <= 0:
            return
        r = min(r, length, th / 2)
        x1 = x0 + length
        self.add(
            f'<path class="{cls}" d="M{x0:.1f},{y:.1f}H{x1 - r:.1f}Q{x1:.1f},{y:.1f} {x1:.1f},{y + r:.1f}'
            f'V{y + th - r:.1f}Q{x1:.1f},{y + th:.1f} {x1 - r:.1f},{y + th:.1f}H{x0:.1f}Z"/>'
        )

    def polyline(self, pts, cls):
        if len(pts) > 1:
            d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            self.add(f'<path class="ln {cls}" d="{d}"/>')

    def dot(self, x, y, cls, r=4):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="{cls} ring"/>')

    def swatch(self, x, y, cls, label, kind="bar"):
        if kind == "line":
            self.add(f'<line x1="{x:.1f}" y1="{y - 4:.1f}" x2="{x + 14:.1f}" y2="{y - 4:.1f}" class="ln {cls}"/>')
            self.text(x + 20, y, label, "lb")
            return x + 20 + tw(label) + 18
        self.add(f'<rect x="{x:.1f}" y="{y - 9:.1f}" width="10" height="10" rx="2" class="{cls}"/>')
        self.text(x + 16, y, label, "lb")
        return x + 16 + tw(label) + 18

    def save(self):
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{self.h}" viewBox="0 0 {W} {self.h}" '
            f'role="img" aria-labelledby="title desc">'
            f'<title id="title">{esc(self.title)}</title><desc id="desc">{esc(self.desc)}</desc>'
            f"<style>{STYLE}</style>"
            f'<rect class="bg" width="{W}" height="{self.h}" rx="12"/>'
            + "".join(self.parts)
            + "</svg>\n"
        )
        (OUT / f"{self.name}.svg").write_text(svg, encoding="utf-8")


def y_grid(c, left, right, top, bottom, ticks, vtop, label):
    for t in ticks:
        y = bottom - (bottom - top) * t / vtop
        c.hline(left, right, y, "base" if t == 0 else "grid")
        c.text(left - 8, y + 4, label(t), "ax", "end")


def place_labels(items, gap=15):
    items = sorted(items, key=lambda i: i[0])
    for i in range(1, len(items)):
        if items[i][0] - items[i - 1][0] < gap:
            items[i] = (items[i - 1][0] + gap,) + items[i][1:]
    return items


def chart_aragon():
    h = ARAGON["hechos"]
    c = Chart(
        "01-cibercriminalidad-aragon", 400,
        "Cibercriminalidad en Aragón, 2011–2025",
        ["Hechos conocidos por año. De 1.212 en 2011 a 14.140 en 2025, casi doce veces más.",
         f"El fraude informático pasa del {pct(100 * ARAGON['fraude'][0] / h[0], 0)} al "
         f"{pct(100 * ARAGON['fraude'][-1] / h[-1], 0)} del total."],
        SRC_PORTAL,
        "Columnas con los hechos conocidos de cibercriminalidad en Aragón de 2011 a 2025.",
    )
    left, right, top, bottom = PAD + 44, W - PAD, c.top + 18, c.bottom - 18
    ticks, vtop = nice(max(h), 3)
    y_grid(c, left, right, top, bottom, ticks, vtop, lambda v: count_label(v, vtop))
    slot = (right - left) / len(h)
    bw = min(22, slot * 0.55)
    for i, (year, v) in enumerate(zip(YEARS, h)):
        x = left + i * slot + (slot - bw) / 2
        y = bottom - (bottom - top) * v / vtop
        last = i == len(h) - 1
        c.column(x, y, bw, bottom, "f1" if last else "fc")
        if i in (0, len(h) - 1):
            c.text(x + bw / 2, y - 8, fmt(v), "v", "middle")
        if year % 2 == 1:
            c.text(x + bw / 2, bottom + 18, str(year), "ax", "middle")
    c.save()


def line_chart(c, series, xs, left, right, top, bottom, vtop, label_end):
    n = len(xs)
    def px(i):
        return left + (right - left) * i / (n - 1)
    ends = []
    for cls, values, name in series:
        pts = [(px(i), bottom - (bottom - top) * v / vtop) for i, v in enumerate(values)]
        c.polyline(pts, "k" + cls)
        c.dot(*pts[-1], "fcl" if cls == "c" else "f" + cls)
        ends.append((pts[-1][1], name, values[-1]))
    if label_end:
        for y, name, v in place_labels(ends):
            c.runs(right + 10, y + 4, [(label_end(v), "v"), (name, "lb")])
    return px


def chart_provincias():
    c = Chart(
        "02-cibercriminalidad-provincias", 410,
        "Cibercriminalidad por provincias, 2011–2025",
        ["Hechos conocidos por año. Zaragoza concentra el 72% de los casos de 2025;",
         "Huesca y Teruel crecen más rápido desde 2019."],
        SRC_PORTAL,
        "Líneas con los hechos conocidos de cibercriminalidad en Zaragoza, Huesca y Teruel de 2011 a 2025.",
    )
    x = PAD
    for cls, name in (("k1", "Zaragoza"), ("k2", "Huesca"), ("k3", "Teruel")):
        x = c.swatch(x, c.top + 4, cls, name, "line")
    left, right, top, bottom = PAD + 44, W - PAD - 112, c.top + 34, c.bottom - 18
    ticks, vtop = nice(max(PROVINCIAS["Zaragoza"]), 3)
    y_grid(c, left, right, top, bottom, ticks, vtop, lambda v: count_label(v, vtop))
    px = line_chart(
        c, [("1", PROVINCIAS["Zaragoza"], "Zaragoza"), ("2", PROVINCIAS["Huesca"], "Huesca"),
            ("3", PROVINCIAS["Teruel"], "Teruel")],
        YEARS, left, right, top, bottom, vtop, fmt,
    )
    for i, year in enumerate(YEARS):
        if year % 2 == 1:
            c.text(px(i), bottom + 18, str(year), "ax", "middle")
    c.save()


def small_line(c, x0, y0, pw, ph, title, values, xs, cls, value_fmt, axis_fmt, xticks):
    c.text(x0, y0 + 12, title, "h")
    left, right, top, bottom = x0 + 44, x0 + pw - 12, y0 + 34, y0 + ph - 18
    ticks, vtop = nice(max(v for v in values if v is not None))
    y_grid(c, left, right, top, bottom, ticks, vtop, lambda v: axis_fmt(v, vtop))
    n = len(xs)
    def px(i):
        return left + (right - left) * i / (n - 1)
    seg = []
    for i, v in enumerate(values):
        if v is None:
            c.polyline(seg, "k" + cls)
            seg = []
            continue
        seg.append((px(i), bottom - (bottom - top) * v / vtop))
    c.polyline(seg, "k" + cls)
    pts = [(px(i), bottom - (bottom - top) * v / vtop) for i, v in enumerate(values) if v is not None]
    known = [v for v in values if v is not None]
    c.dot(*pts[0], "f" + cls)
    c.dot(*pts[-1], "f" + cls)
    c.text(pts[0][0], pts[0][1] - 10, value_fmt(known[0]), "vs", "start")
    rising = known[-1] >= known[-2]
    c.text(pts[-1][0], pts[-1][1] + (-10 if rising else 20), value_fmt(known[-1]), "v", "end")
    for i in xticks:
        c.text(px(i), bottom + 17, str(xs[i]), "ax", "middle")


def chart_respuesta():
    tasa = [100 * e / hh for e, hh in zip(ARAGON["esclarecidos"], ARAGON["hechos"])]
    c = Chart(
        "03-victimas-esclarecimiento-aragon", 520,
        "Víctimas, esclarecimiento y detenciones en Aragón, 2011–2025",
        ["Cada panel tiene su propia escala. Las víctimas se multiplican casi por once mientras",
         "la proporción de hechos esclarecidos cae del 40% al 14%."],
        SRC_PORTAL,
        "Cuatro paneles: victimizaciones, hechos esclarecidos, detenciones e investigados y porcentaje de esclarecimiento en Aragón.",
        notes=["Esclarecimiento: hechos esclarecidos entre hechos conocidos, calculado por Araintel."],
    )
    gap = 40
    pw = (W - 2 * PAD - gap) / 2
    ph = (c.bottom - c.top - 28) / 2
    panels = [
        ("Victimizaciones", ARAGON["victimizaciones"], fmt, count_label),
        ("Hechos esclarecidos", ARAGON["esclarecidos"], fmt, count_label),
        ("Detenciones e investigados", ARAGON["detenciones"], fmt, count_label),
        ("Esclarecimiento", tasa, lambda v: pct(v, 1), lambda v, top: pct(v, 0)),
    ]
    for k, (title, values, value_fmt, axis_fmt) in enumerate(panels):
        x0 = PAD + (k % 2) * (pw + gap)
        y0 = c.top + (k // 2) * (ph + 28)
        small_line(c, x0, y0, pw, ph, title, values, YEARS, "1", value_fmt, axis_fmt, [0, 7, 14])
    c.save()


def chart_municipios():
    xs = list(range(2019, 2026))
    c = Chart(
        "04-cibercriminalidad-capitales", 330,
        "Cibercriminalidad en las capitales de provincia, 2019–2025",
        ["Hechos conocidos por año en cada municipio, con escala propia. No hay dato municipal",
         "de 2020: el Balance de ese año no desglosa la cibercriminalidad."],
        "Fuente: Ministerio del Interior, Balances de Criminalidad del cuarto trimestre (cada año, tomado del balance siguiente).",
        "Tres paneles con la cibercriminalidad en los municipios de Zaragoza, Huesca y Teruel entre 2019 y 2025.",
    )
    gap = 28
    pw = (W - 2 * PAD - 2 * gap) / 3
    for k, (name, cls) in enumerate((("Zaragoza", "1"), ("Huesca", "2"), ("Teruel", "3"))):
        values = [MUNICIPIOS[name].get(y) for y in xs]
        x0 = PAD + k * (pw + gap)
        small_line(c, x0, c.top, pw, c.bottom - c.top, name, values, xs, cls, fmt, count_label, [0, 6])
    c.save()


def chart_semestre():
    rows = sum(len(r) for _, r in SEMESTRE)
    c = Chart(
        "05-primer-semestre-2026", 160 + rows * 30 + len(SEMESTRE) * 30,
        "Primer semestre de 2026: variación frente a 2025",
        ["Cibercriminalidad de enero a junio, comparada con el mismo periodo de 2025.",
         "Datos provisionales, pendientes de consolidar."],
        "Fuente: Ministerio del Interior, Balance de Criminalidad del segundo trimestre de 2026.",
        "Barras horizontales con la variación de la cibercriminalidad en el primer semestre de 2026 por ámbito.",
    )
    label_w, right_w = 168, 112
    x0 = PAD + label_w
    xmax = W - PAD - right_w
    vmax = max(100 * (b - a) / a for _, r in SEMESTRE for _, a, b in r)
    scale = (xmax - x0 - 48) / vmax
    y = c.top + 6
    for group, items in SEMESTRE:
        c.text(PAD, y + 10, group.upper(), "brand")
        y += 22
        top_group = y
        for name, a, b in items:
            v = 100 * (b - a) / a
            c.text(PAD, y + 15, name, "lbb" if name == "Aragón" else "lb")
            c.bar(x0, y + 5, v * scale, 12, "f1")
            c.text(x0 + v * scale + 8, y + 15, pct(v, 1, True), "v")
            c.text(W - PAD, y + 15, f"{fmt(a)} → {fmt(b)}", "vs", "end")
            y += 30
        c.vline(x0, top_group, y - 4, "base")
        y += 8
    c.save()


def chart_incibe():
    total = ("Aragón", sum(r[1] for r in INCIBE), sum(r[2] for r in INCIBE))
    rows = [total] + INCIBE
    c = Chart(
        "06-incibe-dispositivos-vulnerables", 360,
        "Dispositivos vulnerables detectados por INCIBE en Aragón",
        ["Puntos de conexión a Internet expuestos, comprometidos o vulnerables. Aragón pasa del",
         f"{pct(100 * total[1] / INCIBE_ESPANA[2022])} al {pct(100 * total[2] / INCIBE_ESPANA[2023])} del total nacional entre 2022 y 2023."],
        "Fuente: INCIBE, Balances de Ciberseguridad 2022 y 2023. Aragón: suma de las tres provincias.",
        "Barras horizontales con los dispositivos vulnerables de 2022 y 2023 en Aragón y sus provincias.",
    )
    x = PAD
    for cls, name in (("fc", "2022"), ("f1", "2023")):
        x = c.swatch(x, c.top + 4, cls, name)
    label_w = 92
    x0 = PAD + label_w
    scale = (W - PAD - 70 - x0) / total[2]
    y = c.top + 22
    for name, a, b in rows:
        c.text(PAD, y + 17, name, "lbb" if name == "Aragón" else "lb")
        c.bar(x0, y + 4, a * scale, 10, "fc")
        c.text(x0 + a * scale + 8, y + 13, fmt(a), "vs")
        c.bar(x0, y + 16, b * scale, 10, "f1")
        c.text(x0 + b * scale + 8, y + 25, fmt(b), "v")
        y += 44
    c.vline(x0, c.top + 22, y - 8, "base")
    c.save()


def tiles(c, y, heading, items):
    c.text(PAD, y, heading.upper(), "brand")
    c.hline(PAD, W - PAD, y + 10, "grid")
    tw_ = (W - 2 * PAD) / len(items)
    for i, (value, lines) in enumerate(items):
        x = PAD + i * tw_
        c.text(x, y + 48, value, "big")
        for j, line in enumerate(lines):
            c.text(x, y + 70 + j * 15, line, "lb")


def chart_ast():
    c = Chart(
        "07-ast-ciberseguridad", 560,
        "Ciberseguridad en la Administración de Aragón (AST)",
        ["Indicadores publicados por Aragonesa de Servicios Telemáticos, que opera el centro de",
         "ciberseguridad del Gobierno de Aragón."],
        "Fuente: AST, memorias anuales 2018–2024 y nota del 3 de abril de 2023.",
        "Indicadores de ciberseguridad de AST de la memoria de 2024 y de la nota de abril de 2023, y cronología de hitos entre 2018 y 2024.",
    )
    y = c.top + 12
    tiles(c, y, "2024 · Memoria anual", [
        ("24.002", ["dispositivos", "monitorizados"]),
        ("389.580", ["alertas de seguridad", "atendidas"]),
        ("4,77%", ["de esas alertas, de", "criticidad alta"]),
        ("716", ["incidentes", "reportados al CCN", "(LUCIA)"]),
        ("27", ["incidentes de cierta", "importancia,", "ninguno crítico"]),
    ])
    y += 138
    tiles(c, y, "Nota de AST · Abril de 2023", [
        ("+7 M", ["amenazas frenadas", "por el antiDDoS", "en el último año"]),
        ("+900.000", ["detecciones de", "malware en 2022"]),
        ("≈100.000", ["amenazas externas", "bloqueadas al día"]),
        ("+40.000", ["comportamientos", "revisados al mes", "por AST CERT"]),
        ("≈40%", ["del correo recibido", "es spam, de media"]),
    ])
    y += 138
    c.text(PAD, y, "HITOS", "brand")
    c.hline(PAD, W - PAD, y + 10, "grid")
    hitos = [
        ("2018", ["Convenio con el", "Centro Criptológico", "Nacional"]),
        ("2019", ["Revalida el Esquema", "Nacional de", "Seguridad (ALTA)"]),
        ("2020–2023", ["Ningún incidente", "directo relevante en", "su infraestructura"]),
        ("Abril 2023", ["Entra en servicio", "el centro de", "operaciones (SOC)"]),
        ("2024", ["27 incidentes de", "cierta importancia,", "ninguno crítico"]),
    ]
    ly = y + 44
    step = (W - 2 * PAD) / len(hitos)
    c.hline(PAD + 4, W - PAD - step + 4, ly, "base")
    for i, (when, lines) in enumerate(hitos):
        x = PAD + 4 + i * step
        c.dot(x, ly + 0.5, "f1", 4)
        c.text(x - 4, ly - 12, when, "v")
        for j, line in enumerate(lines):
            c.text(x - 4, ly + 24 + j * 15, line, "lb")
    c.save()


def chart_problemas():
    c = Chart(
        "08-empresas-problemas-seguridad", 400,
        "Empresas con algún problema de seguridad informática, 2003–2009",
        ["Porcentaje de empresas con conexión a Internet que sufrieron algún problema de",
         "seguridad en los doce meses anteriores. Aragón frente a España."],
        "Fuente: IAEST a partir de la Encuesta sobre el uso de TIC y del comercio electrónico en las empresas (INE).",
        "Líneas con el porcentaje de empresas con problemas de seguridad en Aragón y España entre 2003 y 2009.",
        notes=["* El fichero del IAEST rotula ambos bloques como «España»; se toma el primero como Aragón, como en el resto de sus tablas."],
    )
    x = PAD
    x = c.swatch(x, c.top + 4, "k1", "Aragón", "line")
    c.swatch(x, c.top + 4, "kc", "España", "line")
    left, right, top, bottom = PAD + 40, W - PAD - 110, c.top + 34, c.bottom - 18
    ticks, vtop = [0, 10, 20, 30, 40], 40
    y_grid(c, left, right, top, bottom, ticks, vtop, lambda v: pct(v, 0))
    xs = [r[0] for r in PROBLEMAS]
    px = line_chart(
        c, [("c", [r[2] for r in PROBLEMAS], "España"), ("1", [r[1] for r in PROBLEMAS], "Aragón")],
        xs, left, right, top, bottom, vtop, lambda v: pct(v),
    )
    for i, label in enumerate(xs):
        c.text(px(i), bottom + 18, label, "ax", "middle")
    c.save()


def chart_herramientas():
    c = Chart(
        "09-empresas-herramientas-seguridad", 380,
        "Herramientas de seguridad en las empresas, 2002–2009",
        ["Porcentaje de empresas con conexión a Internet que usan cada herramienta.",
         "Aragón frente a España."],
        "Fuente: IAEST a partir de la Encuesta sobre el uso de TIC y del comercio electrónico en las empresas (INE).",
        "Tres paneles con el uso de antivirus, cortafuegos y servidor seguro en empresas de Aragón y España.",
        notes=["En 2002 la base son las empresas con conexión a Internet y página web."],
    )
    x = PAD
    x = c.swatch(x, c.top + 4, "k1", "Aragón", "line")
    c.swatch(x, c.top + 4, "kc", "España", "line")
    gap = 26
    pw = (W - 2 * PAD - 2 * gap) / 3
    y0 = c.top + 22
    for k, (name, ar, es) in enumerate(HERRAMIENTAS):
        x0 = PAD + k * (pw + gap)
        c.text(x0, y0 + 12, name, "h")
        left, right, top, bottom = x0 + 34, x0 + pw - 6, y0 + 34, c.bottom - 18
        y_grid(c, left, right, top, bottom, [0, 50, 100], 100, lambda v: pct(v, 0))
        n = len(EDICIONES)
        def px(i, left=left, right=right):
            return left + (right - left) * i / (n - 1)
        for cls, values in (("c", es), ("1", ar)):
            pts = [(px(i), bottom - (bottom - top) * v / 100) for i, v in enumerate(values)]
            c.polyline(pts, "k" + cls)
            c.dot(*pts[-1], ("fcl" if cls == "c" else "f1"))
        yend = bottom - (bottom - top) * ar[-1] / 100
        c.text(px(n - 1), yend - 10 if ar[-1] >= es[-1] else yend + 18, pct(ar[-1]), "v", "end")
        c.text(px(0), bottom + 17, "2002", "ax", "start")
        c.text(px(n - 1), bottom + 17, "2008-09", "ax", "end")
    c.save()


def chart_sistemas():
    rows = [(f"Primer trimestre de {year}", large, small) for year, small, large in SISTEMAS]
    c = Chart(
        "10-empresas-sistemas-seguridad", 176 + len(rows) * 34,
        "Empresas de Aragón con sistemas internos de seguridad, 2016–2018",
        ["Porcentaje de empresas, por tamaño."],
        "Fuente: IAEST, estudio ampliado de la Encuesta sobre el uso de TIC y del comercio electrónico en las empresas.",
        "Barras horizontales con el porcentaje de empresas con sistemas internos de seguridad en 2016, 2017 y 2018 por tamaño.",
    )
    x = PAD
    x = c.swatch(x, c.top + 4, "f1", "10 o más asalariados")
    c.swatch(x, c.top + 4, "f2", "Menos de 10 asalariados")
    grouped_bars(c, [("", rows)], (("f1", ""), ("f2", "")), 190, c.top + 18, 100, pct)
    c.save()


def grouped_bars(c, groups, labels, label_w, y, max_v, value_fmt):
    x0 = PAD + label_w
    scale = (W - PAD - 56 - x0) / max_v
    for group, rows in groups:
        if group:
            c.text(PAD, y + 10, group.upper(), "brand")
            y += 22
        top_group = y
        for name, a, b in rows:
            c.text(PAD, y + 17, name, "lb")
            for k, (v, cls) in enumerate(((a, labels[0][0]), (b, labels[1][0]))):
                by = y + 4 + k * 12
                c.bar(x0, by, v * scale, 10, cls)
                c.text(x0 + v * scale + 8, by + 9, value_fmt(v), "v" if k == 0 else "vs")
            y += 34
        c.vline(x0, top_group, y - 6, "base")
        y += 8
    return y


def chart_medidas():
    rows = [(n, big, small) for n, big, small in MEDIDAS_2019]
    c = Chart(
        "11-empresas-medidas-2019", 190 + len(rows) * 34,
        "Medidas de seguridad TIC en las empresas de Aragón, 2019",
        ["Porcentaje sobre las empresas que usan alguna medida: el 89,7% de las de 10 o más",
         "asalariados y el 49,2% de las de menos de 10. Primer trimestre de 2019."],
        "Fuente: IAEST, estudio ampliado de la Encuesta sobre el uso de TIC y del comercio electrónico en las empresas.",
        "Barras horizontales con el uso de cada medida de seguridad TIC por tamaño de empresa en Aragón en 2019.",
    )
    x = PAD
    x = c.swatch(x, c.top + 4, "f1", "10 o más asalariados")
    c.swatch(x, c.top + 4, "f2", "Menos de 10 asalariados")
    grouped_bars(c, [("", rows)], (("f1", ""), ("f2", "")), 232, c.top + 18, 100, pct)
    c.save()


def chart_cesa():
    n = sum(len(r) for _, r in CESA)
    c = Chart(
        "12-empresas-cesa-2022", 176 + n * 34 + len(CESA) * 30,
        "Ciberseguridad en las empresas: Aragón frente a España, 2022",
        ["Porcentaje de empresas. Aragón queda por debajo de la media en medidas y formación,",
         "y también en empresas afectadas por cibersucesos, salvo en servicios."],
        "Fuente: Consejo Económico y Social de Aragón (CESA), estudio sobre digitalización, datos de 2022.",
        "Barras horizontales que comparan Aragón y España en medidas, formación y cibersucesos en 2022.",
    )
    x = PAD
    x = c.swatch(x, c.top + 4, "f1", "Aragón")
    c.swatch(x, c.top + 4, "fc", "España")
    grouped_bars(c, CESA, (("f1", ""), ("fc", "")), 210, c.top + 18, 60, pct)
    c.save()


def box(c, x, y, w, h):
    c.add(f'<rect x="{x + 0.5:.1f}" y="{y + 0.5:.1f}" width="{w - 1:.1f}" height="{h - 1:.1f}" rx="10" class="box"/>')


def chart_estrategia():
    c = Chart(
        "13-estrategia-ciberseguridad", 484,
        "Estrategia de Ciberseguridad de Aragón",
        ["Misión, líneas estratégicas y centro que la ejecuta."],
        "Fuente: Gobierno de Aragón, Estrategia en materia de Ciberseguridad de la Comunidad Autónoma de Aragón.",
        "Esquema de la Estrategia de Ciberseguridad de Aragón: misión, tres líneas estratégicas y el Centro de Ciberseguridad de Aragón.",
    )
    inner = W - 2 * PAD
    y = c.top + 6
    box(c, PAD, y, inner, 78)
    c.dot(PAD + 20, y + 22, "f1", 4)
    c.text(PAD + 32, y + 26, "Misión", "h")
    c.text(PAD + 20, y + 48, "Salvaguardar los servicios digitales que se ofrecen a la ciudadanía con un entorno seguro", "lb")
    c.text(PAD + 20, y + 64, "que proteja la integridad, la confidencialidad y la disponibilidad de los datos.", "lb")
    y1 = y + 78
    gap = 16
    bw = (inner - 2 * gap) / 3
    y2 = y1 + 40
    for i, name in enumerate(("seguro", "vigilante", "resiliente")):
        x = PAD + i * (bw + gap)
        c.vline(x + bw / 2, y1, y2, "base")
        box(c, x, y2, bw, 58)
        c.text(x + 18, y2 + 24, f"Línea {i + 1}", "vs")
        c.text(x + 18, y2 + 42, f"Sector público {name}", "h")
    y3 = y2 + 58
    y4 = y3 + 40
    c.vline(W / 2, y3, y4, "base")
    box(c, PAD, y4, inner, 124)
    c.dot(PAD + 20, y4 + 22, "f1", 4)
    c.text(PAD + 32, y4 + 26, "Centro de Ciberseguridad de Aragón (CCA)", "h")
    c.text(PAD + 20, y4 + 46, "Centraliza, coordina y ejecuta la estrategia. Doctrina de seguridad de AST.", "lb")
    for i, name in enumerate(("Excelencia en ciberseguridad", "Operaciones de seguridad", "Respuesta a ciberincidentes")):
        x = PAD + 20 + i * (inner - 40) / 3
        c.hline(x, x + (inner - 40) / 3 - 16, y4 + 70, "grid")
        c.text(x, y4 + 92, name, "lbb")
        c.text(x, y4 + 108, "Ámbito de actuación", "vs")
    c.save()


def main():
    OUT.mkdir(exist_ok=True)
    chart_aragon()
    chart_provincias()
    chart_respuesta()
    chart_municipios()
    chart_semestre()
    chart_incibe()
    chart_ast()
    chart_problemas()
    chart_herramientas()
    chart_sistemas()
    chart_medidas()
    chart_cesa()
    chart_estrategia()


if __name__ == "__main__":
    main()
