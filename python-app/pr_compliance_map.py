"""
Ruta de Cumplimiento 101 - Recorrido por las agencias de Puerto Rico
====================================================================
Mapa interactivo de Puerto Rico. Cada edificio es una agencia de gobierno
simulada; haga clic en una para entrar a su Departamento de Aprendizaje
(lecciones + preguntas de repaso + insignia). Visite las ocho para obtener
el certificado.

Cómo ejecutarlo:
    pip install pygame
    python pr_compliance_map.py

Controles:
    Ratón ............ señalar y hacer clic en edificios y botones
    1-8 .............. abrir una agencia desde el mapa
    Enter / Derecha .. siguiente paso     Izquierda ..... paso anterior
    1-4 .............. contestar una pregunta de repaso
    H ................ ver las instrucciones (Cómo empezar)
    Esc .............. regresar (departamento -> mapa -> portada -> salir)

El contenido del curso está en agencies.py. El progreso se guarda en
progress.json, junto a este archivo.
"""

import json
import math
import os
import random
import sys

import pygame

from agencies import AGENCIES, COURSE

# ─────────────────────────────── settings ────────────────────────────────
W, H = 1280, 760
FPS = 60
HEADER_H = 84
FOOTER_H = 38
HERE = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(HERE, "progress.json")

# Palette
INK = (24, 35, 52)
MUTED = (98, 110, 128)
WHITE = (255, 255, 255)
PAPER = (246, 243, 235)
NAVY = (14, 34, 66)
NAVY_2 = (26, 54, 98)
OCEAN_TOP = (36, 118, 176)
OCEAN_BOTTOM = (14, 62, 116)
SHALLOW = (110, 206, 214)
SAND = (238, 222, 172)
LAND = (122, 178, 92)
LAND_DARK = (88, 146, 72)
FOREST = (54, 112, 62)
ROAD = (244, 238, 220)
ROAD_EDGE = (150, 140, 118)
GOOD = (30, 150, 92)
GOOD_BG = (226, 246, 234)
BAD = (204, 62, 62)
BAD_BG = (252, 232, 230)
GOLD = (238, 180, 44)
GOLD_DARK = (176, 122, 18)
PR_RED = (230, 40, 56)
PR_BLUE = (20, 82, 196)

# ──────────────────────────── geography data ─────────────────────────────
# Coastline of Puerto Rico (lon, lat), clockwise from Punta Borinquen (NW).
COAST = [
    # Costa norte
    (-67.16, 18.50), (-67.13, 18.515), (-67.08, 18.51), (-67.02, 18.50),
    (-66.94, 18.485), (-66.85, 18.49), (-66.79, 18.49), (-66.72, 18.48),
    (-66.63, 18.49), (-66.55, 18.49), (-66.48, 18.49), (-66.39, 18.49),
    (-66.31, 18.48), (-66.25, 18.48), (-66.19, 18.47), (-66.15, 18.46),
    (-66.12, 18.45), (-66.11, 18.47), (-66.06, 18.46), (-65.99, 18.45),
    (-65.93, 18.44), (-65.87, 18.43), (-65.80, 18.40), (-65.72, 18.39),
    (-65.66, 18.385), (-65.62, 18.37),
    # Costa este
    (-65.62, 18.33), (-65.64, 18.27), (-65.63, 18.23), (-65.68, 18.21),
    (-65.72, 18.17), (-65.75, 18.13), (-65.78, 18.09), (-65.82, 18.04),
    (-65.85, 18.01), (-65.88, 17.99),
    # Costa sur
    (-65.95, 17.98), (-66.01, 17.97), (-66.07, 17.96), (-66.13, 17.94),
    (-66.18, 17.93), (-66.23, 17.935), (-66.29, 17.94), (-66.36, 17.95),
    (-66.43, 17.96), (-66.50, 17.97), (-66.57, 17.97), (-66.62, 17.975),
    (-66.68, 17.98), (-66.74, 17.985), (-66.79, 17.99), (-66.85, 17.97),
    (-66.91, 17.95), (-66.97, 17.955), (-67.04, 17.96), (-67.11, 17.95),
    (-67.19, 17.93),
    # Costa oeste
    (-67.21, 17.97), (-67.20, 18.02), (-67.18, 18.07), (-67.20, 18.12),
    (-67.18, 18.17), (-67.16, 18.21), (-67.19, 18.27), (-67.23, 18.32),
    (-67.27, 18.36), (-67.24, 18.38), (-67.20, 18.39), (-67.17, 18.43),
    (-67.15, 18.47),
]
VIEQUES = [(-65.58, 18.12), (-65.52, 18.15), (-65.45, 18.155), (-65.37, 18.15), (-65.30, 18.135),
           (-65.26, 18.11), (-65.30, 18.09), (-65.40, 18.085), (-65.48, 18.09), (-65.55, 18.08)]
CULEBRA = [(-65.34, 18.33), (-65.29, 18.345), (-65.25, 18.345), (-65.23, 18.31), (-65.27, 18.29),
           (-65.31, 18.29)]
CAJA_DE_MUERTOS = [(-66.53, 17.90), (-66.51, 17.905), (-66.505, 17.89), (-66.52, 17.885)]
MONA = [(-67.94, 18.11), (-67.90, 18.12), (-67.86, 18.11), (-67.84, 18.08), (-67.87, 18.06),
        (-67.92, 18.065), (-67.95, 18.09)]

# Rivers (from the mountains to the sea) and lakes.
RIVERS = [
    [(-66.62, 18.17), (-66.66, 18.24), (-66.67, 18.31), (-66.69, 18.38), (-66.70, 18.48)],  # Grande de Arecibo
    [(-66.00, 18.14), (-65.98, 18.22), (-65.96, 18.30), (-65.93, 18.37), (-65.88, 18.43)],  # Grande de Loíza
    [(-66.88, 18.19), (-66.98, 18.23), (-67.08, 18.26), (-67.18, 18.28)],                  # Grande de Añasco
    [(-66.18, 18.11), (-66.22, 18.22), (-66.23, 18.33), (-66.25, 18.48)],                  # La Plata
    [(-66.47, 18.20), (-66.50, 18.30), (-66.52, 18.40), (-66.55, 18.49)],                  # Manatí
]
LAKES = [(-66.67, 18.33, 7), (-66.64, 18.27, 6), (-66.10, 18.07, 6), (-66.23, 18.33, 6),
         (-66.92, 18.40, 6), (-66.02, 18.30, 5)]

# Coastal ring road and the San Juan - Ponce expressway (PR-52).
RING_ROAD = [
    (-66.09, 18.43), (-66.16, 18.41), (-66.39, 18.45), (-66.72, 18.44),
    (-66.87, 18.46), (-67.12, 18.42), (-67.15, 18.33), (-67.12, 18.20),
    (-67.07, 18.08), (-66.85, 18.04), (-66.61, 18.03), (-66.40, 17.99),
    (-66.25, 17.99), (-66.11, 17.99), (-65.89, 18.05), (-65.84, 18.15),
    (-65.67, 18.31), (-65.83, 18.39), (-65.96, 18.41),
]
EXPRESSWAY = [(-66.09, 18.43), (-66.04, 18.23), (-66.16, 18.11), (-66.25, 17.99)]
# (name, (lon, lat), label side)
TOWNS = [
    ("Carolina", (-65.96, 18.40), "r"), ("Bayamón", (-66.20, 18.39), "l"),
    ("Dorado", (-66.27, 18.46), "r"), ("Manatí", (-66.49, 18.43), "r"),
    ("Isabela", (-67.02, 18.48), "r"),
    ("Lares", (-66.88, 18.30), "r"), ("Utuado", (-66.70, 18.27), "r"),
    ("Jayuya", (-66.59, 18.22), "r"), ("Adjuntas", (-66.72, 18.16), "l"),
    ("Barranquitas", (-66.31, 18.19), "r"), ("Cayey", (-66.16, 18.11), "r"),
    ("Coamo", (-66.36, 18.08), "r"), ("San Germán", (-67.05, 18.065), "r"),
    ("Cabo Rojo", (-67.15, 18.00), "r"), ("Yauco", (-66.85, 18.04), "r"),
    ("Salinas", (-66.29, 17.98), "r"),
    ("Río Grande", (-65.83, 18.37), "r"), ("Fajardo", (-65.65, 18.33), "l"),
    ("Vieques", (-65.42, 18.12), "r"), ("Culebra", (-65.29, 18.32), "r"),
]
LANDMARKS = [
    ("Cordillera Central", (-66.80, 18.13)),
    ("Cerro de Punta", (-66.59, 18.165)),
    ("El Yunque", (-65.80, 18.31)),
    ("Bosque Seco de Guánica", (-66.88, 17.985)),
    ("Caja de Muertos", (-66.52, 17.875)),
]

