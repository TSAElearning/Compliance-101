"""
Graba el video de demostración de la aplicación real, con tarjetas de
capítulo, transiciones (fundidos), acercamientos de cámara y voz.

Uso (requiere pygame y ffmpeg; para la voz, también edge-tts e internet):
    pip install pygame edge-tts
    python preview/make_video.py --voz      # genera la voz y el video con audio
    python preview/make_video.py            # usa las grabaciones que ya estén en preview/voz/

Resultado: preview/walkthrough.mp4 (1280x760) y el video final
preview/ruta-de-cumplimiento-101.mp4 (1920x1080, H.264 + AAC).

El guion de la voz está en preview/narracion.py. Cada toma dura lo que dura
su línea de voz. Si falta el audio de una línea, se calcula una duración
aproximada y esa línea queda en silencio.

La aplicación se ejecuta sin ventana; el guion de abajo mueve el ratón,
hace clic y controla la cámara.
"""
import argparse
import asyncio
import math
import os
import subprocess
import sys
import tempfile
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame  # noqa: E402
import pr_compliance_map as m  # noqa: E402
import narracion  # noqa: E402

parser = argparse.ArgumentParser(description="Genera el video de demostración.")
parser.add_argument("salida", nargs="?", default=os.path.join(HERE, "walkthrough.mp4"))
parser.add_argument("--voz", action="store_true", help="generar la voz con es-PR-VictorNeural (requiere internet)")
args = parser.parse_args()

VOICE_DIR = os.path.join(HERE, "voz")
SR = 24000  # audio sample rate
W, H, FPS = m.W, m.H, 30


# ─────────────────────────────── voice ───────────────────────────────
def generate_voice():
    import edge_tts
    os.makedirs(VOICE_DIR, exist_ok=True)

    async def run():
        for key, text in narracion.LINES.items():
            path = os.path.join(VOICE_DIR, f"{key}.mp3")
            comm = edge_tts.Communicate(text, narracion.VOICE, rate=narracion.RATE, pitch=narracion.PITCH)
            await comm.save(path)
            print("voz:", key)
    asyncio.run(run())


def load_clip(key):
    """Returns 16-bit mono samples at SR for a line, or None if there is no recording."""
    for ext in ("mp3", "wav", "m4a"):
        path = os.path.join(VOICE_DIR, f"{key}.{ext}")
        if os.path.exists(path) and os.path.getsize(path) > 0:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                                 capture_output=True, check=True).stdout
            return raw
    return None


if args.voz:
    generate_voice()

CLIPS = {}
for key, text in narracion.LINES.items():
    data = load_clip(key)
    if data is not None:
        CLIPS[key] = (data, len(data) / 2 / SR)
    else:
        # no recording: estimate the time a narrator needs to read the line
        CLIPS[key] = (None, 0.5 + len(text.split()) / 2.5)
missing = [k for k, (d, _) in CLIPS.items() if d is None]
if missing:
    print(f"Aviso: {len(missing)} de {len(CLIPS)} líneas no tienen audio (se usará una duración aproximada).")

# ─────────────────────────────── app ────────────────────────────────
m.PROGRESS_FILE = os.path.join(tempfile.mkdtemp(), "progress.json")
MOUSE = [(640, 640)]
pygame.mouse.get_pos = lambda: MOUSE[0]
pygame.init()
pygame.display.set_mode((W, H))
canvas = pygame.Surface((W, H))
app = m.App(canvas)

VIDEO_TMP = os.path.join(tempfile.mkdtemp(), "video.mp4")
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                       "-crf", "20", "-preset", "slow", VIDEO_TMP], stdin=subprocess.PIPE)

cam = {"from": (W / 2, H / 2, 1.0), "to": (W / 2, H / 2, 1.0), "t": 0.0, "dur": 0.0}
overlay = {"surf": None, "alpha": 0}
click_flash = [0]
last_out = [pygame.Surface((W, H))]
clock = {"frames": 0}
voice = {"end": 0.0}          # time (s) when the current line finishes
timeline = []                 # (start_seconds, key)


def now():
    return clock["frames"] / FPS


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def cam_now():
    k = smooth(cam["t"] / cam["dur"]) if cam["dur"] else 1.0
    (x0, y0, z0), (x1, y1, z1) = cam["from"], cam["to"]
    z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * k)
    return (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, z)


