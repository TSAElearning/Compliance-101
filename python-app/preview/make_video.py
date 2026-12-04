"""
Graba el video de demostración de la aplicación real: tarjetas de capítulo,
transiciones (fundidos), acercamientos de cámara y subtítulos en español.

Uso (requiere pygame y ffmpeg):
    python preview/make_video.py                 # crea preview/walkthrough.mp4
    python preview/make_video.py otro_nombre.mp4

La aplicación se ejecuta sin ventana; el guion de abajo mueve el ratón,
hace clic y controla la cámara. Edite los textos de say() o los zoom_to()
para cambiar el video.
"""
import math
import os
import subprocess
import sys
import tempfile

os.environ["SDL_VIDEODRIVER"] = "dummy"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import pygame  # noqa: E402
import pr_compliance_map as m  # noqa: E402

m.PROGRESS_FILE = os.path.join(tempfile.mkdtemp(), "progress.json")
W, H, FPS = m.W, m.H, 30
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "walkthrough.mp4")

MOUSE = [(640, 640)]
pygame.mouse.get_pos = lambda: MOUSE[0]
pygame.init()
pygame.display.set_mode((W, H))
canvas = pygame.Surface((W, H))
app = m.App(canvas)

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                       "-crf", "20", "-preset", "slow", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

# ───────────────────────────── state ─────────────────────────────
cam = {"from": (W / 2, H / 2, 1.0), "to": (W / 2, H / 2, 1.0), "t": 0.0, "dur": 0.0}
caption = {"text": "", "t": 0.0}
overlay = {"surf": None, "alpha": 0}
click_flash = [0]
last_out = [pygame.Surface((W, H))]


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def cam_now():
    k = smooth(cam["t"] / cam["dur"]) if cam["dur"] else 1.0
    (x0, y0, z0), (x1, y1, z1) = cam["from"], cam["to"]
    # interpolate zoom in log space so zooming feels even
    z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * k)
    return (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, z)


def zoom_to(cx, cy, z, dur=1.2):
    cam["from"], cam["to"], cam["t"], cam["dur"] = cam_now(), (cx, cy, z), 0.0, dur


def zoom_out(dur=1.0):
    zoom_to(W / 2, H / 2, 1.0, dur)


def cam_reset():
    cam["from"] = cam["to"] = (W / 2, H / 2, 1.0)
    cam["t"], cam["dur"] = 0.0, 0.0


def say(text):
    caption["text"], caption["t"] = text, 0.0


# ──────────────────────────── drawing ────────────────────────────
def draw_cursor(surf):
    x, y = MOUSE[0]
    if click_flash[0] > 0:
        k = 1 - click_flash[0] / 12
        pygame.draw.circle(surf, (255, 210, 60), (x, y), int(8 + 22 * k), 3)
        click_flash[0] -= 1
    pts = [(x + px, y + py) for px, py in [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]]
    pygame.draw.polygon(surf, (255, 255, 255), pts)
    pygame.draw.polygon(surf, (0, 0, 0), pts, 2)


def compose():
    cx, cy, z = cam_now()
    if z <= 1.001:
        out = canvas.copy()
    else:
        vw, vh = W / z, H / z
        x = max(0.0, min(W - vw, cx - vw / 2))
        y = max(0.0, min(H - vh, cy - vh / 2))
        # sample a slightly larger whole-pixel area, then shift by the fraction (no jitter)
        ix, iy = int(x), int(y)
        iw, ih = min(W - ix, int(vw) + 2), min(H - iy, int(vh) + 2)
        big = pygame.transform.smoothscale(canvas.subsurface((ix, iy, iw, ih)), (int(iw * z), int(ih * z)))
        out = pygame.Surface((W, H))
        out.blit(big, (-(x - ix) * z, -(y - iy) * z))
    draw_caption(out)
    if overlay["surf"] is not None and overlay["alpha"] > 0:
        o = overlay["surf"].copy()
        o.set_alpha(int(overlay["alpha"]))
        out.blit(o, (0, 0))
    return out