LON_MIN, LON_MAX = -67.34, -65.16
LAT_MIN, LAT_MAX = 17.86, 18.56
_K = math.cos(math.radians(18.2))
_MAP_TOP, _MAP_BOT = HEADER_H + 10, H - FOOTER_H - 10
_S = min((W - 80) / ((LON_MAX - LON_MIN) * _K), (_MAP_BOT - _MAP_TOP) / (LAT_MAX - LAT_MIN))
_OX = (W - (LON_MAX - LON_MIN) * _K * _S) / 2
_OY = _MAP_TOP + ((_MAP_BOT - _MAP_TOP) - (LAT_MAX - LAT_MIN) * _S) / 2


def proj(lon, lat):
    """Longitude/latitude -> screen pixels."""
    return (_OX + (lon - LON_MIN) * _K * _S, _OY + (LAT_MAX - lat) * _S)


# ─────────────────────────────── geometry ────────────────────────────────
def chaikin(pts, iters=3, closed=True):
    for _ in range(iters):
        out = [] if closed else [pts[0]]
        n = len(pts)
        rng = range(n) if closed else range(n - 1)
        for i in rng:
            p, q = pts[i], pts[(i + 1) % n]
            out.append((0.75 * p[0] + 0.25 * q[0], 0.75 * p[1] + 0.25 * q[1]))
            out.append((0.25 * p[0] + 0.75 * q[0], 0.25 * p[1] + 0.75 * q[1]))
        if not closed:
            out.append(pts[-1])
        pts = out
    return pts


def poly_area(pts):
    return 0.5 * sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1]
                     for i in range(len(pts)))


def offset_polygon(pts, d):
    """Move every vertex d pixels inward (negative d = outward)."""
    def shifted(sign):
        out = []
        n = len(pts)
        for i in range(n):
            (ax, ay), (bx, by) = pts[i - 1], pts[(i + 1) % n]
            tx, ty = bx - ax, by - ay
            ln = math.hypot(tx, ty) or 1
            nx, ny = -ty / ln * sign, tx / ln * sign
            out.append((pts[i][0] + nx * d, pts[i][1] + ny * d))
        return out
    a = shifted(1)
    inward_is_a = abs(poly_area(a)) < abs(poly_area(pts))
    if d < 0:
        inward_is_a = not inward_is_a
    return a if inward_is_a else shifted(-1)


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(lerp(c1[i], c2[i], t)) for i in range(3))


def ease_out(t):
    return 1 - (1 - t) ** 3


# ───────────────────────────── text helpers ──────────────────────────────
_FONT_CACHE = {}
_FONT_NAMES = "segoeui,inter,helveticaneue,helvetica,arial,dejavusans,freesans"


def font(size, bold=False, italic=False):
    key = (size, bold, italic)
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = pygame.font.SysFont(_FONT_NAMES, size, bold=bold, italic=italic)
    return _FONT_CACHE[key]


def draw_text(surf, text, f, color, pos, anchor="topleft", alpha=255):
    img = f.render(text, True, color)
    if alpha < 255:
        img.set_alpha(alpha)
    rect = img.get_rect(**{anchor: (int(pos[0]), int(pos[1]))})
    surf.blit(img, rect)
    return rect


def wrap(text, f, width):
    lines = []
    for para in text.split("\n"):
        words, line = para.split(" "), ""
        for w in words:
            trial = (line + " " + w).strip()
            if f.size(trial)[0] <= width or not line:
                line = trial
            else:
                lines.append(line)
                line = w
        lines.append(line)
    return lines


def draw_paragraph(surf, text, f, color, x, y, width, gap=6, anchor_x="left"):
    for line in wrap(text, f, width):
        if anchor_x == "center":
            draw_text(surf, line, f, color, (x + width / 2, y), "midtop")
        else:
            draw_text(surf, line, f, color, (x, y))
        y += f.get_linesize() + gap
    return y


def paragraph_height(text, f, width, gap=6):
    return len(wrap(text, f, width)) * (f.get_linesize() + gap)


def shadow_card(surf, rect, color=WHITE, radius=16, shadow=40, border=None):
    rect = pygame.Rect(rect)
    sh = pygame.Surface((rect.w + 24, rect.h + 24), pygame.SRCALPHA)
    for i in range(6):
        pygame.draw.rect(sh, (0, 0, 0, shadow // (i + 2)), pygame.Rect(12 - i * 2, 14 - i * 2 + 4,
                         rect.w + i * 4, rect.h + i * 4), border_radius=radius + i * 2)
    surf.blit(sh, (rect.x - 12, rect.y - 12))
    pygame.draw.rect(surf, color, rect, border_radius=radius)
    if border:
        pygame.draw.rect(surf, border, rect, 2, border_radius=radius)


# ──────────────────────────────── icons ──────────────────────────────────
def draw_building(surf, cx, cy, s, color, light=WHITE):
    """A small government building (pediment + columns) centered at cx, cy."""
    w = 30 * s
    base_y = cy + 11 * s
    # steps
    pygame.draw.rect(surf, color, (cx - w / 2 - 3 * s, base_y, w + 6 * s, 4 * s))
    pygame.draw.rect(surf, color, (cx - w / 2, base_y - 3 * s, w, 3 * s))
    # columns
    for i in range(4):
        x = cx - w / 2 + 3 * s + i * (w - 6 * s) / 3
        pygame.draw.rect(surf, color, (x - 2 * s, cy - 6 * s, 4 * s, 15 * s))
    # entablature + pediment
    pygame.draw.rect(surf, color, (cx - w / 2 - 1 * s, cy - 9 * s, w + 2 * s, 3.5 * s))
    pygame.draw.polygon(surf, color, [(cx - w / 2 - 3 * s, cy - 9 * s), (cx + w / 2 + 3 * s, cy - 9 * s),
                                      (cx, cy - 19 * s)])
    pygame.draw.circle(surf, light, (int(cx), int(cy - 12.5 * s)), max(1, int(2 * s)))


def draw_check(surf, cx, cy, r, color=GOOD):
    pygame.draw.circle(surf, WHITE, (int(cx), int(cy)), int(r + 2))
    pygame.draw.circle(surf, color, (int(cx), int(cy)), int(r))
    pts = [(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.35)]
    pygame.draw.lines(surf, WHITE, False, pts, max(2, int(r * 0.28)))


def draw_cross(surf, cx, cy, r, color=WHITE):
    w = max(2, int(r * 0.3))
    pygame.draw.line(surf, color, (cx - r * 0.4, cy - r * 0.4), (cx + r * 0.4, cy + r * 0.4), w)
    pygame.draw.line(surf, color, (cx - r * 0.4, cy + r * 0.4), (cx + r * 0.4, cy - r * 0.4), w)


def star_points(cx, cy, r_out, r_in, n=5, rot=-math.pi / 2):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = rot + i * math.pi / n
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return pts


def draw_medal(surf, cx, cy, r, color, earned=True):
    if earned:
        rib_l, rib_r = mix(color, (0, 0, 0), 0.15), mix(color, WHITE, 0.15)
    else:
        rib_l = rib_r = (200, 200, 200)
    pygame.draw.polygon(surf, rib_l, [(cx - r * 0.7, cy - r * 0.2), (cx - r * 0.15, cy), (cx - r * 0.5, cy + r * 1.7),
                                      (cx - r * 0.75, cy + r * 1.35), (cx - r * 1.0, cy + r * 1.5)])
    pygame.draw.polygon(surf, rib_r, [(cx + r * 0.7, cy - r * 0.2), (cx + r * 0.15, cy), (cx + r * 0.5, cy + r * 1.7),
                                      (cx + r * 0.75, cy + r * 1.35), (cx + r * 1.0, cy + r * 1.5)])
    outer = GOLD if earned else (190, 190, 190)
    inner = GOLD_DARK if earned else (160, 160, 160)
    pygame.draw.circle(surf, outer, (int(cx), int(cy)), int(r))
    pygame.draw.circle(surf, inner, (int(cx), int(cy)), int(r * 0.8), max(2, int(r * 0.08)))
    pygame.draw.polygon(surf, WHITE if earned else (230, 230, 230), star_points(cx, cy, r * 0.55, r * 0.23))