def zoom_to(cx, cy, z, dur=1.2):
    cam["from"], cam["to"], cam["t"], cam["dur"] = cam_now(), (cx, cy, z), 0.0, dur


def zoom_out(dur=1.0):
    zoom_to(W / 2, H / 2, 1.0, dur)


def cam_reset():
    cam["from"] = cam["to"] = (W / 2, H / 2, 1.0)
    cam["t"], cam["dur"] = 0.0, 0.0


# ───────────────────────────── drawing ──────────────────────────────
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
        ix, iy = int(x), int(y)
        iw, ih = min(W - ix, int(vw) + 2), min(H - iy, int(vh) + 2)
        big = pygame.transform.smoothscale(canvas.subsurface((ix, iy, iw, ih)), (int(iw * z), int(ih * z)))
        out = pygame.Surface((W, H))
        out.blit(big, (-(x - ix) * z, -(y - iy) * z))
    if overlay["surf"] is not None and overlay["alpha"] > 0:
        o = overlay["surf"].copy()
        o.set_alpha(int(overlay["alpha"]))
        out.blit(o, (0, 0))
    return out


def card_surface(kicker, title, subtitle, t=1.0):
    s = pygame.Surface((W, H))
    for y in range(H):
        pygame.draw.line(s, m.mix((16, 40, 78), (6, 16, 34), y / H), (0, y), (W, y))
    sil = pygame.Surface((W, H), pygame.SRCALPHA)
    pts = [(p[0] * 0.9 + 64, p[1] * 0.9 + 140) for p in app.art.coast]
    pygame.draw.polygon(sil, (255, 255, 255, 14), pts)
    s.blit(sil, (0, 0))
    dy = int((1 - smooth(t)) * 24)
    m.draw_pr_flag(s, W // 2 - 33, 160 + dy, 66)
    pygame.draw.rect(s, (230, 40, 56), (W // 2 - 40, 250 + dy, 80, 5), border_radius=3)
    m.draw_text(s, kicker.upper(), m.font(18, True), (238, 180, 44), (W // 2, 274 + dy), "midtop")
    m.draw_text(s, title, m.font(50, True), (255, 255, 255), (W // 2, 306 + dy), "midtop")
    if subtitle:
        m.draw_text(s, subtitle, m.font(22, italic=True), (190, 206, 230), (W // 2, 380 + dy), "midtop")
    return s


# ───────────────────────────── timeline ─────────────────────────────
def write(surf):
    ff.stdin.write(pygame.image.tobytes(surf, "RGB"))
    last_out[0] = surf
    clock["frames"] += 1


def frame(events=(), record=True):
    app.step(1 / FPS, list(events))
    draw_cursor(canvas)
    cam["t"] += 1 / FPS
    if record:
        write(compose())


def wait(sec):
    for _ in range(int(sec * FPS)):
        frame()


def wait_voice(pad=0.35):
    """Hold the shot until the current line of narration has finished."""
    remaining = voice["end"] + pad - now()
    if remaining > 0:
        wait(remaining)


def say(key, pad=0.35):
    """Start a line of narration (after the previous one has finished)."""
    wait_voice(pad)
    timeline.append((now(), key))
    voice["end"] = now() + CLIPS[key][1]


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


def chapter(key, kicker, title, subtitle="", final=False):
    """Crossfade into a title card while its line is read, then back to the app."""
    wait_voice(0.25)
    start = last_out[0].copy()
    n_in = int(0.5 * FPS)
    for i in range(n_in):
        if i == 4:
            say(key, pad=0)
        frame(record=False)  # the app keeps running underneath
        card = card_surface(kicker, title, subtitle, i / n_in)
        mixed = start.copy()
        card.set_alpha(int(255 * smooth((i + 1) / n_in)))
        mixed.blit(card, (0, 0))
        write(mixed)
    hold_until = max(now() + 1.2, voice["end"] + (1.2 if final else 0.3))
    while now() < hold_until:
        frame(record=False)
        write(card_surface(kicker, title, subtitle, 1.0))
    if final:
        return
    cam_reset()
    overlay["surf"] = card_surface(kicker, title, subtitle, 1.0)
    n_out = int(0.6 * FPS)
    for i in range(n_out):
        overlay["alpha"] = 255 * (1 - smooth((i + 1) / n_out))
        frame()
    overlay["surf"] = None


def pt(i):
    return tuple(int(v) for v in m.proj(*m.AGENCIES[i]["lonlat"]))


# ───────────────────────────── the film ─────────────────────────────
for _ in range(int(0.5 * FPS)):
    frame(record=False)
chapter("intro", "Adiestramiento interactivo", "Ruta de Cumplimiento 101", "Recorrido por las agencias de Puerto Rico")

# 1. La portada
chapter("ch1", "Capítulo 1", "La portada", "Así comienza el curso")
say("c1a")
zoom_to(W / 2, H / 2 + 10, 1.35, 1.6)
say("c1b")
zoom_to(*app.scene.start.rect.center, 1.9, 1.2)
glide(app.scene.start.rect.center, 1.3)
wait_voice(0.1)
click(app.scene.start.rect.center, 0.1, 0.4)

# 2. Cómo empezar
chapter("ch2", "Capítulo 2", "Cómo empezar", "Instrucciones paso a paso dentro de la aplicación")
c = app.scene.card
say("c2a")
zoom_to(c.x + 360, c.y + 230, 1.75, 1.4)
wait(2.4)
zoom_to(c.x + 360, c.y + 420, 1.75, 1.8)
say("c2b")
zoom_to(c.x + 880, c.y + 300, 1.8, 1.4)
wait_voice(0.2)
zoom_out(1.0)
say("c2c", pad=0.1)
click(app.scene.go_btn.rect.center, 1.2, 0.2)
wait_voice(0.1)

# 3. El mapa
chapter("ch3", "Capítulo 3", "El mapa de Puerto Rico", "Cada edificio es una agencia de gobierno simulada")
say("c3a")
wait(0.8)
glide((W // 2 + 60, H // 2 + 40), 1.4)
say("c3b")
x, y = pt(6)
zoom_to(x + 40, y + 90, 2.0, 1.4)
glide((x, y), 1.2)
wait(1.6)
x, y = pt(3)
zoom_to(x + 60, y - 40, 2.0, 1.2)
glide((x, y), 1.0)
wait(1.0)
say("c3c")
glide((600, 470), 0.8)
zoom_to(470, 420, 1.8, 1.6)
say("c3d")
zoom_to(150, 640, 2.4, 1.4)
glide((150, 630), 1.2)
say("c3e")
zoom_to(W - 230, 40, 3.4, 1.4)
say("c3f")
x, y = pt(0)
zoom_to(x - 40, y + 60, 1.9, 1.4)
glide((x, y), 1.2)
wait_voice(0.4)
click((x, y), 0.1, 0.3)

# 4. Departamento de Aprendizaje
chapter("ch4", "Capítulo 4", "Departamento de Aprendizaje", "Tres lecciones cortas por agencia")
R, L = m.DepartmentScene.RIGHT, m.DepartmentScene.LEFT
say("c4a")
zoom_to(L.centerx + 40, L.y + 260, 1.6, 1.4)
say("c4b")
zoom_to(R.centerx, R.y + 190, 1.55, 1.4)
glide((R.x + 520, R.y + 260), 1.2)
wait(1.2)
say("c4c", pad=0.1)
zoom_to(R.centerx, R.y + 320, 1.7, 1.2)
say("c4d")
zoom_to(W - 140, 48, 3.0, 1.3)
say("c4e")
zoom_out(1.0)
click(app.scene.next_btn.rect.center, 1.0, 0.3)
wait(1.2)
click(app.scene.next_btn.rect.center, 0.6, 0.3)
wait(1.2)
click(app.scene.next_btn.rect.center, 0.6, 0.3)

# 5. Preguntas de repaso
chapter("ch5", "Capítulo 5", "Preguntas de repaso", "Respuesta y explicación al instante")
ag = app.scene.ag
say("c5a")
zoom_to(R.centerx, R.y + 210, 1.45, 1.3)
rects = app.scene.option_rects
for r in rects[:3]:
    glide((r.x + 320, r.centery), 0.6)
    wait(0.4)
wait_voice(0.1)
good = ag["quiz"][0]["answer"]
click((rects[good].x + 320, rects[good].centery), 0.6, 0.2)
say("c5b", pad=0)
zoom_to(R.centerx, rects[-1].bottom + 40, 1.8, 1.2)
wait_voice(1.2)
zoom_out(0.9)
click(app.scene.next_btn.rect.center, 0.9, 0.4)
zoom_to(R.centerx, R.y + 210, 1.45, 1.1)
rects = app.scene.option_rects
bad = (ag["quiz"][1]["answer"] + 3) % 4
click((rects[bad].x + 320, rects[bad].centery), 1.0, 0.3)
say("c5c", pad=0)
zoom_to(R.centerx, rects[-1].bottom, 1.6, 1.2)
wait_voice(1.0)
zoom_out(0.9)
click(app.scene.next_btn.rect.center, 0.9, 0.2)

# 6. Insignias y puntos
chapter("ch6", "Capítulo 6", "Insignias y puntos", "Cada agencia completada suma a su progreso")
zoom_to(R.centerx, R.y + 170, 2.0, 0.1)
wait(0.2)
say("c6a", pad=0)
zoom_to(R.centerx, R.y + 260, 1.45, 2.2)
say("c6b")
zoom_to(R.centerx, R.y + 400, 1.8, 1.2)
wait_voice(0.2)
zoom_out(0.9)
click(app.scene.map_btn.rect.center, 1.0, 0.5)
say("c6c", pad=0)
x, y = pt(0)
zoom_to(x, y, 2.6, 1.4)
glide((x + 140, y + 120), 1.2)
wait_voice(0.8)

# 7. El certificado (las otras siete agencias se marcan como completadas)
for a in m.AGENCIES[1:]:
    app.progress["completed"][a["id"]] = {"correct": 2, "points": 100}
app.go(m.MapScene(app))
chapter("ch7", "Capítulo 7", "El certificado", "Complete las ocho agencias en el orden que prefiera")
say("c7a")
btn = app.scene.cert_btn.rect
zoom_to(btn.centerx - 120, btn.centery + 40, 2.2, 1.3)
glide(btn.center, 1.3)
wait_voice(0.3)
click(btn.center, 0.1, 0.5)
zoom_to(W / 2, 180, 1.6, 0.1)
wait(0.3)
say("c7b", pad=0)
zoom_to(W / 2, 450, 1.5, 3.0)
glide((W - 80, H - 60), 1.0)
wait_voice(0.4)
zoom_out(1.2)
wait(1.6)

chapter("outro", "¡Listo para empezar!", "Ruta de Cumplimiento 101", "Recorrido por las agencias de Puerto Rico",
        final=True)
ff.stdin.close()
ff.wait()

# ───────────────────────────── audio mix ─────────────────────────────
total = now()
n = int(total * SR) + SR
mix = bytearray(n * 2)
for start, key in timeline:
    data = CLIPS[key][0]
    if data is None:
        continue
    off = int(start * SR) * 2
    end = min(len(mix), off + len(data))
    mix[off:end] = data[:end - off]
audio_tmp = os.path.join(tempfile.mkdtemp(), "voz.wav")
with wave.open(audio_tmp, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(bytes(mix))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", VIDEO_TMP, "-i", audio_tmp, "-c:v", "copy", "-c:a", "aac",
                "-b:a", "160k", "-af", "loudnorm=I=-16:TP=-1.5", "-shortest", "-movflags", "+faststart", args.salida],
               check=True)

# Final delivery file: 1920x1080 (16:9), H.264 + AAC, ready for web, LMS or presentations.
FINAL = os.path.join(os.path.dirname(os.path.abspath(args.salida)), "ruta-de-cumplimiento-101.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", args.salida, "-vf",
                "scale=1819:1080:flags=lanczos,pad=1920:1080:(ow-iw)/2:0:color=0x0e2242,setsar=1,format=yuv420p",
                "-r", "30", "-c:v", "libx264", "-profile:v", "high", "-level", "4.1", "-preset", "slow", "-crf", "18",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
                "-metadata", "title=Ruta de Cumplimiento 101 - Recorrido por las agencias de Puerto Rico",
                "-metadata", "language=spa", FINAL], check=True)
print("video final:", FINAL)

# Script with timecodes (useful for recording the voice yourself)
with open(os.path.join(HERE, "guion_voz.txt"), "w", encoding="utf-8") as fh:
    fh.write("Guion de voz con tiempos (minuto:segundo). Grabe cada línea como preview/voz/<id>.mp3\n\n")
    for start, key in timeline:
        fh.write(f"[{int(start // 60)}:{start % 60:04.1f}]  {key:<6} {narracion.LINES[key]}\n")
print("listo:", args.salida, f"({total:.0f} s)")