def draw_caption(out):
    if not caption["text"]:
        return
    a = smooth(caption["t"] / 0.35)
    f = m.font(22, True)
    tw = f.size(caption["text"])[0]
    box = pygame.Rect(0, 0, tw + 64, 54)
    box.midbottom = (W // 2, H - 22 + int((1 - a) * 16))
    panel = pygame.Surface(box.size, pygame.SRCALPHA)
    pygame.draw.rect(panel, (10, 24, 48, int(220 * a)), panel.get_rect(), border_radius=14)
    pygame.draw.rect(panel, (230, 40, 56, int(255 * a)), (0, 0, 8, box.h), border_top_left_radius=14,
                     border_bottom_left_radius=14)
    out.blit(panel, box)
    txt = f.render(caption["text"], True, (255, 255, 255))
    txt.set_alpha(int(255 * a))
    out.blit(txt, txt.get_rect(center=(box.centerx + 4, box.centery)))


def card_surface(kicker, title, subtitle, t=1.0, extra=None):
    s = pygame.Surface((W, H))
    for y in range(H):
        pygame.draw.line(s, m.mix((16, 40, 78), (6, 16, 34), y / H), (0, y), (W, y))
    # decorative island silhouette
    sil = pygame.Surface((W, H), pygame.SRCALPHA)
    pts = [(p[0] * 0.9 + 64, p[1] * 0.9 + 140) for p in app.art.coast]
    pygame.draw.polygon(sil, (255, 255, 255, 14), pts)
    s.blit(sil, (0, 0))
    k = smooth(t)
    dy = int((1 - k) * 24)
    pygame.draw.rect(s, (230, 40, 56), (W // 2 - 40, 250 + dy, 80, 5), border_radius=3)
    m.draw_pr_flag(s, W // 2 - 33, 160 + dy, 66)
    m.draw_text(s, kicker.upper(), m.font(18, True), (238, 180, 44), (W // 2, 274 + dy), "midtop")
    m.draw_text(s, title, m.font(50, True), (255, 255, 255), (W // 2, 306 + dy), "midtop")
    if subtitle:
        m.draw_text(s, subtitle, m.font(22, italic=True), (190, 206, 230), (W // 2, 380 + dy), "midtop")
    if extra:
        extra(s, dy)
    return s


# ─────────────────────────── timeline ────────────────────────────
def frame(events=(), write=True):
    app.step(1 / FPS, list(events))
    draw_cursor(canvas)
    cam["t"] += 1 / FPS
    caption["t"] += 1 / FPS
    if write:
        out = compose()
        ff.stdin.write(pygame.image.tobytes(out, "RGB"))
        last_out[0] = out


def wait(sec):
    for _ in range(int(sec * FPS)):
        frame()


def glide(pos, sec=0.7):
    x0, y0 = MOUSE[0]
    n = max(1, int(sec * FPS))
    for i in range(1, n + 1):
        t = smooth(i / n)
        MOUSE[0] = (int(x0 + (pos[0] - x0) * t), int(y0 + (pos[1] - y0) * t))
        frame()


def click(pos, sec=0.7, after=0.0):
    glide(pos, sec)
    wait(0.15)
    click_flash[0] = 12
    frame([pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=MOUSE[0])])
    wait(after)


def write_raw(surf):
    ff.stdin.write(pygame.image.tobytes(surf, "RGB"))
    last_out[0] = surf


def chapter(kicker, title, subtitle="", hold=1.7, extra=None, final=False):
    """Crossfade into a title card, hold, then crossfade back to the live app."""
    say("")
    start = last_out[0].copy()
    n_in = int(0.5 * FPS)
    for i in range(n_in):
        frame(write=False)  # the app keeps running underneath (its own fades finish)
        card = card_surface(kicker, title, subtitle, i / n_in, extra)
        mixed = start.copy()
        card.set_alpha(int(255 * smooth((i + 1) / n_in)))
        mixed.blit(card, (0, 0))
        write_raw(mixed)
    for i in range(int(hold * FPS)):
        frame(write=False)
        write_raw(card_surface(kicker, title, subtitle, 1.0, extra))
    if final:
        return
    cam_reset()
    overlay["surf"] = card_surface(kicker, title, subtitle, 1.0, extra)
    n_out = int(0.6 * FPS)
    for i in range(n_out):
        overlay["alpha"] = 255 * (1 - smooth((i + 1) / n_out))
        frame()
    overlay["surf"] = None


# ─────────────────────────── the film ────────────────────────────
pt = lambda i: tuple(int(v) for v in m.proj(*m.AGENCIES[i]["lonlat"]))  # noqa: E731

# Opening card
for _ in range(int(0.5 * FPS)):
    frame(write=False)
chapter("Python · Adiestramiento interactivo", "Ruta de Cumplimiento 101",
        "Recorrido por las agencias de Puerto Rico", hold=2.6)

# 1. Portada
chapter("Capítulo 1", "La portada", "Así comienza el curso")
say("La portada presenta el curso y su objetivo.")
zoom_to(W / 2, H / 2 + 10, 1.35, 1.6)
wait(3.2)
say("Presione «Comenzar» para iniciar.")
zoom_to(*app.scene.start.rect.center, 1.9, 1.2)
glide(app.scene.start.rect.center, 1.3)
wait(0.6)
click(app.scene.start.rect.center, 0.1, 0.4)

# 2. Cómo empezar
chapter("Capítulo 2", "Cómo empezar", "Instrucciones paso a paso dentro de la aplicación")
c = app.scene.card
say("Cinco pasos explican cómo completar el recorrido.")
zoom_to(c.x + 360, c.y + 230, 1.75, 1.4)
wait(2.6)
zoom_to(c.x + 360, c.y + 420, 1.75, 1.8)
wait(2.6)
say("La lista de controles muestra los atajos del teclado.")
zoom_to(c.x + 880, c.y + 300, 1.8, 1.4)
wait(3.0)
zoom_out(1.0)
say("Presione «¡Vamos al mapa!» para continuar.")
click(app.scene.go_btn.rect.center, 1.2, 0.5)

# 3. El mapa
chapter("Capítulo 3", "El mapa de Puerto Rico", "Cada edificio es una agencia de gobierno simulada")
say("Ocho agencias, cada una en un pueblo distinto de la isla.")
wait(2.4)
say("Señale un edificio para ver la agencia y su tema.")
x, y = pt(6)
zoom_to(x + 40, y + 90, 2.0, 1.4)
glide((x, y), 1.2)
wait(2.4)
x, y = pt(3)
zoom_to(x + 60, y - 40, 2.0, 1.2)
glide((x, y), 1.0)
wait(2.2)
say("Ríos, lagos, la Cordillera Central y los pueblos de la isla.")
glide((600, 470), 0.8)
zoom_to(470, 420, 1.8, 1.6)
wait(3.0)
say("Isla de Mona aparece en un recuadro, al oeste de la isla.")
zoom_to(150, 640, 2.4, 1.4)
glide((150, 630), 1.2)
wait(2.2)
say("Arriba verá sus puntos, su nivel y las agencias visitadas.")
zoom_to(W - 230, 40, 3.4, 1.4)
wait(3.0)
say("Vamos a visitar el Departamento de Hacienda en San Juan.")
x, y = pt(0)
zoom_to(x - 40, y + 60, 1.9, 1.4)
glide((x, y), 1.2)
wait(2.6)
click((x, y), 0.1, 0.4)

# 4. Departamento de Aprendizaje
chapter("Capítulo 4", "Departamento de Aprendizaje", "Tres lecciones cortas por agencia")
R, L = m.DepartmentScene.RIGHT, m.DepartmentScene.LEFT
say("Cada agencia tiene su propio Departamento de Aprendizaje.")
zoom_to(L.centerx + 40, L.y + 260, 1.6, 1.4)
wait(3.0)
say("Lea la lección…")
zoom_to(R.centerx, R.y + 190, 1.55, 1.4)
glide((R.x + 520, R.y + 260), 1.2)
wait(2.6)
say("…y el punto clave que resume la idea.")
zoom_to(R.centerx, R.y + 320, 1.7, 1.2)
wait(2.8)
say("Los círculos de arriba muestran su progreso.")
zoom_to(W - 140, 48, 3.0, 1.3)
wait(2.6)
zoom_out(1.0)
say("Presione «Siguiente» para avanzar.")
click(app.scene.next_btn.rect.center, 1.0, 0.3)
wait(1.6)
click(app.scene.next_btn.rect.center, 0.6, 0.3)
wait(1.6)
click(app.scene.next_btn.rect.center, 0.6, 0.3)

# 5. Preguntas de repaso
chapter("Capítulo 5", "Preguntas de repaso", "Respuesta y explicación al instante")
ag = app.scene.ag
say("Lea la situación y elija la mejor respuesta.")
zoom_to(R.centerx, R.y + 210, 1.45, 1.3)
rects = app.scene.option_rects
for r in rects[:3]:
    glide((r.x + 320, r.centery), 0.6)
    wait(0.4)
good = ag["quiz"][0]["answer"]
click((rects[good].x + 320, rects[good].centery), 0.6, 0.3)
say("¡Correcto! La explicación aparece de inmediato.")
fb_y = rects[-1].bottom + 40
zoom_to(R.centerx, fb_y, 1.8, 1.2)
wait(3.2)
zoom_out(0.9)
click(app.scene.next_btn.rect.center, 0.9, 0.4)
say("Si se equivoca, verá la respuesta correcta y por qué.")
zoom_to(R.centerx, R.y + 210, 1.45, 1.1)
rects = app.scene.option_rects
bad = (ag["quiz"][1]["answer"] + 3) % 4
click((rects[bad].x + 320, rects[bad].centery), 1.0, 0.3)
fb_y = rects[-1].bottom + 40
zoom_to(R.centerx, fb_y - 40, 1.6, 1.2)
wait(3.4)
zoom_out(0.9)
click(app.scene.next_btn.rect.center, 0.9, 0.2)

# 6. Insignias y puntos
chapter("Capítulo 6", "Insignias y puntos", "Cada agencia completada suma a su progreso")
say("Al terminar, gana la insignia de la agencia.")
zoom_to(R.centerx, R.y + 170, 2.0, 0.1)
wait(0.2)
zoom_to(R.centerx, R.y + 260, 1.45, 2.2)
wait(3.2)
say("Sus puntos se guardan automáticamente.")
zoom_to(R.centerx, R.y + 400, 1.8, 1.2)
wait(2.6)
zoom_out(0.9)
click(app.scene.map_btn.rect.center, 1.0, 0.5)
say("En el mapa, la agencia completada muestra una marca verde.")
x, y = pt(0)
zoom_to(x, y, 2.6, 1.4)
glide((x + 140, y + 120), 1.2)
wait(2.8)

# 7. Certificado
for a in m.AGENCIES[1:]:
    app.progress["completed"][a["id"]] = {"correct": 2, "points": 100}
app.go(m.MapScene(app))
chapter("Capítulo 7", "Su certificado", "Complete las ocho agencias en el orden que prefiera")
say("Con las ocho agencias completadas, se desbloquea el certificado.")
wait(1.6)
btn = app.scene.cert_btn.rect
zoom_to(btn.centerx - 120, btn.centery + 40, 2.2, 1.3)
glide(btn.center, 1.3)
wait(0.8)
click(btn.center, 0.1, 0.5)
say("El certificado muestra sus puntos, su nivel y las ocho insignias.")
zoom_to(W / 2, 180, 1.6, 0.1)
wait(0.3)
zoom_to(W / 2, 450, 1.5, 3.0)
glide((W - 80, H - 60), 1.0)
wait(3.4)
zoom_out(1.2)
wait(1.8)


# Closing card with the run commands
def run_box(s, dy):
    box = pygame.Rect(W // 2 - 300, 440 + dy, 600, 132)
    pygame.draw.rect(s, (4, 12, 26), box, border_radius=12)
    pygame.draw.rect(s, (60, 90, 140), box, 1, border_radius=12)
    for i, line in enumerate(["cd python-app", "pip install -r requirements.txt", "python pr_compliance_map.py"]):
        m.draw_text(s, "$ " + line, m.font(20), (160, 230, 170), (box.x + 28, box.y + 22 + i * 32))


chapter("¡Listo para empezar!", "Ruta de Cumplimiento 101", "Ábralo en su computadora con estos comandos:",
        hold=4.0, extra=run_box, final=True)

ff.stdin.close()
ff.wait()
print("done", OUT)