def draw_pin(surf, cx, cy, s, color):
    pygame.draw.circle(surf, color, (int(cx), int(cy - 6 * s)), int(6 * s))
    pygame.draw.polygon(surf, color, [(cx - 5 * s, cy - 4 * s), (cx + 5 * s, cy - 4 * s), (cx, cy + 4 * s)])
    pygame.draw.circle(surf, WHITE, (int(cx), int(cy - 6 * s)), int(2.4 * s))


def draw_pr_flag(surf, x, y, w):
    """Small decorative flag of Puerto Rico."""
    h = w * 2 / 3
    stripe = h / 5
    for i in range(5):
        pygame.draw.rect(surf, PR_RED if i % 2 == 0 else WHITE, (x, y + i * stripe, w, math.ceil(stripe)))
    pygame.draw.polygon(surf, PR_BLUE, [(x, y), (x, y + h), (x + w * 0.45, y + h / 2)])
    pygame.draw.polygon(surf, WHITE, star_points(x + w * 0.15, y + h / 2, h * 0.14, h * 0.055))


def draw_compass(surf, cx, cy, r):
    pygame.draw.circle(surf, (255, 255, 255), (cx, cy), r, 2)
    for a, col in ((0, WHITE), (math.pi / 2, (200, 220, 240)), (math.pi, (200, 220, 240)), (3 * math.pi / 2, (200, 220, 240))):
        tip = (cx + math.sin(a) * r * 0.9, cy - math.cos(a) * r * 0.9)
        l = (cx + math.sin(a - math.pi / 2) * r * 0.18, cy - math.cos(a - math.pi / 2) * r * 0.18)
        rr = (cx + math.sin(a + math.pi / 2) * r * 0.18, cy - math.cos(a + math.pi / 2) * r * 0.18)
        pygame.draw.polygon(surf, col, [tip, l, rr])
    draw_text(surf, "N", font(14, True), WHITE, (cx, cy - r - 4), "midbottom")


# ─────────────────────────────── buttons ─────────────────────────────────
class Button:
    def __init__(self, rect, label, color=NAVY, text_color=WHITE, outline=False, small=False):
        self.rect = pygame.Rect(rect)
        self.label, self.color, self.text_color = label, color, text_color
        self.outline, self.small = outline, small

    def hovered(self, mouse):
        return self.rect.collidepoint(mouse)

    def draw(self, surf, mouse):
        hov = self.hovered(mouse)
        r = self.rect.move(0, -1 if hov else 0)
        if self.outline:
            pygame.draw.rect(surf, mix(self.color, WHITE, 0.88) if hov else WHITE, r, border_radius=10)
            pygame.draw.rect(surf, self.color, r, 2, border_radius=10)
            tc = self.color
        else:
            pygame.draw.rect(surf, mix(self.color, (0, 0, 0), 0.35), r.move(0, 3), border_radius=10)
            pygame.draw.rect(surf, mix(self.color, WHITE, 0.14) if hov else self.color, r, border_radius=10)
            tc = self.text_color
        draw_text(surf, self.label, font(15 if self.small else 18, True), tc, r.center, "center")


# ─────────────────────────────── progress ────────────────────────────────
def load_progress():
    try:
        with open(PROGRESS_FILE, encoding="utf-8") as fh:
            data = json.load(fh)
            data.setdefault("completed", {})
            return data
    except (OSError, ValueError):
        return {"completed": {}}


def save_progress(progress):
    try:
        with open(PROGRESS_FILE, "w", encoding="utf-8") as fh:
            json.dump(progress, fh, indent=2)
    except OSError:
        pass  # read-only location: keep playing without saving


def total_points(progress):
    return sum(v.get("points", 0) for v in progress["completed"].values())


def level_for(points):
    title = COURSE["levels"][0][1]
    for threshold, name in COURSE["levels"]:
        if points >= threshold:
            title = name
    return title


MAX_POINTS = len(AGENCIES) * (COURSE["points_lessons"] + 2 * COURSE["points_per_correct"])


# ─────────────────────────────── map art ─────────────────────────────────
class MapArt:
    """Pre-renders the static island map once; animates waves and a boat."""

    def __init__(self):
        rnd = random.Random(787)  # fixed seed: the map looks the same each run
        self.coast = chaikin([proj(*p) for p in COAST], 3)
        self.islets = [chaikin([proj(*p) for p in pts], 3) for pts in (VIEQUES, CULEBRA, CAJA_DE_MUERTOS)]
        polys = [self.coast] + self.islets

        s = pygame.Surface((W, H))
        # Ocean gradient
        for y in range(H):
            pygame.draw.line(s, mix(OCEAN_TOP, OCEAN_BOTTOM, y / H), (0, y), (W, y))

        # Shallow-water halo
        halo = pygame.Surface((W, H), pygame.SRCALPHA)
        for d, a in ((-22, 45), (-12, 80), (-5, 130)):
            for p in polys:
                pygame.draw.polygon(halo, (*SHALLOW, a), offset_polygon(p, d))
        s.blit(halo, (0, 0))

        # Beaches
        for p in polys:
            pygame.draw.polygon(s, SAND, p)

        # Land mask (slightly inside the beach line)
        mask_surf = pygame.Surface((W, H), pygame.SRCALPHA)
        for p in polys:
            pygame.draw.polygon(mask_surf, (255, 255, 255, 255), offset_polygon(p, 3))
        self.land_mask = pygame.mask.from_surface(mask_surf)

        # Terrain: green lowlands, drier south coast, Cordillera Central,
        # Sierra de Cayey and the Sierra de Luquillo (El Yunque)
        terrain = pygame.Surface((W, H), pygame.SRCALPHA)
        terrain.fill((*LAND, 255))
        for _ in range(140):
            x, y = rnd.randint(0, W), rnd.randint(HEADER_H, H)
            pygame.draw.circle(terrain, (*mix(LAND, (170, 200, 110), rnd.random() * 0.5), 255), (x, y), rnd.randint(8, 26))
        dry = (178, 186, 112)
        for i in range(34):
            lon = -67.18 + i * 0.04
            x, y = proj(lon, 17.95)
            pygame.draw.ellipse(terrain, (*mix(dry, LAND, rnd.random() * 0.35), 255), (x - 34, y - 26, 68, 46))
        ridges = [(-66.98 + i * 0.065, 18.165 + 0.012 * math.sin(i * 1.3)) for i in range(12)]
        ridges += [(-66.22 + i * 0.07, 18.10 - i * 0.01) for i in range(4)]
        for (lon, lat) in ridges:
            x, y = proj(lon, lat)
            pygame.draw.ellipse(terrain, (*LAND_DARK, 255), (x - 44, y - 26, 88, 52))
        for (lon, lat) in ridges:
            x, y = proj(lon, lat)
            pygame.draw.ellipse(terrain, (*FOREST, 255), (x - 26, y - 13, 52, 26))
        yx, yy = proj(-65.80, 18.29)
        pygame.draw.ellipse(terrain, (*LAND_DARK, 255), (yx - 54, yy - 32, 108, 64))
        pygame.draw.ellipse(terrain, (*FOREST, 255), (yx - 32, yy - 18, 64, 36))
        # Trees
        for _ in range(900):
            x, y = rnd.randint(40, W - 40), rnd.randint(HEADER_H, H - FOOTER_H)
            if self.land_mask.get_at((x, y)):
                c = mix(FOREST, LAND_DARK, rnd.random())
                pygame.draw.circle(terrain, (*c, 255), (x, y), rnd.randint(2, 4))
        terrain.blit(mask_surf, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        s.blit(terrain, (0, 0))

        # Rivers and lakes
        water = (70, 150, 210)
        for river in RIVERS:
            path = chaikin([proj(*p) for p in river], 3, closed=False)
            pygame.draw.lines(s, water, False, path, 2)
        for lon, lat, r in LAKES:
            x, y = proj(lon, lat)
            pygame.draw.ellipse(s, water, (x - r * 1.4, y - r, r * 2.8, r * 2))

        # Mountain peak marks
        for (lon, lat) in ridges[::2]:
            x, y = proj(lon, lat)
            pygame.draw.lines(s, (40, 86, 48), False, [(x - 10, y + 5), (x, y - 7), (x + 10, y + 5)], 2)

        # Roads
        ring = chaikin([proj(*p) for p in RING_ROAD], 3, closed=True)
        expr = chaikin([proj(*p) for p in EXPRESSWAY], 3, closed=False)
        for path, closed in ((ring, True), (expr, False)):
            pygame.draw.lines(s, ROAD_EDGE, closed, path, 7)
            pygame.draw.lines(s, ROAD, closed, path, 4)
            self._dashes(s, path + ([path[0]] if closed else []), (226, 176, 52))

        # Landmarks, then towns
        for name, ll in LANDMARKS:
            draw_text(s, name, font(13, True, True), (30, 70, 40), proj(*ll), "center")
        for name, ll, side in TOWNS:
            x, y = proj(*ll)
            pygame.draw.circle(s, WHITE, (int(x), int(y)), 4)
            pygame.draw.circle(s, INK, (int(x), int(y)), 4, 1)
            if side == "l":
                draw_text(s, name, font(12, italic=True), (34, 52, 40), (x - 7, y), "midright")
            else:
                draw_text(s, name, font(12, italic=True), (34, 52, 40), (x + 7, y), "midleft")

        # Ocean labels and compass
        draw_text(s, "Océano Atlántico", font(24, italic=True), (190, 222, 245), proj(-66.4, 18.545), "center")
        draw_text(s, "Mar Caribe", font(24, italic=True), (170, 205, 235), proj(-65.85, 17.89), "center")
        draw_compass(s, W - 70, H - FOOTER_H - 70, 26)

        # Inset: Isla de Mona, which lies west of the main island
        box = pygame.Rect(20, H - FOOTER_H - 132, 170, 118)
        pygame.draw.rect(s, mix(OCEAN_BOTTOM, OCEAN_TOP, 0.4), box, border_radius=8)
        pygame.draw.rect(s, (170, 205, 235), box, 1, border_radius=8)
        mx, my = proj(-67.89, 18.09)
        mona = chaikin([(x - mx + box.centerx, y - my + box.centery + 4) for x, y in (proj(*p) for p in MONA)], 3)
        pygame.draw.polygon(s, SHALLOW, offset_polygon(mona, -5))
        pygame.draw.polygon(s, SAND, mona)
        pygame.draw.polygon(s, (150, 176, 96), offset_polygon(mona, 3))
        draw_text(s, "Isla de Mona", font(13, True, True), WHITE, (box.centerx, box.y + 8), "midtop")
        draw_text(s, "← al oeste", font(11, italic=True), (190, 214, 236), (box.centerx, box.bottom - 6), "midbottom")

        self.surface = s
        # Wave sprites (only in open water)
        self.waves = []
        while len(self.waves) < 70:
            x, y = rnd.randint(20, W - 40), rnd.randint(HEADER_H + 10, H - FOOTER_H - 10)
            near_land = any(self.land_mask.get_at((max(0, min(W - 1, x + dx)), max(0, min(H - 1, y + dy))))
                            for dx in (-30, 0, 30) for dy in (-26, 0, 26))
            if not near_land and not pygame.Rect(0, H - FOOTER_H - 150, 210, 150).collidepoint(x, y):
                self.waves.append((x, y, rnd.random() * math.tau))

    @staticmethod
    def _dashes(surf, path, color, dash=7, gap=9):
        carry = 0.0
        on = True
        for (ax, ay), (bx, by) in zip(path, path[1:]):
            seg = math.hypot(bx - ax, by - ay)
            pos = 0.0
            while pos < seg:
                step = min((dash if on else gap) - carry, seg - pos)
                if on:
                    t0, t1 = pos / seg, (pos + step) / seg
                    pygame.draw.line(surf, color, (lerp(ax, bx, t0), lerp(ay, by, t0)),
                                     (lerp(ax, bx, t1), lerp(ay, by, t1)), 1)
                pos += step
                carry += step
                if carry >= (dash if on else gap):
                    carry, on = 0.0, not on

    def draw(self, surf, t):
        surf.blit(self.surface, (0, 0))
        for (x, y, ph) in self.waves:
            k = 0.5 + 0.5 * math.sin(t * 1.3 + ph)
            col = mix(mix(OCEAN_TOP, OCEAN_BOTTOM, y / H), WHITE, 0.15 + 0.35 * k)
            dx = math.sin(t * 0.6 + ph) * 6
            pygame.draw.arc(surf, col, (x + dx, y, 14, 8), 0.2, math.pi - 0.2, 2)
            pygame.draw.arc(surf, col, (x + dx + 12, y, 14, 8), 0.2, math.pi - 0.2, 2)
        # A sailboat crossing the Atlantic side
        bx = (t * 22) % (W + 200) - 100
        by = proj(-66.4, 18.53)[1] + 18 + math.sin(t * 2) * 2
        pygame.draw.polygon(surf, (120, 70, 40), [(bx - 16, by), (bx + 16, by), (bx + 10, by + 7), (bx - 10, by + 7)])
        pygame.draw.line(surf, (90, 60, 40), (bx, by), (bx, by - 26), 2)
        pygame.draw.polygon(surf, WHITE, [(bx + 2, by - 25), (bx + 2, by - 3), (bx + 16, by - 3)])
        pygame.draw.polygon(surf, (240, 236, 226), [(bx - 2, by - 22), (bx - 2, by - 3), (bx - 13, by - 3)])


# ──────────────────────────────── scenes ─────────────────────────────────
class Scene:
    def __init__(self, app):
        self.app = app

    def handle(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, surf):
        pass


class TitleScene(Scene):
    def __init__(self, app):
        super().__init__(app)
        self.card = pygame.Rect(0, 0, 640, 430)
        self.card.center = (W // 2, H // 2 + 10)
        self.start = Button((0, 0, 260, 54), "Comenzar", PR_RED)
        self.start.rect.midbottom = (self.card.centerx, self.card.bottom - 34)

    def handle(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.start.hovered(event.pos):
            self.app.go(HowToScene(self.app))
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
                self.app.go(HowToScene(self.app))
            elif event.key == pygame.K_ESCAPE:
                self.app.running = False

    def draw(self, surf):
        self.app.art.draw(surf, self.app.t)
        veil = pygame.Surface((W, H), pygame.SRCALPHA)
        veil.fill((8, 20, 40, 150))
        surf.blit(veil, (0, 0))
        mouse = pygame.mouse.get_pos()
        c = self.card
        shadow_card(surf, c, PAPER, 22, 70)
        draw_pr_flag(surf, c.centerx - 36, c.y + 30, 72)
        draw_text(surf, COURSE["title"], font(40, True), NAVY, (c.centerx, c.y + 92), "midtop")
        draw_text(surf, COURSE["subtitle"], font(24, True), PR_RED, (c.centerx, c.y + 142), "midtop")
        draw_text(surf, COURSE["tagline"], font(17, italic=True), MUTED, (c.centerx, c.y + 178), "midtop")
        draw_paragraph(surf, COURSE["intro"], font(17), INK, c.x + 60, c.y + 218, c.w - 120, 5, "center")
        self.start.draw(surf, mouse)
        self.app.want_hand = self.start.hovered(mouse)


class HowToScene(Scene):
    """'Cómo empezar': step-by-step instructions and controls."""

    def __init__(self, app):
        super().__init__(app)
        self.card = pygame.Rect(0, 0, 1080, 620)
        self.card.center = (W // 2, H // 2)
        self.go_btn = Button((0, 0, 280, 54), "¡Vamos al mapa!  →", PR_RED)
        self.go_btn.rect.midbottom = (self.card.centerx, self.card.bottom - 26)

    def handle(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.go_btn.hovered(event.pos):
            self.app.go(MapScene(self.app))
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER, pygame.K_h):
                self.app.go(MapScene(self.app))
            elif event.key == pygame.K_ESCAPE:
                self.app.go(TitleScene(self.app))

    def draw(self, surf):
        self.app.art.draw(surf, self.app.t)
        veil = pygame.Surface((W, H), pygame.SRCALPHA)
        veil.fill((8, 20, 40, 170))
        surf.blit(veil, (0, 0))
        c = self.card
        shadow_card(surf, c, PAPER, 22, 70)
        draw_text(surf, "Cómo empezar", font(34, True), NAVY, (c.x + 48, c.y + 30))
        draw_text(surf, "Siga estos pasos para completar su recorrido por las agencias.", font(16, italic=True),
                  MUTED, (c.x + 48, c.y + 76))

        # Steps
        y = c.y + 120
        col_w = 600
        for n, (title, text) in enumerate(COURSE["how_to"], start=1):
            pygame.draw.circle(surf, PR_RED, (c.x + 66, y + 16), 17)
            draw_text(surf, str(n), font(17, True), WHITE, (c.x + 66, y + 16), "center")
            draw_text(surf, title, font(18, True), INK, (c.x + 96, y + 2))
            yy = draw_paragraph(surf, text, font(15), INK, c.x + 96, y + 26, col_w - 60, 2)
            y = yy + 12

        # Controls
        kx = c.x + 700
        panel = pygame.Rect(kx - 24, c.y + 112, c.right - kx - 24, 370)
        pygame.draw.rect(surf, WHITE, panel, border_radius=14)
        pygame.draw.rect(surf, (226, 220, 206), panel, 2, border_radius=14)
        draw_text(surf, "Controles", font(18, True), NAVY, (kx, panel.y + 16))
        ky = panel.y + 54
        for keyname, action in COURSE["keys"]:
            fk = font(13, True)
            kw = fk.size(keyname)[0] + 18
            cap = pygame.Rect(kx, ky, kw, 28)
            pygame.draw.rect(surf, (214, 208, 194), cap.move(0, 3), border_radius=6)
            pygame.draw.rect(surf, (250, 248, 242), cap, border_radius=6)
            pygame.draw.rect(surf, (190, 184, 170), cap, 1, border_radius=6)
            draw_text(surf, keyname, fk, INK, cap.center, "center")
            draw_text(surf, action, font(14), INK, (kx + 104, ky + 14), "midleft")
            ky += 42

        mouse = pygame.mouse.get_pos()
        self.go_btn.draw(surf, mouse)
        self.app.want_hand = self.go_btn.hovered(mouse)


class MapScene(Scene):
    def __init__(self, app):
        super().__init__(app)
        self.points = [proj(*a["lonlat"]) for a in AGENCIES]
        self.hover = None
        self.hover_anim = [0.0] * len(AGENCIES)
        self.cert_btn = Button((W - 236, HEADER_H + 14, 216, 44), "Ver certificado", GOLD_DARK, small=True)
        self.reset_btn = Button((W - 170, H - FOOTER_H + 5, 158, 28), "Reiniciar progreso", (150, 160, 175), small=True,
                                outline=True)
        self.reset_armed = 0.0
        self.help_btn = Button((0, H - FOOTER_H + 5, 150, 28), "?  Cómo empezar", (150, 160, 175), small=True,
                               outline=True)

    def all_done(self):
        return len(self.app.progress["completed"]) == len(AGENCIES)

    def agency_at(self, pos):
        best, best_d = None, 34
        for i, (x, y) in enumerate(self.points):
            d = math.hypot(pos[0] - x, pos[1] - (y - 4))
            if d < best_d:
                best, best_d = i, d
            # the name pill below the marker is clickable too
            if pygame.Rect(x - 56, y + 26, 112, 40).collidepoint(pos):
                return i
        return best

    def open(self, i):
        self.app.go(DepartmentScene(self.app, AGENCIES[i]))

    def handle(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.all_done() and self.cert_btn.hovered(event.pos):
                self.app.go(CertificateScene(self.app))
                return
            if self.help_btn.hovered(event.pos):
                self.app.go(HowToScene(self.app))
                return
            if self.reset_btn.hovered(event.pos):
                if self.reset_armed > 0:
                    self.app.progress = {"completed": {}}
                    save_progress(self.app.progress)
                    self.reset_armed = 0
                else:
                    self.reset_armed = 3.0
                return
            i = self.agency_at(event.pos)
            if i is not None:
                self.open(i)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.go(TitleScene(self.app))
            elif event.key == pygame.K_h:
                self.app.go(HowToScene(self.app))
            elif pygame.K_1 <= event.key <= pygame.K_8:
                self.open(event.key - pygame.K_1)
            elif pygame.K_KP1 <= event.key <= pygame.K_KP8:
                self.open(event.key - pygame.K_KP1)

    def update(self, dt):
        self.hover = self.agency_at(pygame.mouse.get_pos())
        for i in range(len(AGENCIES)):
            target = 1.0 if i == self.hover else 0.0
            self.hover_anim[i] += (target - self.hover_anim[i]) * min(1, dt * 12)
        self.reset_armed = max(0.0, self.reset_armed - dt)
        self.reset_btn.label = "Clic otra vez para confirmar" if self.reset_armed > 0 else "Reiniciar progreso"
        self.reset_btn.rect.w = 236 if self.reset_armed > 0 else 176
        self.reset_btn.rect.right = W - 12
        self.help_btn.rect.right = self.reset_btn.rect.x - 10

    def draw(self, surf):
        app = self.app
        app.art.draw(surf, app.t)
        mouse = pygame.mouse.get_pos()
        done = app.progress["completed"]

        # Markers (draw hovered last so it sits on top)
        order = sorted(range(len(AGENCIES)), key=lambda i: self.hover_anim[i])
        for i in order:
            self.draw_marker(surf, i, AGENCIES[i], AGENCIES[i]["id"] in done)

        self.draw_header(surf)
        self.draw_footer(surf, mouse)
        if self.all_done():
            self.cert_btn.draw(surf, mouse)
        if self.hover is not None:
            self.draw_tooltip(surf, AGENCIES[self.hover], self.points[self.hover], AGENCIES[self.hover]["id"] in done)

        app.want_hand = (self.hover is not None or self.reset_btn.hovered(mouse) or self.help_btn.hovered(mouse)
                         or (self.all_done() and self.cert_btn.hovered(mouse)))

    def draw_marker(self, surf, i, ag, completed):
        x, y = self.points[i]
        h = ease_out(self.hover_anim[i])
        scale = 1.0 + 0.18 * h
        lift = 6 * h
        t = self.app.t
        # Pulse ring for unvisited agencies
        if not completed:
            ph = (t * 0.8 + i * 0.13) % 1.0
            ring = pygame.Surface((120, 120), pygame.SRCALPHA)
            pygame.draw.circle(ring, (*WHITE, int(170 * (1 - ph))), (60, 60), int(26 + 26 * ph), 3)
            surf.blit(ring, (x - 60, y - 64))
        # Shadow
        sh = pygame.Surface((70, 22), pygame.SRCALPHA)
        pygame.draw.ellipse(sh, (0, 0, 0, 70), (0, 0, 70, 22))
        surf.blit(sh, (x - 35, y + 14))
        # Badge disc with building
        cy = y - 4 - lift
        r = 27 * scale
        pygame.draw.circle(surf, ag["color"], (int(x), int(cy)), int(r + 3))
        pygame.draw.circle(surf, WHITE, (int(x), int(cy)), int(r))
        draw_building(surf, x, cy + 2 * scale, 0.95 * scale, ag["color"])
        if completed:
            draw_check(surf, x + r * 0.78, cy - r * 0.72, 9 * scale)
        # Name pill
        f1, f2 = font(15, True), font(12)
        label = f"{i + 1}  {ag['short']}"
        pw = max(f1.size(label)[0], f2.size(ag["city"])[0]) + 22
        pill = pygame.Rect(0, 0, pw, 38)
        pill.midtop = (x, y + 28 - lift * 0.4)
        pygame.draw.rect(surf, (40, 60, 50), pill.move(0, 2), border_radius=10)
        pygame.draw.rect(surf, WHITE if h < 0.5 else mix(WHITE, ag["color"], 0.12), pill, border_radius=10)
        pygame.draw.rect(surf, ag["color"], (pill.x, pill.y, 6, pill.h), border_top_left_radius=10,
                         border_bottom_left_radius=10)
        draw_text(surf, label, f1, INK, (pill.centerx + 3, pill.y + 3), "midtop")
        draw_text(surf, ag["city"], f2, MUTED, (pill.centerx + 3, pill.y + 21), "midtop")

    def draw_tooltip(self, surf, ag, pos, completed):
        w = 330
        f_title, f_body = font(17, True), font(14)
        name_lines = wrap(ag["name"], f_title, w - 32)
        topic_lines = wrap("Departamento de Aprendizaje: " + ag["topic"], f_body, w - 32)
        h = 106 + len(name_lines) * f_title.get_linesize() + len(topic_lines) * f_body.get_linesize()
        rect = pygame.Rect(0, 0, w, h)
        x, y = pos
        rect.midbottom = (x, y - 46)
        if rect.top < HEADER_H + 6:
            rect.midtop = (x, y + 74)
        rect.clamp_ip(pygame.Rect(10, HEADER_H + 6, W - 20, H - HEADER_H - FOOTER_H - 12))
        shadow_card(surf, rect, WHITE, 14, 50)
        pygame.draw.rect(surf, ag["color"], (rect.x, rect.y, rect.w, 8), border_top_left_radius=14,
                         border_top_right_radius=14)
        yy = rect.y + 18
        draw_text(surf, f"{ag['city'].upper()}, PUERTO RICO", font(11, True), ag["color"], (rect.x + 16, yy))
        yy += 18
        for line in name_lines:
            draw_text(surf, line, f_title, INK, (rect.x + 16, yy))
            yy += f_title.get_linesize()
        yy += 4
        for line in topic_lines:
            draw_text(surf, line, f_body, INK, (rect.x + 16, yy))
            yy += f_body.get_linesize()
        yy += 6
        if completed:
            res = self.app.progress["completed"][ag["id"]]
            status = f"Completado · {res['correct']}/2 correctas · +{res['points']} pts"
            draw_text(surf, status, font(13, True), GOOD, (rect.x + 16, yy))
        else:
            draw_text(surf, f"Insignia a ganar: {ag['badge']}", font(13, True), GOLD_DARK, (rect.x + 16, yy))
        yy += 24
        draw_text(surf, "Haga clic para entrar  →", font(13, italic=True), MUTED, (rect.x + 16, yy))

    def draw_header(self, surf):
        app = self.app
        pygame.draw.rect(surf, NAVY, (0, 0, W, HEADER_H))
        pygame.draw.rect(surf, PR_RED, (0, HEADER_H - 4, W, 4))
        draw_pr_flag(surf, 22, 22, 54)
        draw_text(surf, f"{COURSE['title']}  ·  Puerto Rico", font(24, True), WHITE, (92, 16))
        draw_text(surf, "Seleccione un edificio de gobierno para visitar su Departamento de Aprendizaje.", font(15),
                  (190, 206, 230), (92, 50))
        # Stats
        n_done = len(app.progress["completed"])
        pts = total_points(app.progress)
        x0 = W - 420
        draw_text(surf, f"{pts} pts", font(22, True), GOLD, (x0, 14))
        draw_text(surf, level_for(pts), font(13), (190, 206, 230), (x0, 46))
        bx = x0 + 160
        draw_text(surf, f"Agencias visitadas  {n_done}/{len(AGENCIES)}", font(13, True), WHITE, (bx, 18))
        bar = pygame.Rect(bx, 42, 240, 12)
        pygame.draw.rect(surf, NAVY_2, bar, border_radius=6)
        if n_done:
            pygame.draw.rect(surf, GOLD, (bar.x, bar.y, bar.w * n_done / len(AGENCIES), bar.h), border_radius=6)
        for k in range(1, len(AGENCIES)):
            xx = bar.x + bar.w * k / len(AGENCIES)
            pygame.draw.line(surf, NAVY, (xx, bar.y), (xx, bar.bottom - 1), 1)

    def draw_footer(self, surf, mouse):
        pygame.draw.rect(surf, (10, 26, 50), (0, H - FOOTER_H, W, FOOTER_H))
        draw_text(surf, "Señale un edificio para ver la agencia  ·  Clic o teclas 1-8 para entrar  ·  H: instrucciones  ·  Esc: portada",
                  font(13), (170, 186, 210), (16, H - FOOTER_H / 2), "midleft")
        self.reset_btn.draw(surf, mouse)
        self.help_btn.draw(surf, mouse)


class DepartmentScene(Scene):
    """An agency's Learning Department: 3 lessons, 2 questions, then a badge."""

    LEFT = pygame.Rect(28, 104, 360, 596)
    RIGHT = pygame.Rect(412, 104, 840, 596)

    def __init__(self, app, agency):
        super().__init__(app)
        self.ag = agency
        self.steps = [("lesson", i) for i in range(len(agency["lessons"]))]
        self.steps += [("quiz", i) for i in range(len(agency["quiz"]))]
        self.steps.append(("done", 0))
        self.idx = 0
        self.answers = {}  # quiz index -> chosen option
        self.step_t = 0.0
        self.awarded = None
        col = agency["color"]
        self.back_btn = Button((24, 20, 176, 40), "←  Volver al mapa", WHITE, outline=True, small=True)
        r = self.RIGHT
        self.next_btn = Button((r.right - 200, r.bottom - 76, 170, 48), "Siguiente  →", col)
        self.prev_btn = Button((r.x + 30, r.bottom - 76, 150, 48), "←  Anterior", col, outline=True)
        self.map_btn = Button((r.centerx + 10, r.bottom - 92, 230, 52), "Volver al mapa", col)
        self.again_btn = Button((r.centerx - 240, r.bottom - 92, 230, 52), "Repasar otra vez", col, outline=True)
        self.option_rects = []

    # ── state helpers ──
    @property
    def step(self):
        return self.steps[self.idx]

    def can_next(self):
        kind, i = self.step
        return kind == "lesson" or (kind == "quiz" and i in self.answers)

    def go_step(self, delta):
        new = max(0, min(len(self.steps) - 1, self.idx + delta))
        if new != self.idx:
            self.idx = new
            self.step_t = 0.0
            if self.step[0] == "done":
                self.finish()

    def finish(self):
        ag = self.ag
        correct = sum(1 for qi, ch in self.answers.items() if ch == ag["quiz"][qi]["answer"])
        points = COURSE["points_lessons"] + correct * COURSE["points_per_correct"]
        prev = self.app.progress["completed"].get(ag["id"])
        if prev is None or points > prev["points"]:
            self.app.progress["completed"][ag["id"]] = {"correct": correct, "points": points}
            save_progress(self.app.progress)
        self.awarded = (correct, points, prev)

    def answer(self, option):
        kind, qi = self.step
        if kind == "quiz" and qi not in self.answers and option < len(self.ag["quiz"][qi]["options"]):
            self.answers[qi] = option

    # ── events ──
    def handle(self, event):
        kind, _ = self.step
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            p = event.pos
            if self.back_btn.hovered(p):
                self.app.go(MapScene(self.app))
            elif kind == "done":
                if self.map_btn.hovered(p):
                    self.app.go(MapScene(self.app))
                elif self.again_btn.hovered(p):
                    self.app.go(DepartmentScene(self.app, self.ag))
            else:
                if self.can_next() and self.next_btn.hovered(p):
                    self.go_step(1)
                elif self.idx > 0 and self.prev_btn.hovered(p):
                    self.go_step(-1)
                for i, r in enumerate(self.option_rects):
                    if r.collidepoint(p):
                        self.answer(i)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.app.go(MapScene(self.app))
            elif kind == "done" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.app.go(MapScene(self.app))
            elif event.key in (pygame.K_RIGHT, pygame.K_RETURN, pygame.K_KP_ENTER) and self.can_next():
                self.go_step(1)
            elif event.key == pygame.K_LEFT and kind != "done":
                self.go_step(-1)
            elif kind == "quiz" and pygame.K_1 <= event.key <= pygame.K_4:
                self.answer(event.key - pygame.K_1)

    def update(self, dt):
        self.step_t += dt

    # ── drawing ──
    def draw(self, surf):
        ag, col = self.ag, self.ag["color"]
        mouse = pygame.mouse.get_pos()
        surf.fill(PAPER)
        # subtle tile pattern
        for yy in range(HEADER_H, H, 40):
            for xx in range((yy // 40 % 2) * 20, W, 40):
                pygame.draw.circle(surf, (236, 232, 222), (xx, yy), 2)

        # Header bar in the agency color
        pygame.draw.rect(surf, col, (0, 0, W, HEADER_H))
        pygame.draw.rect(surf, mix(col, (0, 0, 0), 0.25), (0, HEADER_H - 4, W, 4))
        self.back_btn.text_color = WHITE
        hov = self.back_btn.hovered(mouse)
        pygame.draw.rect(surf, mix(col, WHITE, 0.2) if hov else mix(col, (0, 0, 0), 0.12), self.back_btn.rect,
                         border_radius=10)
        pygame.draw.rect(surf, WHITE, self.back_btn.rect, 2, border_radius=10)
        draw_text(surf, self.back_btn.label, font(15, True), WHITE, self.back_btn.rect.center, "center")
        draw_text(surf, "DEPARTAMENTO DE APRENDIZAJE", font(13, True), mix(col, WHITE, 0.7), (222, 18))
        draw_text(surf, ag["name"], font(26, True), WHITE, (222, 36))
        self.draw_step_dots(surf)

        self.draw_left_panel(surf)
        shadow_card(surf, self.RIGHT, WHITE, 18, 40)
        kind, i = self.step
        clip = surf.get_clip()
        surf.set_clip(self.RIGHT)
        offset = int(24 * (1 - ease_out(min(1, self.step_t / 0.35))))
        if kind == "lesson":
            self.draw_lesson(surf, i, offset)
        elif kind == "quiz":
            self.draw_quiz(surf, i, offset, mouse)
        else:
            self.draw_done(surf, mouse)
        surf.set_clip(clip)

        hand = self.back_btn.hovered(mouse)
        if kind != "done":
            if self.idx > 0:
                self.prev_btn.draw(surf, mouse)
                hand |= self.prev_btn.hovered(mouse)
            if self.can_next():
                self.next_btn.label = "Terminar" if self.steps[self.idx + 1][0] == "done" else "Siguiente  →"
                self.next_btn.draw(surf, mouse)
                hand |= self.next_btn.hovered(mouse)
            if kind == "quiz" and i not in self.answers:
                hand |= any(r.collidepoint(mouse) for r in self.option_rects)
        else:
            self.map_btn.draw(surf, mouse)
            self.again_btn.draw(surf, mouse)
            hand |= self.map_btn.hovered(mouse) or self.again_btn.hovered(mouse)
        self.app.want_hand = hand

    def draw_step_dots(self, surf):
        n = len(self.steps)
        x0 = W - 30 - n * 34
        for k, (kind, _) in enumerate(self.steps):
            cx, cy = x0 + k * 34 + 17, 42
            if k < n - 1:
                pygame.draw.line(surf, mix(self.ag["color"], WHITE, 0.5), (cx, cy), (cx + 34, cy), 2)
        for k, (kind, _) in enumerate(self.steps):
            cx, cy = x0 + k * 34 + 17, 42
            if k < self.idx:
                pygame.draw.circle(surf, WHITE, (cx, cy), 9)
                draw_check(surf, cx, cy, 7, mix(self.ag["color"], (0, 0, 0), 0.1))
            elif k == self.idx:
                pygame.draw.circle(surf, WHITE, (cx, cy), 12)
                pygame.draw.circle(surf, self.ag["color"], (cx, cy), 6)
            else:
                pygame.draw.circle(surf, mix(self.ag["color"], WHITE, 0.45), (cx, cy), 8)
            if kind == "done":
                pygame.draw.polygon(surf, WHITE, star_points(cx, cy + 22, 6, 2.6))
            else:
                draw_text(surf, "L" if kind == "lesson" else "?", font(10, True), WHITE, (cx, cy + 22), "center")

    def draw_left_panel(self, surf):
        ag, col, L = self.ag, self.ag["color"], self.LEFT
        shadow_card(surf, L, WHITE, 18, 40)
        top = pygame.Rect(L.x, L.y, L.w, 200)
        pygame.draw.rect(surf, mix(col, WHITE, 0.86), top, border_top_left_radius=18, border_top_right_radius=18)
        pygame.draw.circle(surf, col, (L.centerx, L.y + 100), 70)
        pygame.draw.circle(surf, WHITE, (L.centerx, L.y + 100), 62)
        draw_building(surf, L.centerx, L.y + 104, 2.4, col)
        y = L.y + 220
        y = draw_paragraph(surf, ag["name"], font(21, True), INK, L.x + 24, y, L.w - 48, 2)
        draw_text(surf, "Agencia de gobierno simulada", font(15, italic=True), MUTED, (L.x + 24, y + 2))
        y += 34
        draw_pin(surf, L.x + 32, y + 12, 1.3, col)
        draw_text(surf, f"{ag['city']}, Puerto Rico", font(15), INK, (L.x + 48, y + 2))
        y += 40
        pygame.draw.line(surf, (230, 226, 216), (L.x + 24, y), (L.right - 24, y), 2)
        y += 16
        draw_text(surf, "TEMA", font(12, True), col, (L.x + 24, y))
        y = draw_paragraph(surf, ag["topic"], font(17, True), INK, L.x + 24, y + 18, L.w - 48, 2)
        y += 12
        draw_text(surf, "INSIGNIA", font(12, True), col, (L.x + 24, y))
        earned = ag["id"] in self.app.progress["completed"]
        draw_medal(surf, L.x + 44, y + 42, 17, col, earned)
        draw_text(surf, ag["badge"], font(16, True), INK, (L.x + 74, y + 26))
        draw_text(surf, "¡Ganada!" if earned else "Complete el departamento para ganarla",
                  font(12), GOOD if earned else MUTED, (L.x + 74, y + 48))
        self.app.simulation_note(surf, L.x + 24, L.bottom - 44, L.w - 48)

    def draw_lesson(self, surf, i, off):
        ag, R = self.ag, self.RIGHT
        lesson = ag["lessons"][i]
        x, y = R.x + 48 + off, R.y + 44
        draw_text(surf, f"LECCIÓN {i + 1} DE {len(ag['lessons'])}", font(14, True), ag["color"], (x, y))
        y = draw_paragraph(surf, lesson["title"], font(34, True), INK, x, y + 28, R.w - 96, 2)
        pygame.draw.rect(surf, ag["color"], (x, y + 10, 64, 5), border_radius=3)
        y = draw_paragraph(surf, lesson["text"], font(20), INK, x, y + 40, R.w - 96, 8)
        if lesson.get("tip"):
            tip_h = paragraph_height(lesson["tip"], font(17, italic=True), R.w - 170, 4) + 44
            box = pygame.Rect(x, y + 26, R.w - 96, tip_h)
            pygame.draw.rect(surf, mix(ag["color"], WHITE, 0.9), box, border_radius=12)
            pygame.draw.rect(surf, ag["color"], (box.x, box.y, 6, box.h), border_top_left_radius=12,
                             border_bottom_left_radius=12)
            draw_text(surf, "PUNTO CLAVE", font(12, True), ag["color"], (box.x + 26, box.y + 14))
            draw_paragraph(surf, lesson["tip"], font(17, italic=True), INK, box.x + 26, box.y + 34, box.w - 60, 4)

    def draw_quiz(self, surf, qi, off, mouse):
        ag, R = self.ag, self.RIGHT
        q = ag["quiz"][qi]
        x, y = R.x + 48 + off, R.y + 36
        draw_text(surf, f"PREGUNTA DE REPASO {qi + 1} DE {len(ag['quiz'])}", font(14, True), ag["color"], (x, y))
        y = draw_paragraph(surf, q["q"], font(23, True), INK, x, y + 26, R.w - 96, 4) + 8
        chosen = self.answers.get(qi)
        fo = font(17)
        self.option_rects = []
        for k, opt in enumerate(q["options"]):
            h = paragraph_height(opt, fo, R.w - 190, 2) + 22
            rect = pygame.Rect(x, y, R.w - 96, h)
            self.option_rects.append(rect)
            hov = chosen is None and rect.collidepoint(mouse)
            bg, border, tag_col = WHITE, (214, 210, 200), mix(ag["color"], WHITE, 0.2)
            if chosen is not None:
                if k == q["answer"]:
                    bg, border, tag_col = GOOD_BG, GOOD, GOOD
                elif k == chosen:
                    bg, border, tag_col = BAD_BG, BAD, BAD
                else:
                    tag_col = (180, 180, 180)
            elif hov:
                bg, border = mix(ag["color"], WHITE, 0.92), ag["color"]
            pygame.draw.rect(surf, bg, rect, border_radius=12)
            pygame.draw.rect(surf, border, rect, 2, border_radius=12)
            pygame.draw.circle(surf, tag_col, (rect.x + 28, rect.centery), 15)
            if chosen is not None and k == q["answer"]:
                draw_check(surf, rect.x + 28, rect.centery, 15, GOOD)
            elif chosen is not None and k == chosen:
                draw_cross(surf, rect.x + 28, rect.centery, 15)
            else:
                draw_text(surf, str(k + 1), font(15, True), WHITE, (rect.x + 28, rect.centery), "center")
            draw_paragraph(surf, opt, fo, INK if chosen is None or k in (q["answer"], chosen) else MUTED,
                           rect.x + 58, rect.y + 11, rect.w - 90, 2)
            y += h + 10
        if chosen is not None:
            right = chosen == q["answer"]
            fb_w = R.w - 96
            fb_h = paragraph_height(q["feedback"], font(15), fb_w - 36, 2) + 40
            box = pygame.Rect(x, y + 4, fb_w, fb_h)
            pygame.draw.rect(surf, GOOD_BG if right else BAD_BG, box, border_radius=12)
            draw_text(surf, "¡Correcto!" if right else "No exactamente.", font(16, True), GOOD if right else BAD,
                      (box.x + 18, box.y + 10))
            draw_paragraph(surf, q["feedback"], font(15), INK, box.x + 18, box.y + 32, box.w - 36, 2)
        else:
            draw_text(surf, "Seleccione una respuesta (o presione 1-4).", font(14, italic=True), MUTED, (x, R.bottom - 58))

    def draw_done(self, surf, mouse):
        ag, R = self.ag, self.RIGHT
        correct, points, prev = self.awarded
        t = min(1.0, self.step_t / 0.6)
        r = 62 * (0.6 + 0.4 * ease_out(t))
        # rays
        for k in range(16):
            a = k * math.tau / 16 + self.app.t * 0.3
            p1 = (R.centerx + math.cos(a) * 80, R.y + 150 + math.sin(a) * 80)
            p2 = (R.centerx + math.cos(a) * 120, R.y + 150 + math.sin(a) * 120)
            pygame.draw.line(surf, mix(GOLD, WHITE, 0.55), p1, p2, 4)
        draw_medal(surf, R.centerx, R.y + 140, r, ag["color"], True)
        draw_text(surf, "¡Departamento completado!", font(34, True), INK, (R.centerx, R.y + 270), "midtop")
        draw_text(surf, f"Ganó la insignia  “{ag['badge']}”", font(20), ag["color"], (R.centerx, R.y + 318),
                  "midtop")
        draw_text(surf, f"Repaso: {correct} de {len(ag['quiz'])} correctas   ·   +{points} puntos",
                  font(18, True), INK, (R.centerx, R.y + 356), "midtop")
        if prev and prev["points"] >= points:
            note = f"Su mejor resultado aquí sigue guardado ({prev['points']} puntos)."
        elif correct < len(ag["quiz"]):
            note = "Elija Repasar otra vez para intentar una puntuación perfecta."
        else:
            note = "¡Puntuación perfecta! Vuelva al mapa para visitar otra agencia."
        draw_text(surf, note, font(15, italic=True), MUTED, (R.centerx, R.y + 392), "midtop")
        n_done = len(self.app.progress["completed"])
        if n_done == len(AGENCIES):
            draw_text(surf, "¡Visitó todas las agencias! Su certificado está listo en el mapa.", font(16, True),
                      GOLD_DARK, (R.centerx, R.y + 424), "midtop")
        else:
            draw_text(surf, f"Agencias visitadas: {n_done} de {len(AGENCIES)}", font(16, True), MUTED,
                      (R.centerx, R.y + 424), "midtop")


class CertificateScene(Scene):
    def __init__(self, app):
        super().__init__(app)
        self.back = Button((W // 2 - 110, H - 92, 220, 50), "Volver al mapa", GOLD_DARK)

    def handle(self, event):
        if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.back.hovered(event.pos)) or \
                (event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_RETURN)):
            self.app.go(MapScene(self.app))

    def draw(self, surf):
        self.app.art.draw(surf, self.app.t)
        veil = pygame.Surface((W, H), pygame.SRCALPHA)
        veil.fill((8, 20, 40, 170))
        surf.blit(veil, (0, 0))
        card = pygame.Rect(120, 40, W - 240, H - 150)
        shadow_card(surf, card, (252, 249, 240), 8, 80)
        pygame.draw.rect(surf, GOLD_DARK, card.inflate(-24, -24), 3, border_radius=4)
        pygame.draw.rect(surf, GOLD, card.inflate(-36, -36), 1, border_radius=4)
        draw_pr_flag(surf, card.centerx - 30, card.y + 40, 60)
        draw_text(surf, "CERTIFICADO DE FINALIZACIÓN", font(16, True), GOLD_DARK, (card.centerx, card.y + 96), "midtop")
        draw_text(surf, COURSE["title"], font(42, True), NAVY, (card.centerx, card.y + 124), "midtop")
        draw_text(surf, COURSE["subtitle"], font(22, True), PR_RED, (card.centerx, card.y + 178), "midtop")
        pts = total_points(self.app.progress)
        draw_text(surf, "Completado: se visitaron los ocho Departamentos de Aprendizaje.", font(18, italic=True), INK,
                  (card.centerx, card.y + 220), "midtop")
        draw_text(surf, f"{pts} / {MAX_POINTS} puntos   ·   Nivel: {level_for(pts)}", font(20, True), INK,
                  (card.centerx, card.y + 256), "midtop")
        # Badges
        cols = 4
        cell_w = (card.w - 120) / cols
        for i, ag in enumerate(AGENCIES):
            cx = card.x + 60 + cell_w * (i % cols) + cell_w / 2
            cy = card.y + 340 + (i // cols) * 120
            draw_medal(surf, cx, cy, 22, ag["color"], True)
            draw_text(surf, ag["badge"], font(14, True), INK, (cx, cy + 46), "midtop")
            draw_text(surf, ag["short"], font(12), MUTED, (cx, cy + 66), "midtop")
        mouse = pygame.mouse.get_pos()
        self.back.draw(surf, mouse)
        self.app.want_hand = self.back.hovered(mouse)


# ────────────────────────────────── app ──────────────────────────────────
class App:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.progress = load_progress()
        self.art = MapArt()
        self.t = 0.0
        self.fade = 1.0
        self.running = True
        self.want_hand = False
        self._cursor = None
        self.scene = TitleScene(self)

    def go(self, scene):
        self.scene = scene
        self.fade = 1.0

    def simulation_note(self, surf, x, y, width):
        draw_paragraph(surf, "Simulación de adiestramiento. Siga las políticas y procedimientos de su agencia.",
                       font(11, italic=True), MUTED, x, y, width, 1)

    def set_cursor(self):
        want = pygame.SYSTEM_CURSOR_HAND if self.want_hand else pygame.SYSTEM_CURSOR_ARROW
        if want != self._cursor:
            try:
                pygame.mouse.set_system_cursor(want)
            except pygame.error:
                pass
            self._cursor = want

    def step(self, dt, events):
        self.t += dt
        for e in events:
            if e.type == pygame.QUIT:
                self.running = False
            else:
                self.scene.handle(e)
        self.scene.update(dt)
        self.want_hand = False
        self.scene.draw(self.screen)
        if self.fade > 0:
            veil = pygame.Surface((W, H))
            veil.fill(NAVY)
            veil.set_alpha(int(255 * self.fade))
            self.screen.blit(veil, (0, 0))
            self.fade = max(0.0, self.fade - dt * 4)
        self.set_cursor()

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000
            self.step(dt, pygame.event.get())
            pygame.display.flip()


def main():
    pygame.init()
    pygame.display.set_caption(f"{COURSE['title']} · {COURSE['subtitle']}")
    flags = pygame.SCALED | pygame.RESIZABLE
    try:
        screen = pygame.display.set_mode((W, H), flags)
    except pygame.error:
        screen = pygame.display.set_mode((W, H))
    App(screen).run()
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
