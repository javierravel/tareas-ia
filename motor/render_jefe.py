#!/usr/bin/env python3
"""Serie 'Tareas que tu jefe no sabe que hace la IA' (1080x1920, 30 fps).
Usage: render_jefe.py <dir> [frames]   (dir has durs.json and texts.json)"""
import json
import os
import sys

sys.path.insert(0, os.environ.get("REEL_DIR", "/home/claude/reel"))
import render as r  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

W, H = r.W, r.H
BG, CARD, LINE, WHITE, MUTED, AMBER, GREEN, RED = r.BG, r.CARD, r.LINE, r.WHITE, r.MUTED, r.AMBER, r.GREEN, r.RED
font, card, mix, prog = r.font, r.card, r.mix, r.prog
YEL = (255, 214, 10)
BANNER = (220, 38, 38)

HERE = os.path.abspath(sys.argv[1])
DURS = json.load(open(os.path.join(HERE, "durs.json")))
TEXTS = json.load(open(os.path.join(HERE, "texts.json")))  # on-screen subtitle text per scene (correct spelling)
META = json.load(open(os.path.join(HERE, "meta.json")))
PART = META["part"]  # int = parte de la serie; str = Short suelto (ver PARTS)
PART = int(PART) if str(PART).isdigit() else PART
BANNER_TXT = META.get("banner")  # [linea1, linea2] para Shorts sueltos
PAD = 0.25


def ctext(d, y, text, f, fill=WHITE, x0=0, x1=None):
    x1 = W if x1 is None else x1
    w = d.textlength(text, font=f)
    d.text((x0 + (x1 - x0 - w) / 2, y), text, font=f, fill=fill)


def wrap(d, text, f, width):
    out, cur = [], ""
    for w_ in text.split():
        test = (cur + " " + w_).strip()
        if d.textlength(test, font=f) > width and cur:
            out.append(cur)
            cur = w_
        else:
            cur = test
    out.append(cur)
    return out


def banner(d):
    d.rounded_rectangle((60, 70, W - 60, 250), 28, fill=BANNER)
    if BANNER_TXT:
        ctext(d, 88, BANNER_TXT[0], font("Black", 54), WHITE)
        ctext(d, 158, BANNER_TXT[1], font("Black", 54), YEL)
        return
    ctext(d, 88, "TAREAS QUE TU JEFE NO SABE", font("Black", 54), WHITE)
    ctext(d, 158, f"QUE HACE LA IA  ·  PARTE {PART}", font("Black", 54), YEL)


def subs(d, k, t):
    """Two-word chunks timed by character length; the longest word of the chunk in yellow."""
    words = TEXTS[k].split()
    dur = max(0.5, DURS[k] - PAD)
    total = sum(len(w) + 1 for w in words)
    chunks, acc = [], 0.0
    for i in range(0, len(words), 2):
        ch = words[i:i + 2]
        ln = sum(len(w) + 1 for w in ch)
        chunks.append((acc / total * dur, ch))
        acc += ln
    cur = chunks[0][1]
    for st, ch in chunks:
        if t >= st:
            cur = ch
    f = font("Black", 76)
    hi = max(range(len(cur)), key=lambda j: len(cur[j]))
    parts = [(w.upper(), YEL if j == hi else WHITE) for j, w in enumerate(cur)]
    tw = sum(d.textlength(p + " ", font=f) for p, _ in parts) - d.textlength(" ", font=f)
    x = (W - tw) / 2
    y = 1500
    for p, c in parts:
        for dx, dy in [(-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)]:
            d.text((x + dx, y + dy), p, font=f, fill=(0, 0, 0))
        d.text((x, y), p, font=f, fill=c)
        x += d.textlength(p + " ", font=f)


def frame(k, t, draw_fn):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    draw_fn(im, d, t)
    banner(d)
    subs(d, k, t)
    r.label(d)
    return im


# ---------- sheet helpers ----------
COLS = [("A", "Fecha", 230), ("B", "Vendedor", 250), ("C", "Monto", 220)]
ROWS = [("03/03", "Pérez", "12.500"), ("07/03", "Gómez", "8.900"), ("15/03", "Pérez", "21.300"),
        ("22/03", "Ruiz", "5.400"), ("29/03", "Pérez", "14.500"), ("02/04", "Pérez", "9.800")]


def sheet(d, x0, y0, a=1.0, hl=None):
    rh = 78
    x = x0 + 70
    d.rectangle((x0, y0, x0 + 70 + sum(c[2] for c in COLS), y0 + rh * (len(ROWS) + 2)), fill=mix((245, 247, 250), a))
    for col, name, w in COLS:
        d.rectangle((x, y0, x + w, y0 + rh), fill=mix((225, 230, 238), a), outline=mix((200, 205, 215), a))
        ctext(d, y0 + 20, col, font("Bold", 34), mix((90, 100, 120), a), x, x + w)
        d.rectangle((x, y0 + rh, x + w, y0 + 2 * rh), fill=mix((235, 240, 247), a), outline=mix((200, 205, 215), a))
        ctext(d, y0 + rh + 20, name, font("ExtraBold", 34), mix((40, 50, 70), a), x, x + w)
        x += w
    for i, row in enumerate(ROWS):
        yy = y0 + (i + 2) * rh
        d.rectangle((x0, yy, x0 + 70, yy + rh), fill=mix((225, 230, 238), a), outline=mix((200, 205, 215), a))
        ctext(d, yy + 20, str(i + 2), font("Bold", 32), mix((90, 100, 120), a), x0, x0 + 70)
        x = x0 + 70
        for j, (col, name, w) in enumerate(COLS):
            fill = (255, 255, 255)
            if hl and i in hl:
                fill = (255, 243, 196)
            d.rectangle((x, yy, x + w, yy + rh), fill=mix(fill, a), outline=mix((210, 215, 225), a))
            ctext(d, yy + 20, row[j], font("Medium", 36), mix((40, 50, 70), a), x, x + w)
            x += w


# ---------- scenes (Parte 1: fórmulas de Excel) ----------

def s1(im, d, t):
    sheet(d, 100, 330)
    # formula bar with error
    card(d, (100, 1000, 980, 1110), fill=(255, 255, 255), outline=(200, 205, 215), r=14)
    d.text((130, 1028), "fx", font=font("Bold", 40), fill=(120, 130, 150))
    d.text((210, 1026), "=SUMA(¿¿??", font=font("Medium", 44), fill=(40, 50, 70))
    p = prog(t, 1.6, 0.3)
    if p > 0:
        d.rounded_rectangle((300, 1170, 780, 1280), 30, fill=mix(RED, p))
        ctext(d, 1188, "#¿NOMBRE?", font("Black", 62), mix(WHITE, p), 300, 780)
    if t < 1.4:
        s = 1 + 0.15 * (1 - prog(t, 0, 0.3))
        f = font("Black", int(110 * s))
        d.rounded_rectangle((70, 560, W - 70, 860), 40, fill=YEL)
        ctext(d, 610, "GUARDÁ", f, BG)
        ctext(d, 610 + int(120 * s), "ESTE VIDEO", f, BG)


def s2(im, d, t):
    ctext(d, 330, "Se la pedís en castellano", font("Black", 64), WHITE)
    card(d, (80, 470, 1000, 1360), fill=(250, 249, 245), outline=(225, 220, 205), r=30)
    d.text((130, 510), "Claude", font=font("Black", 48), fill=(205, 110, 70))
    msg = "Sumá las ventas de marzo, solo del vendedor Pérez. Fecha en A, vendedor en B, monto en C."
    n = int(len(msg) * min(1.0, max(0.0, t / max(0.8, DURS[1] * 0.75))))
    d.rounded_rectangle((240, 620, 960, 1000), 28, fill=(232, 226, 210))
    f = font("Medium", 44)
    for i, ln in enumerate(wrap(d, msg[:n], f, 660)):
        d.text((280, 650 + i * 60), ln, font=f, fill=(40, 40, 40))
    if n >= len(msg):
        p = prog(t, DURS[1] * 0.8, 0.3)
        d.ellipse((130, 1080, 170, 1120), fill=mix((205, 110, 70), p))
        d.text((190, 1078), "Pensando…", font=font("Medium", 40), fill=mix((120, 120, 120), p))


FORM = '=SUMAR.SI.CONJUNTO(C:C;B:B;"Pérez";A:A;">="&FECHA(2026;3;1);A:A;"<"&FECHA(2026;4;1))'


def s3(im, d, t):
    sheet(d, 100, 330, hl=[0, 2, 4])
    card(d, (60, 1000, 1020, 1260), fill=(255, 255, 255), outline=GREEN, r=16, width=4)
    d.text((90, 1020), "fx", font=font("Bold", 38), fill=(120, 130, 150))
    n = int(len(FORM) * min(1.0, max(0.0, t / max(0.6, DURS[2] * 0.55))))
    f = font("Medium", 36)
    for i, ln in enumerate(wrap(d, FORM[:n].replace(";", "; "), f, 830)):
        d.text((160, 1020 + i * 50), ln, font=f, fill=(30, 40, 60))
    p = prog(t, DURS[2] * 0.6, 0.35)
    if p > 0:
        d.rounded_rectangle((260, 1300, 820, 1420), 30, fill=mix(GREEN, p))
        ctext(d, 1318, "Total: $ 48.300", font("Black", 62), mix(BG, p), 260, 820)


PROMPT = ("Tengo una planilla: [QUÉ HAY EN CADA COLUMNA]. Dame la fórmula de Excel en español para "
          "[LO QUE NECESITÁS]. Explicámela en una línea.")


def s4(im, d, t):
    ctext(d, 330, "EL TRUCO", font("Black", 84), AMBER)
    card(d, (80, 470, 1000, 1380), fill=CARD, outline=AMBER, r=26, width=4)
    d.text((120, 505), "Prompt", font=font("ExtraBold", 42), fill=AMBER)
    n = int(len(PROMPT) * min(1.0, max(0.0, t / max(0.6, DURS[3] * 0.7))))
    f = font("Medium", 46)
    for i, ln in enumerate(wrap(d, PROMPT[:n], f, 820)):
        d.text((120, 590 + i * 66), ln, font=f, fill=WHITE)


def s5(im, d, t):
    ctext(d, 420, "COMENTÁ", font("Black", 130), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 580, "GUIA", font("Black", int(220 * pulse)), YEL)
    ctext(d, 860, "y te mando la guía gratis", font("Bold", 58), WHITE)
    ctext(d, 945, "con 10 tareas más", font("Medium", 50), MUTED)
    by = 1110 + int(30 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 80, by), (cx + 80, by), (cx, by + 110)], fill=YEL)
    p = prog(t, 0.8, 0.4)
    if p > 0:
        ctext(d, 1300, f"Seguime para la parte {PART + 1}", font("Bold", 52), mix(GREEN, p))



# ---------- generic helpers for parts 2+ ----------

def stamp(d, t):
    if t < 1.4:
        s = 1 + 0.15 * (1 - prog(t, 0, 0.3))
        f = font("Black", int(110 * s))
        d.rounded_rectangle((70, 560, W - 70, 860), 40, fill=YEL)
        ctext(d, 610, "GUARDÁ", f, BG)
        ctext(d, 610 + int(120 * s), "ESTE VIDEO", f, BG)


def chat_scene(title, msg, attach=None):
    def fn(im, d, t):
        ctext(d, 330, title, font("Black", 64), WHITE)
        card(d, (80, 470, 1000, 1360), fill=(250, 249, 245), outline=(225, 220, 205), r=30)
        d.text((130, 510), "Claude", font=font("Black", 48), fill=(205, 110, 70))
        y0 = 620
        if attach:
            d.rounded_rectangle((420, 600, 960, 700), 20, fill=(222, 214, 194))
            d.text((450, 625), attach, font=font("Bold", 40), fill=(80, 70, 50))
            y0 = 730
        n = int(len(msg) * min(1.0, max(0.0, t / max(0.8, DURS[1] * 0.75))))
        f = font("Medium", 44)
        lines = wrap(d, msg, f, 660)
        d.rounded_rectangle((240, y0, 960, y0 + 60 + 60 * len(lines)), 28, fill=(232, 226, 210))
        for i, ln in enumerate(wrap(d, msg[:n], f, 660)):
            d.text((280, y0 + 30 + i * 60), ln, font=f, fill=(40, 40, 40))
        if n >= len(msg):
            p = prog(t, DURS[1] * 0.8, 0.3)
            yy = y0 + 110 + 60 * len(lines)
            d.ellipse((130, yy, 170, yy + 40), fill=mix((205, 110, 70), p))
            d.text((190, yy - 2), "Pensando…", font=font("Medium", 40), fill=mix((120, 120, 120), p))
    return fn


def prompt_scene(prompt):
    def fn(im, d, t):
        ctext(d, 330, "EL TRUCO", font("Black", 84), AMBER)
        card(d, (80, 470, 1000, 1380), fill=CARD, outline=AMBER, r=26, width=4)
        d.text((120, 505), "Prompt", font=font("ExtraBold", 42), fill=AMBER)
        n = int(len(prompt) * min(1.0, max(0.0, t / max(0.6, DURS[3] * 0.7))))
        f = font("Medium", 46)
        for i, ln in enumerate(wrap(d, prompt[:n], f, 820)):
            d.text((120, 590 + i * 66), ln, font=f, fill=WHITE)
    return fn


def reveal_lines(d, t, dur, items, y0, x0=120, f=None, gap=118, color=(40, 50, 70), marks=None):
    f = f or font("Medium", 40)
    for i, txt in enumerate(items):
        p = prog(t, 0.2 + i * dur * 0.13, 0.25)
        if p <= 0:
            continue
        yy = y0 + i * gap
        for j, ln in enumerate(wrap(d, txt, f, 760)):
            d.text((x0 + 40, yy + j * 48), ln, font=f, fill=mix(color, p))
        if marks and marks[i]:
            d.text((x0 - 10, yy - 4), "★", font=font("Black", 46), fill=mix((230, 170, 0), p))
        else:
            d.ellipse((x0, yy + 14, x0 + 18, yy + 32), fill=mix((120, 130, 150), p))


# ---------- Parte 2: resumir 40 mails ----------
MAILS = [("RRHH", "Recordatorio: cargar horas"), ("Proveedor X", "Factura 4471 vencida"), ("Marta", "RE: RE: RE: reunión jueves"),
         ("Newsletter", "10 tips de productividad"), ("Cliente Sosa", "¿Llegó el pedido?"), ("Sistemas", "Cambio de contraseña"),
         ("Jefe", "Necesito el informe HOY"), ("Marketing", "Fotos del evento")]


def p2s1(im, d, t):
    card(d, (60, 300, 1020, 1400), fill=(255, 255, 255), outline=(210, 215, 225), r=24)
    d.text((100, 330), "Bandeja de entrada", font=font("Black", 50), fill=(40, 50, 70))
    d.rounded_rectangle((760, 330, 990, 400), 35, fill=RED)
    n = int(min(40, 3 + t * 30))
    ctext(d, 338, f"{n} sin leer", font("Black", 40), WHITE, 760, 990)
    for i, (who, subj) in enumerate(MAILS):
        yy = 440 + i * 118
        d.line((90, yy - 10, 990, yy - 10), fill=(230, 232, 238), width=2)
        d.ellipse((100, yy + 20, 124, yy + 44), fill=(40, 110, 230))
        d.text((150, yy), who, font=font("Bold", 40), fill=(30, 40, 60))
        d.text((150, yy + 50), subj, font=font("Medium", 36), fill=(110, 120, 140))
    stamp(d, t)


SUM = ["Jefe: quiere el informe hoy, antes de las 17.", "Proveedor X: la factura 4471 vence el lunes.",
       "Cliente Sosa pregunta por su pedido.", "Marta movió la reunión al jueves 10:00.",
       "El resto (24 mails): avisos y newsletters, se pueden ignorar."]


def p2s3(im, d, t):
    card(d, (60, 330, 1020, 1300), fill=(255, 255, 255), outline=GREEN, r=24, width=4)
    d.text((110, 365), "Resumen de 40 mails", font=font("Black", 50), fill=(30, 40, 60))
    reveal_lines(d, t, DURS[2], SUM, 480, gap=150, f=font("Medium", 42), marks=[1, 1, 1, 0, 0])
    p = prog(t, DURS[2] * 0.7, 0.3)
    if p > 0:
        d.rounded_rectangle((210, 1340, 870, 1450), 30, fill=mix(GREEN, p))
        ctext(d, 1358, "40 mails → 5 renglones", font("Black", 54), mix(BG, p), 210, 870)


P2_PROMPT = ("Te pego mis mails sin leer. Resumilos en 5 renglones: qué es urgente, qué puedo ignorar y a quién "
             "contesto primero. Marcá con ★ lo que necesita respuesta hoy.")

# ---------- Parte 3: cliente enojado ----------
ANGRY = "¡¡Es la TERCERA vez que les escribo!! El pedido no llegó y nadie me contesta. INACEPTABLE. Quiero mi plata ya."


def p3s1(im, d, t):
    card(d, (60, 330, 1020, 1250), fill=(255, 255, 255), outline=RED, r=24, width=5)
    d.text((110, 365), "De: Cliente Sosa", font=font("Bold", 42), fill=(30, 40, 60))
    d.text((110, 425), "Asunto: ¡¡RECLAMO!!", font=font("Black", 44), fill=RED)
    f = font("Medium", 46)
    for i, ln in enumerate(wrap(d, ANGRY, f, 840)):
        d.text((110, 530 + i * 66), ln, font=f, fill=(40, 40, 40))
    p = prog(t, 1.5, 0.3)
    if p > 0:
        sh = int(8 * abs(((t * 8) % 2) - 1))
        d.rounded_rectangle((330 + sh, 1300, 750 + sh, 1410), 30, fill=mix(RED, p))
        ctext(d, 1318, "CLIENTE FURIOSO", font("Black", 46), mix(WHITE, p), 330 + sh, 750 + sh)
    stamp(d, t)


REPLY = ("Hola, Sr. Sosa. Tiene razón: tendríamos que haberle contestado antes, le pido disculpas. "
         "Su pedido salió tarde por un error nuestro. Llega el jueves y le devolvemos el envío. "
         "Le escribo yo mismo el jueves para confirmar.")


def p3s3(im, d, t):
    card(d, (60, 330, 1020, 1300), fill=(255, 255, 255), outline=GREEN, r=24, width=4)
    d.text((110, 365), "Respuesta", font=font("Black", 50), fill=(30, 40, 60))
    n = int(len(REPLY) * min(1.0, max(0.0, t / max(0.6, DURS[2] * 0.7))))
    f = font("Medium", 42)
    for i, ln in enumerate(wrap(d, REPLY[:n], f, 840)):
        d.text((110, 460 + i * 60), ln, font=f, fill=(40, 50, 70))
    p = prog(t, DURS[2] * 0.75, 0.3)
    if p > 0:
        d.rounded_rectangle((180, 1340, 900, 1450), 30, fill=mix(GREEN, p))
        ctext(d, 1358, "Disculpa + causa + fecha", font("Black", 52), mix(BG, p), 180, 900)


P3_PROMPT = ("Un cliente me escribió enojado (te lo pego). Puedo ofrecer [LO QUE PODÉS DAR]. Escribí una respuesta "
             "corta: disculpa, causa y solución con fecha. Sin frases de robot como 'lamentamos los inconvenientes'.")

# ---------- Parte 4: acta desde el pizarrón ----------


def p4s1(im, d, t):
    d.rounded_rectangle((50, 320, 1030, 1300), 20, fill=(248, 250, 248), outline=(150, 155, 160), width=12)
    import math
    blue, red, grn = (30, 80, 200), (200, 40, 40), (20, 130, 60)
    items = [("Lanzamiento → 15/12?", blue, 120, 380, -3), ("Ana: presupuesto", red, 140, 520, 2),
             ("Web nueva — Leo", grn, 160, 660, -2), ("¿¿proveedor??", red, 520, 800, 6),
             ("mail clientes viernes", blue, 130, 940, -1), ("OK ✓ precio", grn, 600, 1100, 4)]
    for i, (txt, c, x, y, ang) in enumerate(items):
        p = prog(t, 0.1 + i * 0.12, 0.2)
        if p <= 0:
            continue
        f = font("Bold", 58)
        w = int(d.textlength(txt, font=f)) + 20
        layer = Image.new("RGBA", (w, 90), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((10, 5), txt, font=f, fill=c + (int(255 * p),))
        layer = layer.rotate(ang, expand=True, resample=Image.BICUBIC)
        im.paste(layer, (x, y), layer)
    d.line((120, 1230, 480, 1180), fill=(30, 80, 200), width=6)
    p = prog(t, DURS[0] * 0.75, 0.25)
    if p > 0:
        d.rounded_rectangle((330, 1330, 750, 1440), 30, fill=mix(RED, p))
        ctext(d, 1348, "¿Quién anotó?", font("Black", 52), mix(WHITE, p), 330, 750)
    stamp(d, t)


ACTA = [("Decisión", "Lanzamiento el 15/12", "—", "—"), ("Tarea", "Presupuesto", "Ana", "lun"),
        ("Tarea", "Web nueva", "Leo", "10/12"), ("Tarea", "Mail a clientes", "Vos", "vie"),
        ("Duda", "¿Qué proveedor?", "—", "No se lee")]


def p4s3(im, d, t):
    d.text((90, 330), "Acta de reunión", font=font("Black", 60), fill=WHITE)
    cols = [("Tipo", 190), ("Qué", 380), ("Quién", 160), ("Cuándo", 190)]
    x0, y0, rh = 40, 440, 120
    x = x0
    for name, w in cols:
        d.rectangle((x, y0, x + w, y0 + 90), fill=(40, 60, 100), outline=(70, 90, 130))
        ctext(d, y0 + 22, name, font("Bold", 40), WHITE, x, x + w)
        x += w
    for i, row in enumerate(ACTA):
        p = prog(t, 0.2 + i * DURS[2] * 0.12, 0.25)
        if p <= 0:
            continue
        yy = y0 + 90 + i * rh
        x = x0
        for j, (name, w) in enumerate(cols):
            fill = (255, 243, 196) if row[0] == "Duda" else (255, 255, 255)
            d.rectangle((x, yy, x + w, yy + rh), fill=mix(fill, p), outline=mix((200, 205, 215), p))
            f = font("Bold" if j == 0 else "Medium", 36)
            ctext(d, yy + 38, row[j], f, mix((40, 50, 70), p), x + 6, x + w - 6)
            x += w
    p = prog(t, DURS[2] * 0.8, 0.3)
    if p > 0:
        d.rounded_rectangle((180, 1300, 900, 1410), 30, fill=mix(GREEN, p))
        ctext(d, 1318, "Foto → acta en 10 segundos", font("Black", 50), mix(BG, p), 180, 900)


P4_PROMPT = ("Esta es la foto del pizarrón de la reunión. Armá el acta en una tabla: decisiones, tareas, quién y para "
             "cuándo. Si algo no se lee, marcalo como duda: no inventes.")


# ---------- Parte 5: nota de voz -> mail ----------
import math as _m


def p5s1(im, d, t):
    card(d, (80, 420, 1000, 760), fill=(37, 211, 102), r=40)
    d.ellipse((120, 500, 260, 640), fill=(255, 255, 255))
    d.polygon([(175, 535), (175, 605), (230, 570)], fill=(37, 211, 102))
    for i in range(26):
        h = 20 + 70 * abs(_m.sin(i * 0.9 + t * 6))
        x = 300 + i * 24
        d.rounded_rectangle((x, 570 - h / 2, x + 12, 570 + h / 2), 6, fill=(255, 255, 255))
    d.text((300, 660), "3:12", font=font("Bold", 48), fill=(255, 255, 255))
    p = prog(t, 1.4, 0.3)
    if p > 0:
        d.rounded_rectangle((200, 900, 880, 1020), 30, fill=mix(RED, p))
        ctext(d, 918, "3 MIN DE AUDIO", font("Black", 64), mix(WHITE, p), 200, 880)
        ctext(d, 1080, "↓", font("Black", 110), mix(YEL, p))
        d.rounded_rectangle((260, 1240, 820, 1360), 30, fill=mix(GREEN, p))
        ctext(d, 1258, "MAIL EN 10 s", font("Black", 64), mix(BG, p), 260, 820)
    stamp(d, t)


MAIL5 = ["Hola Laura:", "Te resumo lo que hablamos:", "1. La entrega pasa al jueves 10.", "2. Falta el OK de compras.",
         "3. Necesito 2 personas más.", "¿Me confirmás el punto 2 hoy?", "Gracias, Javi"]


def p5s3(im, d, t):
    card(d, (60, 330, 1020, 1300), fill=(255, 255, 255), outline=GREEN, r=24, width=4)
    d.text((110, 365), "Asunto: Entrega del proyecto", font=font("Black", 44), fill=(30, 40, 60))
    for i, ln in enumerate(MAIL5):
        p = prog(t, 0.15 + i * DURS[2] * 0.09, 0.2)
        if p > 0:
            f = font("Bold" if i in (0, 5) else "Medium", 44)
            d.text((110, 470 + i * 105), ln, font=f, fill=mix((40, 50, 70) if i != 5 else (200, 60, 40), p))


P5_PROMPT = ("Te paso una nota de voz. Convertila en un mail para [A QUIÉN], tono [FORMAL / CERCANO]: saludo, "
             "máximo 3 puntos y qué necesito que me respondan.")

# ---------- Parte 6: mail al inglés formal ----------
BAD6 = "Dear boss, I write you for say that the report is delay because we have many problems with the datas."


def p6s1(im, d, t):
    card(d, (60, 360, 1020, 1150), fill=(255, 255, 255), outline=(210, 215, 225), r=24)
    d.text((110, 395), "Para: CEO (Londres)", font=font("Bold", 42), fill=(30, 40, 60))
    f = font("Medium", 48)
    y = 500
    for ln in wrap(d, BAD6, f, 840):
        d.text((110, y), ln, font=f, fill=(40, 40, 40))
        w_ = d.textlength(ln, font=f)
        for x in range(110, int(110 + w_), 18):
            d.line((x, y + 62, x + 9, y + 68), fill=RED, width=3)
            d.line((x + 9, y + 68, x + 18, y + 62), fill=RED, width=3)
        y += 80
    p = prog(t, 1.5, 0.3)
    if p > 0:
        d.rounded_rectangle((250, 1220, 830, 1330), 30, fill=mix(RED, p))
        ctext(d, 1238, "Inglés de colegio", font("Black", 58), mix(WHITE, p), 250, 830)
    stamp(d, t)


GOOD6 = ("Dear Mr. Collins, I am writing to let you know that the report will be delayed until Thursday, "
         "as we are resolving some data issues. I will keep you updated. Kind regards, Javier")


def p6s3(im, d, t):
    card(d, (60, 330, 1020, 1300), fill=(255, 255, 255), outline=GREEN, r=24, width=4)
    d.text((110, 365), "Listo para mandar", font=font("Black", 50), fill=(30, 40, 60))
    n = int(len(GOOD6) * min(1.0, max(0.0, t / max(0.6, DURS[2] * 0.75))))
    f = font("Medium", 46)
    for i, ln in enumerate(wrap(d, GOOD6[:n], f, 840)):
        d.text((110, 470 + i * 66), ln, font=f, fill=(40, 50, 70))
    p = prog(t, DURS[2] * 0.8, 0.3)
    if p > 0:
        d.rounded_rectangle((250, 1340, 830, 1450), 30, fill=mix(GREEN, p))
        ctext(d, 1358, "Inglés formal ✓", font("Black", 56), mix(BG, p), 250, 830)


P6_PROMPT = ("Pasá este mail a inglés formal, listo para mandar: [TU TEXTO EN CASTELLANO]. Después explicame en "
             "castellano qué dice cada párrafo.")

# ---------- Parte 7: planificar la semana ----------
TASKS7 = ["Informe mensual", "Llamar a Gómez", "Presupuesto 2027", "Revisar contratos", "Mail a proveedores",
          "Reunión de equipo", "Capacitación", "Pagar facturas", "Actualizar web", "Encuesta clientes", "Inventario"]


def p7s1(im, d, t):
    n = int(min(22, 4 + t * 22))
    d.rounded_rectangle((300, 330, 780, 440), 40, fill=RED)
    ctext(d, 345, f"{n} PENDIENTES", font("Black", 56), WHITE, 300, 780)
    for i, task in enumerate(TASKS7):
        col, row = i % 2, i // 2
        x, y = 70 + col * 480, 490 + row * 120
        p = prog(t, i * 0.08, 0.15)
        if p > 0:
            d.rounded_rectangle((x, y, x + 450, y + 95), 16, fill=mix((255, 249, 196), p))
            d.text((x + 25, y + 26), task, font=font("Bold", 38), fill=mix((60, 50, 20), p))
    stamp(d, t)


DAYS7 = [("Lun", ["Pagar facturas", "Informe mensual"]), ("Mar", ["Llamar a Gómez", "Presupuesto 2027"]),
         ("Mié", ["Reunión de equipo", "Contratos"]), ("Jue", ["Proveedores", "Hueco libre"]),
         ("Vie", ["Web", "Cierre semana"])]


def p7s3(im, d, t):
    d.text((90, 330), "Tu semana", font=font("Black", 60), fill=WHITE)
    for i, (day, items) in enumerate(DAYS7):
        p = prog(t, 0.15 + i * DURS[2] * 0.12, 0.25)
        if p <= 0:
            continue
        y = 440 + i * 175
        d.rounded_rectangle((60, y, 220, y + 150), 20, fill=mix((40, 60, 100), p))
        ctext(d, y + 50, day, font("Black", 50), mix(WHITE, p), 60, 220)
        for j, it in enumerate(items):
            x = 240 + j * 390
            urgent = j == 0 and i < 2
            fill = (255, 220, 220) if urgent else ((220, 245, 225) if it == "Hueco libre" else (255, 255, 255))
            d.rounded_rectangle((x, y, x + 370, y + 150), 20, fill=mix(fill, p))
            for k, ln in enumerate(wrap(d, it, font("Bold", 38), 330)):
                d.text((x + 20, y + 30 + k * 48), ln, font=font("Bold", 38), fill=mix((40, 50, 70), p))


P7_PROMPT = ("Estas son mis tareas pendientes y mi agenda de la semana. Tengo [X] horas libres reales por día. "
             "Armá un plan día por día: lo urgente primero y bloques para lo importante.")

# ---------- Short suelto: "Pago 200 dólares de IA y lo anoto como sueldos" (26/11) ----------

def robot(d, cx, cy, s=1.0, a=1.0, color=(96, 165, 250)):
    """Robot-empleado simple (cabeza redondeada, ojos, antena). Propio, no copiado."""
    w, h = int(170 * s), int(140 * s)
    d.line((cx, cy - h // 2 - int(38 * s), cx, cy - h // 2), fill=mix(color, a), width=max(3, int(6 * s)))
    d.ellipse((cx - int(14 * s), cy - h // 2 - int(56 * s), cx + int(14 * s), cy - h // 2 - int(28 * s)), fill=mix(YEL, a))
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), int(36 * s), fill=mix(color, a))
    d.rounded_rectangle((cx - int(60 * s), cy - int(36 * s), cx + int(60 * s), cy + int(36 * s)), int(20 * s), fill=mix(BG, a))
    for ex in (-28, 28):
        d.ellipse((cx + int((ex - 12) * s), cy - int(12 * s), cx + int((ex + 12) * s), cy + int(12 * s)), fill=mix(GREEN, a))


def worker_card(d, t, y, name, hour, color):
    card(d, (60, y, 1020, y + 230), fill=CARD, outline=color, r=28, width=4)
    robot(d, 190, y + 125, 0.85, 1.0, color)
    d.text((320, y + 40), name, font=font("Black", 60), fill=WHITE)
    d.rounded_rectangle((320, y + 125, 560, y + 195), 20, fill=mix(color, 0.9))
    d.text((345, y + 133), hour, font=font("Black", 48), fill=BG)
    on = int(t * 2) % 2 == 0
    d.ellipse((900, y + 60, 940, y + 100), fill=GREEN if on else (40, 120, 70))
    d.text((808, y + 120), "activo", font=font("Bold", 38), fill=GREEN)


def v1(im, d, t):
    card(d, (80, 380, 1000, 1360), fill=(255, 255, 255), outline=(210, 215, 225), r=30)
    d.text((130, 420), "Gastos del mes", font=font("Black", 56), fill=(30, 40, 60))
    d.line((130, 510, 950, 510), fill=(225, 228, 235), width=3)
    d.text((130, 560), "IA (Claude y otras)", font=font("Bold", 46), fill=(40, 50, 70))
    d.text((130, 630), "US$ 200 / mes", font=font("Black", 84), fill=(30, 40, 60))
    d.text((130, 800), "Categoría:", font=font("Medium", 42), fill=(110, 120, 140))
    f = font("Black", 92)
    d.text((130, 870), "SOFTWARE", font=f, fill=(150, 155, 165))
    p = prog(t, DURS[0] * 0.45, 0.35)
    if p > 0:
        w_ = d.textlength("SOFTWARE", font=f)
        d.line((120, 930, 120 + (w_ + 20) * p, 930), fill=RED, width=14)
    p2 = prog(t, DURS[0] * 0.7, 0.3)
    if p2 > 0:
        d.rounded_rectangle((130, 1050, 700, 1200), 30, fill=mix((34, 160, 90), p2))
        ctext(d, 1070, "SUELDOS", font("Black", 96), mix(WHITE, p2), 130, 700)
        d.text((740, 1090), "x3", font=font("Black", 80), fill=mix((34, 160, 90), p2))
    stamp(d, t)


VIDS = [("Le pidió a Claude que acelere su wifi", "×429"), ("Repos para no pagar suscripciones", "×25")]


def v2(im, d, t):
    worker_card(d, t, 330, "RADAR", "03:47", (96, 165, 250))
    d.text((90, 620), "Videos que están explotando:", font=font("Bold", 44), fill=MUTED)
    for i, (title, x) in enumerate(VIDS):
        p = prog(t, 0.3 + i * DURS[1] * 0.18, 0.25)
        if p <= 0:
            continue
        y = 720 + i * 260
        card(d, (60, y, 1020, y + 190), fill=mix((255, 255, 255), p), outline=mix((210, 215, 225), p), r=22)
        d.rounded_rectangle((90, y + 30, 250, y + 160), 14, fill=mix((40, 50, 70), p))
        d.polygon([(150, y + 65), (150, y + 125), (200, y + 95)], fill=mix(WHITE, p))
        for j, ln in enumerate(wrap(d, title, font("Bold", 42), 470)):
            d.text((280, y + 40 + j * 52), ln, font=font("Bold", 42), fill=mix((30, 40, 60), p))
        d.rounded_rectangle((790, y + 55, 990, y + 135), 24, fill=mix(RED, p))
        ctext(d, y + 65, x, font("Black", 54), mix(WHITE, p), 790, 990)


NEWS = ["1. Lo nuevo de Claude", "2. Una herramienta gratis", "3. El dato del día"]


def v3(im, d, t):
    worker_card(d, t, 330, "NOVEDADES", "07:41", (245, 181, 68))
    card(d, (60, 620, 1020, 1130), fill=(255, 255, 255), outline=(210, 215, 225), r=24)
    d.text((110, 650), "Guion de hoy", font=font("Black", 50), fill=(30, 40, 60))
    reveal_lines(d, t, DURS[2], NEWS, 760, gap=110, f=font("Medium", 46))
    p = prog(t, DURS[2] * 0.65, 0.3)
    if p > 0:
        d.rounded_rectangle((180, 1180, 900, 1300), 30, fill=mix(GREEN, p))
        ctext(d, 1200, "Programado: 18:00 ✓", font("Black", 58), mix(BG, p), 180, 900)


DAYS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]


def v4(im, d, t):
    worker_card(d, t, 330, "TURNO NOCHE", "23:13", (167, 139, 250))
    d.text((90, 620), "Calendario de publicaciones", font=font("Bold", 44), fill=MUTED)
    for i, day in enumerate(DAYS):
        col, row = i % 4, i // 4
        x, y = 60 + col * 245, 700 + row * 290
        p = prog(t, 0.2 + i * DURS[3] * 0.09, 0.2)
        card(d, (x, y, x + 225, y + 260), fill=(255, 255, 255), outline=(210, 215, 225), r=20)
        ctext(d, y + 20, day, font("Black", 48), (30, 40, 60), x, x + 225)
        if p > 0:
            d.rounded_rectangle((x + 25, y + 100, x + 200, y + 170), 16, fill=mix((34, 160, 90), p))
            ctext(d, y + 110, "19:00", font("Black", 42), mix(WHITE, p), x + 25, x + 200)
            ctext(d, y + 182, "✓ fijado", font("Bold", 34), mix((34, 160, 90), p), x, x + 225)


def v5(im, d, t):
    for i, c in enumerate([(96, 165, 250), (245, 181, 68), (167, 139, 250)]):
        robot(d, 230 + i * 310, 430, 0.8, 1.0, c)
    ctext(d, 560, "Yo solo apruebo ✓", font("Black", 66), GREEN)
    ctext(d, 720, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 860, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 1110, "y te mando 10 tareas", font("Bold", 56), WHITE)
    ctext(d, 1185, "que la IA te hace sola, gratis", font("Medium", 48), MUTED)
    by = 1290 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Parte 8: gráfico desde la planilla (27/11) ----------
SALES8 = [("Ene", 41), ("Feb", 38), ("Mar", 52), ("Abr", 47), ("May", 63), ("Jun", 58)]


def p8s1(im, d, t):
    n = int(min(300, 12 + t * 120))
    d.rounded_rectangle((250, 330, 830, 440), 40, fill=RED)
    ctext(d, 345, f"{n} FILAS", font("Black", 60), WHITE, 250, 830)
    x0, y0, rh = 90, 480, 52
    widths = [90, 200, 260, 250]
    heads = ["#", "Fecha", "Vendedor", "Monto"]
    names = ["Pérez", "Gómez", "Ruiz", "Sosa", "Díaz"]
    off = int(t * 9)
    x = x0
    for w, h in zip(widths, heads):
        d.rectangle((x, y0, x + w, y0 + rh), fill=(225, 230, 238), outline=(200, 205, 215))
        ctext(d, y0 + 10, h, font("ExtraBold", 30), (40, 50, 70), x, x + w)
        x += w
    for i in range(14):
        r_ = i + off + 2
        yy = y0 + (i + 1) * rh
        vals = [str(r_), f"{(r_ * 7) % 28 + 1:02d}/{(r_ // 50) % 6 + 1:02d}", names[r_ % 5], f"{(r_ * 3517) % 90 + 5}.{(r_ * 37) % 10}00"]
        x = x0
        for w, v in zip(widths, vals):
            d.rectangle((x, yy, x + w, yy + rh), fill=(255, 255, 255), outline=(215, 220, 228))
            ctext(d, yy + 10, v, font("Medium", 30), (40, 50, 70), x, x + w)
            x += w
    d.rounded_rectangle((300, 1290, 780, 1390), 30, fill=AMBER)
    ctext(d, 1308, "Reunión en 10 min", font("Black", 46), BG, 300, 780)
    stamp(d, t)


def p8s3(im, d, t):
    d.text((90, 330), "Ventas por mes", font=font("Black", 60), fill=WHITE)
    card(d, (70, 430, 1010, 1130), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    base, top = 1040, 520
    mx = max(v for _, v in SALES8)
    bw, gap = 110, 37
    for i, (m, v) in enumerate(SALES8):
        p = prog(t, 0.1 + i * DURS[2] * 0.06, 0.3)
        x = 130 + i * (bw + gap)
        h = int((base - top - 60) * v / mx * p)
        best = v == mx
        col = (34, 197, 94) if best else (96, 165, 250)
        if h > 0:
            d.rounded_rectangle((x, base - h, x + bw, base), 12, fill=col)
        ctext(d, base + 20, m, font("Bold", 34), (60, 70, 90), x, x + bw)
        if p >= 1:
            ctext(d, base - h - 50, str(v), font("ExtraBold", 34), (40, 50, 70), x, x + bw)
    pb = prog(t, DURS[2] * 0.5, 0.3)
    if pb > 0:
        d.rounded_rectangle((640, 450, 990, 515), 20, fill=mix((34, 197, 94), pb))
        ctext(d, 462, "★ Mejor mes: mayo", font("Black", 34), mix(WHITE, pb), 640, 990)
    pc = prog(t, DURS[2] * 0.62, 0.3)
    if pc > 0:
        card(d, (70, 1170, 1010, 1380), fill=mix(CARD, pc), outline=mix(AMBER, pc), r=22, width=3)
        d.text((110, 1195), "Para la diapositiva:", font=font("ExtraBold", 38), fill=mix(AMBER, pc))
        for k, ln in enumerate(wrap(d, "Mayo fue el mejor mes: +53 % contra enero.", font("Bold", 42), 860)):
            d.text((110, 1255 + k * 54), ln, font=font("Bold", 42), fill=mix(WHITE, pc))


P8_PROMPT = ("Te paso mi planilla de ventas (Excel). Armá un gráfico de barras de ventas por mes, marcá el mejor mes "
             "y decime en una frase qué conclusión tengo que contar en la reunión.")

# ---------- Parte 9: presupuesto desde la lista de precios (27/11) ----------
PRICES9 = [("Silla de oficina", "45.000"), ("Escritorio 120 cm", "98.000"), ("Lámpara LED", "12.500"), ("Archivero 3 cajones", "63.000"),
           ("Pizarra blanca", "21.000"), ("Perchero", "15.800"), ("Mesa de reunión", "210.000"), ("Biblioteca", "74.000"),
           ("Silla fija", "28.500"), ("Cesto", "4.200"), ("Alfombra", "36.000"), ("Cajonera", "52.000")]
QUOTE9 = [("Silla de oficina", 6, 45000), ("Escritorio 120 cm", 3, 98000), ("Lámpara LED", 6, 12500), ("Archivero 3 cajones", 2, 63000)]


def _m(v):
    return "$ " + f"{v:,}".replace(",", ".")


def p9s1(im, d, t):
    n = int(min(40, 3 + t * 14))
    d.rounded_rectangle((200, 330, 880, 440), 40, fill=RED)
    ctext(d, 345, f"{n} PRODUCTOS", font("Black", 60), WHITE, 200, 880)
    x0, y0, rh = 90, 480, 56
    widths = [80, 520, 300]
    heads = ["#", "Producto", "Precio"]
    off = int(t * 2.2)
    x = x0
    for w, h in zip(widths, heads):
        d.rectangle((x, y0, x + w, y0 + rh), fill=(225, 230, 238), outline=(200, 205, 215))
        ctext(d, y0 + 11, h, font("ExtraBold", 32), (40, 50, 70), x, x + w)
        x += w
    for i in range(10):
        k = (i + off) % len(PRICES9)
        yy = y0 + (i + 1) * rh
        vals = [str(i + off + 1), PRICES9[k][0], "$ " + PRICES9[k][1]]
        x = x0
        for j, (w, v) in enumerate(zip(widths, vals)):
            d.rectangle((x, yy, x + w, yy + rh), fill=(255, 255, 255), outline=(215, 220, 228))
            if j == 1:
                d.text((x + 24, yy + 11), v, font=font("Medium", 32), fill=(40, 50, 70))
            else:
                ctext(d, yy + 11, v, font("Medium", 32), (40, 50, 70), x, x + w)
            x += w
    d.rounded_rectangle((290, 1150, 790, 1250), 30, fill=AMBER)
    ctext(d, 1168, "Para mañana", font("Black", 50), BG, 290, 790)
    stamp(d, t)


def p9s3(im, d, t):
    d.text((90, 330), "Presupuesto", font=font("Black", 60), fill=WHITE)
    card(d, (60, 430, 1020, 1120), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    cols = [("Producto", 90, 480), ("Cant.", 480, 590), ("Precio", 590, 790), ("Subtotal", 790, 1000)]
    for name, a, b in cols:
        ctext(d, 460, name, font("ExtraBold", 32), (90, 100, 120), a, b) if name != "Producto" else d.text((a, 460), name, font=font("ExtraBold", 32), fill=(90, 100, 120))
    d.line((80, 515, 1000, 515), fill=(210, 215, 225), width=3)
    total = 0
    for i, (prod, q, pr) in enumerate(QUOTE9):
        p = prog(t, 0.15 + i * DURS[2] * 0.08, 0.3)
        if p <= 0:
            continue
        yy = 545 + i * 105
        c = mix((40, 50, 70), p)
        for ln_i, ln in enumerate(wrap(d, prod, font("Bold", 34), 380)):
            d.text((90, yy + ln_i * 42), ln, font=font("Bold", 34), fill=c)
        ctext(d, yy, str(q), font("Medium", 34), c, 480, 590)
        ctext(d, yy, _m(pr), font("Medium", 32), c, 590, 790)
        ctext(d, yy, _m(q * pr), font("Bold", 32), c, 790, 1000)
        total += q * pr
    pt = prog(t, 0.15 + 4 * DURS[2] * 0.08, 0.3)
    if pt > 0:
        d.rounded_rectangle((520, 990, 1000, 1090), 20, fill=mix((34, 197, 94), pt))
        ctext(d, 1012, "TOTAL " + _m(sum(q * p_ for _, q, p_ in QUOTE9)), font("Black", 44), mix(WHITE, pt), 520, 1000)
    pc = prog(t, DURS[2] * 0.62, 0.3)
    if pc > 0:
        card(d, (60, 1160, 1020, 1380), fill=mix(CARD, pc), outline=mix(AMBER, pc), r=22, width=3)
        d.text((100, 1185), "A confirmar:", font=font("ExtraBold", 38), fill=mix(AMBER, pc))
        d.text((100, 1245), "Monitor 27\" (no está en la lista)", font=font("Bold", 40), fill=mix(WHITE, pc))
        d.text((100, 1305), "Revisá las cuentas en tu planilla", font=font("Medium", 34), fill=mix(MUTED, pc))


P9_PROMPT = ("Te paso mi lista de precios y el pedido del cliente. Armá el presupuesto con producto, cantidad, precio y subtotal, "
             "y el total. Usá solo lo que está en la lista: si algo no está, no inventes, ponelo aparte en 'a confirmar'.")


# ---------- Short suelto: "Mi IA encontró un video 713 veces viral" (27/11) ----------

def r1(im, d, t):
    worker_card(d, t, 330, "RADAR", "03:47", (96, 165, 250))
    p = prog(t, 0.4, 0.35)
    card(d, (60, 620, 1020, 1330), fill=(255, 255, 255), outline=(210, 215, 225), r=30)
    d.text((110, 655), "Reporte de esta madrugada", font=font("Bold", 44), fill=(110, 120, 140))
    d.line((110, 730, 970, 730), fill=(225, 228, 235), width=3)
    d.text((110, 770), "1 video encontrado", font=font("Black", 56), fill=mix((30, 40, 60), p))
    n = int(469900 * prog(t, 0.6, DURS[0] * 0.45))
    d.text((110, 870), f"{n:,}".replace(",", ".") + " vistas", font=font("Black", 74), fill=mix((30, 40, 60), p))
    p2 = prog(t, DURS[0] * 0.55, 0.35)
    if p2 > 0:
        s = 1 + 0.25 * (1 - p2)
        f = font("Black", int(190 * s))
        d.rounded_rectangle((110, 1010, 970, 1290), 40, fill=mix(RED, p2))
        ctext(d, 1030, "×713", f, mix(WHITE, p2), 110, 970)
    stamp(d, t)


R2 = [("Video A", "×713", True), ("Video B", "×35", True), ("Video C", "×2,1", False), ("Video D", "×1,4", False), ("Video E", "×0,9", False)]


def r2(im, d, t):
    ctext(d, 330, "LOS CREADORES QUE SIGO", font("Black", 60), WHITE)
    d.rounded_rectangle((190, 425, 890, 520), 30, fill=YEL)
    ctext(d, 443, "Filtro: ≥ 3× su promedio", font("Black", 50), BG, 190, 890)
    for i, (name, x, ok) in enumerate(R2):
        p = prog(t, 0.2 + i * DURS[1] * 0.1, 0.25)
        if p <= 0:
            continue
        y = 570 + i * 160
        card(d, (60, y, 1020, y + 135), fill=mix((255, 255, 255), p), outline=mix((210, 215, 225), p), r=22)
        d.rounded_rectangle((90, y + 25, 200, y + 110), 14, fill=mix((40, 50, 70), p))
        d.polygon([(130, y + 45), (130, y + 90), (170, y + 67)], fill=mix(WHITE, p))
        d.text((230, y + 35), name, font=font("Bold", 50), fill=mix((30, 40, 60), p))
        d.text((560, y + 30), x, font=font("Black", 62), fill=mix(RED if ok else (150, 155, 165), p))
        pc = prog(t, DURS[1] * 0.6, 0.3)
        if ok and pc > 0:
            d.text((870, y + 25), "✓", font=font("Black", 76), fill=mix((34, 160, 90), pc))
        elif not ok and pc > 0:
            d.line((90, y + 68, 90 + 900 * pc, y + 68), fill=RED, width=10)


R3 = ["Gancho: la primera frase, literal", "Estructura: los 5 pasos del video", "Por qué pegó", "Idea para mi canal"]


def r3(im, d, t):
    ctext(d, 330, "LO BAJA Y LO TRANSCRIBE", font("Black", 60), WHITE)
    card(d, (60, 450, 1020, 1350), fill=(255, 255, 255), outline=(210, 215, 225), r=30)
    d.text((110, 490), "radar-virales.md", font=font("Black", 50), fill=(30, 40, 60))
    d.text((110, 560), "27/11 · 03:47", font=font("Medium", 40), fill=(110, 120, 140))
    d.line((110, 625, 970, 625), fill=(225, 228, 235), width=3)
    for i, txt in enumerate(R3):
        p = prog(t, 0.3 + i * DURS[2] * 0.17, 0.25)
        if p <= 0:
            continue
        y = 670 + i * 165
        head, _, rest = txt.partition(":")
        d.text((110, y), "## " + head, font=font("Black", 52), fill=mix((205, 110, 70), p))
        if rest:
            d.text((140, y + 68), rest.strip(), font=font("Medium", 40), fill=mix((60, 70, 90), p))
        else:
            d.rounded_rectangle((140, y + 80, 140 + int(620 * p), y + 105), 10, fill=mix((220, 225, 235), p))


def r4(im, d, t):
    worker_card(d, t, 330, "VIRAL DEL DÍA", "21:43", (245, 181, 68))
    steps = ["Agarra la mejor idea", "Escribe el guion", "Graba la voz y arma el video"]
    for i, s in enumerate(steps):
        p = prog(t, 0.2 + i * DURS[3] * 0.14, 0.25)
        if p <= 0:
            continue
        y = 630 + i * 110
        d.text((110, y), "✓", font=font("Black", 56), fill=mix(GREEN, p))
        d.text((190, y + 6), s, font=font("Bold", 50), fill=mix(WHITE, p))
    pr = prog(t, DURS[3] * 0.35, DURS[3] * 0.3)
    d.rounded_rectangle((110, 990, 970, 1060), 30, fill=CARD, outline=LINE, width=3)
    if pr > 0:
        d.rounded_rectangle((110, 990, 110 + int(860 * pr), 1060), 30, fill=AMBER)
    ctext(d, 1075, f"Render {int(pr * 100)}%", font("Bold", 42), MUTED)
    p2 = prog(t, DURS[3] * 0.72, 0.3)
    if p2 > 0:
        d.rounded_rectangle((180, 1170, 900, 1300), 34, fill=mix(GREEN, p2))
        ctext(d, 1195, "Yo solo apruebo ✓", font("Black", 62), mix(BG, p2), 180, 900)


def r5(im, d, t):
    for i, c in enumerate([(96, 165, 250), (245, 181, 68)]):
        robot(d, 390 + i * 300, 430, 0.8, 1.0, c)
    ctext(d, 600, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 740, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 990, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 1065, "que la IA te hace sola, gratis", font("Medium", 48), MUTED)
    by = 1200 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Parte 10: resumir un PDF de 80 páginas ----------

def p10s1(im, d, t):
    n = int(min(80, 4 + t * 26))
    d.rounded_rectangle((220, 330, 860, 440), 40, fill=RED)
    ctext(d, 345, f"{n} PÁGINAS", font("Black", 60), WHITE, 220, 860)
    k = min(8, int(t * 4) + 1)
    for i in range(k):
        x0, y0 = 250 + i * 14, 500 + i * 14
        d.rounded_rectangle((x0, y0, x0 + 520, y0 + 600), 16, fill=(255, 255, 255), outline=(200, 205, 215), width=3)
    x0, y0 = 250 + (k - 1) * 14, 500 + (k - 1) * 14
    d.text((x0 + 40, y0 + 40), "Informe anual", font=font("Black", 44), fill=(30, 40, 60))
    d.text((x0 + 40, y0 + 100), "de proveedores", font=font("Bold", 36), fill=(110, 120, 140))
    for j in range(9):
        w = 440 if j % 3 else 330
        d.rounded_rectangle((x0 + 40, y0 + 180 + j * 42, x0 + 40 + w, y0 + 198 + j * 42), 9, fill=(225, 230, 238))
    d.text((x0 + 380, y0 + 545), f"pág. {n}", font=font("Medium", 30), fill=(140, 150, 165))
    d.rounded_rectangle((290, 1250, 790, 1350), 30, fill=AMBER)
    ctext(d, 1268, "Para mañana", font("Black", 50), BG, 290, 790)
    stamp(d, t)


P10_SUM = [("De qué se trata", "Renovar o cambiar el proveedor de limpieza", "pág. 3"),
           ("Fecha límite", "El contrato vence el 31/01", "pág. 12"),
           ("Número clave", "El nuevo cotiza 18 % menos", "pág. 34"),
           ("Lo que te toca", "Pedir 2 referencias antes del viernes", "pág. 71")]


def p10s3(im, d, t):
    d.text((90, 330), "Tu carilla", font=font("Black", 60), fill=WHITE)
    card(d, (60, 430, 1020, 1390), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    for i, (head, txt, pg) in enumerate(P10_SUM):
        p = prog(t, 0.15 + i * DURS[2] * 0.12, 0.3)
        if p <= 0:
            continue
        yy = 470 + i * 225
        d.text((110, yy), head.upper(), font=font("ExtraBold", 32), fill=mix((205, 110, 70), p))
        for j, ln in enumerate(wrap(d, txt, font("Bold", 42), 640)):
            d.text((110, yy + 50 + j * 54), ln, font=font("Bold", 42), fill=mix((30, 40, 60), p))
        d.rounded_rectangle((800, yy - 6, 990, yy + 48), 20, fill=mix((255, 243, 196), p))
        ctext(d, yy + 2, pg, font("Bold", 32), mix((120, 90, 0), p), 800, 990)
        if i < len(P10_SUM) - 1:
            d.line((110, yy + 195, 970, yy + 195), fill=mix((230, 233, 240), p), width=2)


P10_PROMPT = ("Resumí este PDF en una carilla para [quién lo lee], que tiene que decidir [qué]. Incluí las fechas, "
              "los números clave y lo que me toca hacer. Al lado de cada dato poné la página. Si algo no está, no lo inventes.")

# ---------- Parte 11: planilla de gastos desde fotos de tickets ----------
TICKETS11 = [("Café Roma", "$ 4.800"), ("Taxi", "$ 9.200"), ("Librería Sur", "$ 3.150"), ("Estac.", "$ 2.500"),
             ("Almuerzo", "$ 12.400"), ("Farmacia", "$ 5.300"), ("Peaje", "$ 1.900"), ("Kiosco", "$ 1.700")]


def p11s1(im, d, t):
    n = int(min(23, 2 + t * 8))
    d.rounded_rectangle((230, 330, 850, 440), 40, fill=RED)
    ctext(d, 345, f"{n} TICKETS", font("Black", 60), WHITE, 230, 850)
    k = min(len(TICKETS11), int(t * 3) + 1)
    pos = [(110, 490, -6), (560, 470, 5), (300, 560, 3), (640, 620, -4), (130, 720, 4), (470, 740, -3), (250, 830, -5), (620, 860, 6)]
    for i in range(k):
        name, amt = TICKETS11[i]
        x0, y0, rot = pos[i]
        tk = Image.new("RGBA", (330, 420), (0, 0, 0, 0))
        td = ImageDraw.Draw(tk)
        td.rectangle((10, 10, 320, 410), fill=(252, 250, 240), outline=(205, 200, 185), width=3)
        for zx in range(10, 320, 20):
            td.polygon([(zx, 410), (zx + 10, 398), (zx + 20, 410)], fill=(0, 0, 0, 0))
        tw = td.textlength(name, font=font("Black", 34))
        td.text(((330 - tw) / 2, 40), name, font=font("Black", 34), fill=(40, 40, 40))
        for j in range(5):
            w = 230 if j % 2 else 180
            td.rounded_rectangle((50, 110 + j * 40, 50 + w, 124 + j * 40), 6, fill=(215, 212, 200))
        td.line((40, 320, 290, 320), fill=(160, 160, 150), width=2)
        td.text((50, 335), "TOTAL", font=font("Bold", 30), fill=(60, 60, 60))
        aw = td.textlength(amt, font=font("Black", 32))
        td.text((285 - aw, 333), amt, font=font("Black", 32), fill=(30, 30, 30))
        tk = tk.rotate(rot, expand=True, resample=Image.BICUBIC)
        im.paste(tk, (x0, y0), tk)
    d.rounded_rectangle((290, 1345, 790, 1440), 30, fill=AMBER)
    ctext(d, 1362, "Rendición: HOY", font("Black", 50), BG, 290, 790)
    stamp(d, t)


ROWS11 = [("02/11", "Café Roma", "Comida", "4.800", False), ("03/11", "Taxi", "Transporte", "9.200", False),
          ("05/11", "Librería Sur", "Oficina", "3.150", False), ("06/11", "¿?", "—", "¿2.500?", True),
          ("09/11", "Almuerzo cliente", "Comida", "12.400", False), ("12/11", "Peaje", "Transporte", "1.900", False),
          ("14/11", "¿?", "—", "¿1.700?", True)]


def p11s3(im, d, t):
    d.text((90, 330), "Tu planilla", font=font("Black", 60), fill=WHITE)
    card(d, (40, 430, 1040, 1190), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    cols = [("Fecha", 60, 210), ("Comercio", 210, 520), ("Rubro", 520, 780), ("Monto", 780, 1020)]
    for name, a, b in cols:
        ctext(d, 455, name, font("ExtraBold", 32), (90, 100, 120), a, b)
    d.line((60, 510, 1020, 510), fill=(210, 215, 225), width=3)
    show_marks = prog(t, DURS[2] * 0.55, 0.3)
    for i, (fe, co, ru, mo, bad) in enumerate(ROWS11):
        p = prog(t, 0.15 + i * DURS[2] * 0.06, 0.25)
        if p <= 0:
            continue
        yy = 525 + i * 80
        if bad and show_marks > 0:
            d.rectangle((50, yy - 6, 1030, yy + 66), fill=mix((255, 243, 196), show_marks))
        c = mix((40, 50, 70), p)
        ctext(d, yy + 10, fe, font("Medium", 32), c, 60, 210)
        ctext(d, yy + 10, co, font("Bold", 32), c, 210, 520)
        ctext(d, yy + 10, ru, font("Medium", 32), c, 520, 780)
        ctext(d, yy + 10, "$ " + mo, font("Bold", 32), c, 780, 1020)
    pt = prog(t, 0.15 + 7 * DURS[2] * 0.06, 0.3)
    if pt > 0:
        ctext(d, 1095, "… 23 tickets", font("Medium", 32), mix((120, 130, 150), pt), 60, 520)
        d.rounded_rectangle((540, 1080, 1020, 1170), 20, fill=mix((34, 197, 94), pt))
        ctext(d, 1098, "TOTAL $ 87.450", font("Black", 44), mix(WHITE, pt), 540, 1020)
    if show_marks > 0:
        card(d, (40, 1230, 1040, 1420), fill=mix(CARD, show_marks), outline=mix(AMBER, show_marks), r=22, width=3)
        d.text((80, 1255), "A revisar: 2 tickets borrosos", font=font("ExtraBold", 40), fill=mix(AMBER, show_marks))
        d.text((80, 1320), "Mirá solo esos contra la foto", font=font("Medium", 36), fill=mix(WHITE, show_marks))


P11_PROMPT = ("Te paso las fotos de mis tickets. Armá una planilla con fecha, comercio, rubro y monto, y sumá el total. "
              "Si un ticket no se lee bien, no adivines: marcalo como 'a revisar'.")


# ---------- Short suelto: "Claude me armó un sitio con 21 tareas (hosting: 0 dólares)" (28/11) ----------
W_TASKS = ["Informe → diapositivas", "Plantillas de WhatsApp", "Manual de la tarea", "Mensaje diario n8n", "Formulario → planilla",
           "Fórmulas de Excel", "Resumir 40 mails", "Cliente enojado", "Acta del pizarrón", "Nota de voz → mail",
           "Mail en inglés", "Planificar la semana", "Tareas programadas", "Resumir un PDF", "Gastos desde tickets",
           "Reunión difícil", "Descripción de puesto", "Presupuesto", "Gráfico desde Excel", "Radar de virales", "Un sitio gratis",
           "Videos de noche", "Revisar un contrato", "Licitación", "Revisar el audio", "Informe del mes", "Cronograma"]


def browser(d, y0, y1, url):
    card(d, (50, y0, 1030, y1), fill=(250, 250, 252), outline=(200, 205, 215), r=26)
    d.rounded_rectangle((50, y0, 1030, y0 + 90), 26, fill=(228, 232, 240))
    d.rectangle((50, y0 + 60, 1030, y0 + 90), fill=(228, 232, 240))
    for i, c in enumerate([(239, 68, 68), (245, 181, 68), (34, 197, 94)]):
        d.ellipse((85 + i * 45, y0 + 30, 113 + i * 45, y0 + 58), fill=c)
    d.rounded_rectangle((240, y0 + 20, 1000, y0 + 70), 22, fill=(255, 255, 255))
    d.text((265, y0 + 27), url, font=font("Medium", 32), fill=(80, 90, 110))


def tile(d, x, y, n, txt, a=1.0, new=False):
    col = (205, 110, 70) if new else (40, 50, 70)
    d.rounded_rectangle((x, y, x + 280, y + 120), 16, fill=mix((255, 255, 255), a), outline=mix((205, 110, 70) if new else (215, 220, 230), a), width=4 if new else 2)
    d.text((x + 18, y + 12), f"#{n}", font=font("Black", 36), fill=mix((205, 110, 70), a))
    for j, ln in enumerate(wrap(d, txt, font("Bold", 26), 245)[:2]):
        d.text((x + 18, y + 56 + j * 30), ln, font=font("Bold", 26), fill=mix(col, a))


def w1(im, d, t):
    browser(d, 300, 1440, "javierravel.github.io/tareas-ia")
    d.text((100, 420), "Tareas con IA", font=font("Black", 64), fill=(30, 40, 60))
    k = int(min(21, 1 + t * 21 / max(1.0, DURS[0] * 0.55)))
    for i in range(k):
        col, row = i % 3, i // 3
        tile(d, 85 + col * 310, 520 + row * 132, i + 1, W_TASKS[i])
    p = prog(t, DURS[0] * 0.6, 0.35)
    if p > 0:
        s = 1 + 0.2 * (1 - p)
        d.rounded_rectangle((150, 1180, 930, 1400), 40, fill=mix((34, 160, 90), p))
        ctext(d, 1195, "Hosting", font("Bold", 56), mix(WHITE, p), 150, 930)
        ctext(d, 1260, "US$ 0", font("Black", int(110 * s)), mix(WHITE, p), 150, 930)
    stamp(d, t)


def w2(im, d, t):
    browser(d, 300, 1440, "…/tareas-ia/radar-de-videos-virales-con-ia")
    d.text((100, 420), "Tarea #20", font=font("Bold", 40), fill=(205, 110, 70))
    d.text((100, 470), "Radar de videos virales", font=font("Black", 56), fill=(30, 40, 60))
    blocks = [("El problema", (239, 68, 68)), ("El prompt para copiar", (245, 181, 68)), ("El video", (96, 165, 250))]
    for i, (name, c) in enumerate(blocks):
        p = prog(t, 0.3 + i * DURS[1] * 0.2, 0.3)
        y = 580 + i * 270
        d.rounded_rectangle((100, y, 980, y + 240), 22, fill=(255, 255, 255), outline=mix(c, p) if p > 0 else (220, 225, 232), width=6 if p > 0 else 2)
        if i == 2:
            d.rounded_rectangle((130, y + 30, 450, y + 210), 16, fill=(40, 50, 70))
            d.polygon([(265, y + 85), (265, y + 155), (325, y + 120)], fill=WHITE)
        else:
            for j in range(3):
                d.rounded_rectangle((130, y + 100 + j * 40, 130 + [700, 620, 460][j], y + 118 + j * 40), 9, fill=(225, 228, 235))
        if p > 0:
            d.rounded_rectangle((490 if i == 2 else 130, y + 25, (490 if i == 2 else 130) + d.textlength(name, font=font("Black", 44)) + 40, y + 85), 18, fill=mix(c, p))
            d.text(((490 if i == 2 else 130) + 20, y + 30), name, font=font("Black", 44), fill=mix(BG, p))


def w3(im, d, t):
    ctext(d, 330, "SIN ESCRIBIR CÓDIGO", font("Black", 66), WHITE)
    card(d, (80, 460, 1000, 1000), fill=(250, 249, 245), outline=(225, 220, 205), r=30)
    d.text((130, 495), "Claude", font=font("Black", 48), fill=(205, 110, 70))
    msg = "Armame un sitio con mis tareas de IA y publicalo gratis en GitHub Pages."
    n = int(len(msg) * min(1.0, max(0.0, t / max(0.8, DURS[2] * 0.45))))
    f = font("Medium", 44)
    lines = wrap(d, msg, f, 640)
    d.rounded_rectangle((240, 600, 960, 660 + 60 * len(lines)), 28, fill=(232, 226, 210))
    for i, ln in enumerate(wrap(d, msg[:n], f, 640)):
        d.text((280, 630 + i * 60), ln, font=f, fill=(40, 40, 40))
    p = prog(t, DURS[2] * 0.55, 0.35)
    if p > 0:
        s = 1 + 0.15 * (1 - p)
        d.rounded_rectangle((120, 1060, 960, 1330), 36, fill=mix((34, 160, 90), p))
        ctext(d, 1085, "Publicado ✓", font("Black", int(90 * s)), mix(WHITE, p), 120, 960)
        ctext(d, 1205, "GitHub Pages · gratis", font("Bold", 56), mix(WHITE, p), 120, 960)


def w4(im, d, t):
    worker_card(d, t, 300, "VIRAL DEL DÍA", "21:43", (245, 181, 68))
    d.text((90, 570), "Video nuevo → página nueva", font=font("Bold", 46), fill=MUTED)
    for i in range(12):
        col, row = i % 3, i // 3
        n = 10 + i
        if n == 21:
            p = prog(t, DURS[3] * 0.35, 0.35)
            if p > 0:
                tile(d, 85 + col * 310, 650 + row * 132, n, W_TASKS[n - 1], p, new=True)
            continue
        tile(d, 85 + col * 310, 650 + row * 132, n, W_TASKS[n - 1])
    p2 = prog(t, DURS[3] * 0.7, 0.3)
    if p2 > 0:
        d.rounded_rectangle((180, 1200, 900, 1330), 34, fill=mix(GREEN, p2))
        ctext(d, 1225, "Yo solo apruebo ✓", font("Black", 62), mix(BG, p2), 180, 900)


def w5(im, d, t):
    ctext(d, 560, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 700, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 950, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 1025, "con su prompt, gratis", font("Medium", 48), MUTED)
    by = 1160 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Parte 12: preparar una reunión difícil con el jefe ----------
P12_ITEMS = ["Más tiempo para el proyecto", "Los 3 clientes nuevos que cerré", "Las horas extra de octubre",
             "Un cambio de tareas", "Los números del trimestre", "La capacitación que pedí"]


def p12s1(im, d, t):
    card(d, (90, 320, 990, 520), fill=(255, 255, 255), outline=(200, 205, 215), r=26)
    d.rounded_rectangle((90, 320, 990, 395), 26, fill=RED)
    d.rectangle((90, 365, 990, 395), fill=RED)
    ctext(d, 330, "MAÑANA · 10:00", font("Black", 46), WHITE, 90, 990)
    ctext(d, 420, "Reunión con tu jefe", font("ExtraBold", 54), (40, 50, 70), 90, 990)
    n = max(1, 10 - int(t * 0.8))
    d.rounded_rectangle((330, 560, 750, 690), 40, fill=AMBER)
    ctext(d, 582, f"{n} MIN", font("Black", 72), BG, 330, 750)
    d.text((110, 740), "Lo que querías decir:", font=font("Bold", 44), fill=MUTED)
    for i, txt in enumerate(P12_ITEMS):
        yy = 820 + i * 90
        p = prog(t, 0.1 + i * 0.25, 0.25)
        if p <= 0:
            continue
        gone = i % 2 == 1 and t > DURS[0] * 0.55
        f = font("Medium", 44)
        c = mix((110, 115, 130), p) if gone else mix(WHITE, p)
        d.ellipse((120, yy + 16, 140, yy + 36), fill=c)
        d.text((165, yy), txt, font=f, fill=c)
        if gone:
            g = prog(t, DURS[0] * 0.55 + (i // 2) * 0.2, 0.3)
            w = d.textlength(txt, font=f)
            d.line((160, yy + 28, 160 + (w + 10) * g, yy + 28), fill=RED, width=7)
    if t > DURS[0] * 0.7:
        d.rounded_rectangle((250, 1370, 830, 1460), 30, fill=RED)
        ctext(d, 1385, "Te olvidás la mitad", font("Black", 50), WHITE, 250, 830)
    stamp(d, t)


P12_OBJ = ["\"No hay presupuesto\"", "\"Ahora no es el momento\"", "\"¿Y quién hace lo tuyo?\"",
           "\"Todos están igual\"", "\"Volvamos a hablar en marzo\""]


def p12s3(im, d, t):
    d.text((90, 320), "Tu plan", font=font("Black", 60), fill=WHITE)
    card(d, (50, 410, 1030, 560), fill=(255, 255, 255), outline=(200, 205, 215), r=22)
    d.text((80, 425), "TU PEDIDO · 1 FRASE", font=font("ExtraBold", 30), fill=(205, 110, 70))
    p = prog(t, 0.1, 0.3)
    d.text((80, 475), "Dos semanas más para el proyecto X.", font=font("Bold", 40), fill=mix((40, 50, 70), p))
    p2 = prog(t, DURS[2] * 0.2, 0.3)
    if p2 > 0:
        card(d, (50, 590, 1030, 800), fill=mix(CARD, p2), outline=mix(LINE, p2), r=22)
        d.text((80, 605), "3 ARGUMENTOS", font=font("ExtraBold", 30), fill=mix(GREEN, p2))
        for i, a in enumerate(["1. Entró un cliente nuevo", "2. Faltan datos de otra área", "3. Lo demás va en fecha"]):
            pp = prog(t, DURS[2] * 0.2 + i * 0.2, 0.25)
            d.text((80, 650 + i * 48), a, font=font("Medium", 36), fill=mix(WHITE, pp))
    p3 = prog(t, DURS[2] * 0.45, 0.3)
    if p3 > 0:
        card(d, (50, 830, 1030, 1420), fill=mix(CARD, p3), outline=mix(AMBER, p3), r=22, width=3)
        d.text((80, 845), "5 OBJECIONES (CON RESPUESTA)", font=font("ExtraBold", 30), fill=mix(AMBER, p3))
        for i, o in enumerate(P12_OBJ):
            pp = prog(t, DURS[2] * 0.45 + i * 0.22, 0.25)
            if pp <= 0:
                continue
            yy = 905 + i * 100
            d.text((80, yy), o, font=font("Bold", 38), fill=mix(WHITE, pp))
            d.text((80, yy + 46), "→ respuesta lista", font=font("Medium", 30), fill=mix(GREEN, pp))


P12_PROMPT = ("Ahora hacé de mi jefe. Sé duro y decime que no. Haceme las objeciones de a una y esperá mi respuesta. "
              "Al final, decime qué respuesta mía sonó débil y cómo decirla mejor.")

# ---------- Parte 13: descripción de puesto para una búsqueda ----------
P13_OLD = ["Manejo de fax y télex", "Excel 2010", "Inglés avanzado (excluyente)", "10 años de experiencia",
           "Disponibilidad full time sábados", "Archivo en papel"]


def p13s1(im, d, t):
    card(d, (80, 320, 1000, 1330), fill=(250, 248, 240), outline=(200, 195, 180), r=18)
    d.text((120, 350), "DESCRIPCIÓN DEL PUESTO", font=font("ExtraBold", 40), fill=(90, 90, 100))
    d.text((120, 410), "Asistente administrativo/a", font=font("Black", 52), fill=(40, 50, 70))
    d.text((120, 480), "Última edición: marzo 2020", font=font("Medium", 38), fill=(140, 120, 90))
    d.line((120, 545, 960, 545), fill=(210, 205, 190), width=3)
    for i, txt in enumerate(P13_OLD):
        yy = 580 + i * 95
        p = prog(t, 0.1 + i * 0.2, 0.25)
        if p <= 0:
            continue
        d.ellipse((125, yy + 16, 145, yy + 36), fill=mix((150, 150, 160), p))
        d.text((170, yy), txt, font=font("Medium", 44), fill=mix((90, 90, 100), p))
    p = prog(t, DURS[0] * 0.45, 0.3)
    if p > 0:
        s = 1 + 0.25 * (1 - p)
        d.rounded_rectangle((200, 1170, 880, 1290), 30, fill=mix(RED, p))
        ctext(d, 1190, "6 AÑOS SIN TOCAR", font("Black", int(60 * min(s, 1.2))), mix(WHITE, p), 200, 880)
    if t > DURS[0] * 0.65:
        d.rounded_rectangle((230, 1350, 850, 1440), 30, fill=AMBER)
        ctext(d, 1363, "Hay que publicar HOY", font("Black", 50), BG, 230, 850)
    stamp(d, t)


P13_TAREAS = ["1. Cargar facturas en el sistema", "2. Responder mails de proveedores", "3. Armar la agenda del equipo",
              "4. Pedir y controlar compras", "5. Preparar reportes mensuales"]
P13_REQ = ["Excel o Google Sheets", "Buena redacción", "Orden con los plazos", "1 año en tareas parecidas"]


def p13s3(im, d, t):
    d.text((90, 320), "Tu aviso", font=font("Black", 60), fill=WHITE)
    p = prog(t, 0.1, 0.3)
    card(d, (50, 410, 1030, 760), fill=mix(CARD, p), outline=mix(GREEN, p), r=22, width=3)
    d.text((80, 425), "5 TAREAS REALES", font=font("ExtraBold", 32), fill=mix(GREEN, p))
    for i, a in enumerate(P13_TAREAS):
        pp = prog(t, 0.2 + i * 0.18, 0.25)
        d.text((80, 478 + i * 54), a, font=font("Medium", 38), fill=mix(WHITE, pp))
    p2 = prog(t, DURS[2] * 0.4, 0.3)
    if p2 > 0:
        card(d, (50, 790, 1030, 1080), fill=mix(CARD, p2), outline=mix(AMBER, p2), r=22, width=3)
        d.text((80, 805), "4 REQUISITOS", font=font("ExtraBold", 32), fill=mix(AMBER, p2))
        for i, a in enumerate(P13_REQ):
            pp = prog(t, DURS[2] * 0.4 + i * 0.18, 0.25)
            d.text((80, 858 + i * 54), "✓ " + a, font=font("Medium", 38), fill=mix(WHITE, pp))
    p3 = prog(t, DURS[2] * 0.7, 0.3)
    if p3 > 0:
        card(d, (50, 1110, 1030, 1400), fill=mix(CARD, p3), outline=mix((96, 165, 250), p3), r=22, width=3)
        d.text((80, 1125), "QUÉ OFRECE LA EMPRESA", font=font("ExtraBold", 32), fill=mix((96, 165, 250), p3))
        for i, a in enumerate(["Lo que vos le pasaste:", "horario, modalidad y beneficios reales"]):
            d.text((80, 1180 + i * 56), a, font=font("Medium", 38), fill=mix(WHITE if i else MUTED, p3))


P13_PROMPT = ("Revisá los requisitos de este aviso y tachá los que no son imprescindibles para hacer bien las 5 tareas. "
              "Explicame por qué sacaste cada uno. No inventes beneficios que no te di.")



# ---------- Short suelto: "Anoche Claude armó 3 videos mientras yo dormía" (29/11) ----------
N_VIDS = [("21:56", "Sitio gratis en GitHub Pages", "00:30"), ("23:53", "Parte 12 · Reunión difícil", "02:30"),
          ("01:58", "Parte 13 · Aviso de empleo", "04:30")]


def moon(d, cx, cy, rr, a=1.0):
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=mix(YEL, a))
    d.ellipse((cx - rr + int(rr * 0.55), cy - rr - int(rr * 0.25), cx + rr + int(rr * 0.55), cy + rr - int(rr * 0.25)), fill=BG)


def n1(im, d, t):
    moon(d, 150, 380, 55)
    d.text((240, 335), "ANOCHE", font=font("Black", 80), fill=WHITE)
    for i, (h, name, slot) in enumerate(N_VIDS):
        p = prog(t, 0.4 + i * DURS[0] * 0.17, 0.3)
        if p <= 0:
            continue
        y = 500 + i * 250
        card(d, (60, y, 1020, y + 220), fill=mix((255, 255, 255), p), outline=mix((210, 215, 225), p), r=26)
        d.rounded_rectangle((90, y + 30, 290, y + 110), 20, fill=mix((40, 50, 70), p))
        ctext(d, y + 40, h, font("Black", 52), mix(WHITE, p), 90, 290)
        for j, ln in enumerate(wrap(d, name, font("Bold", 42), 650)[:2]):
            d.text((320, y + 35 + j * 50), ln, font=font("Bold", 42), fill=mix((30, 40, 60), p))
        pc = prog(t, 0.4 + i * DURS[0] * 0.17 + 0.5, 0.3)
        if pc > 0:
            d.rounded_rectangle((90, y + 135, 560, y + 195), 18, fill=mix((34, 160, 90), pc))
            ctext(d, y + 141, f"→ programado {slot}", font("Black", 38), mix(WHITE, pc), 90, 560)
            d.text((600, y + 141), "YouTube · TikTok", font=font("Bold", 38), fill=mix((110, 120, 140), pc))
    stamp(d, t)


N2_DOC = ["## 2026-11-28", "Lo que más pegó en mi nicho", "### PARA PRODUCIR HOY", "Gancho · 5 frases · prompt"]
N2_GUION = ["1. El gancho, con un número", "2. Qué le pedís a la IA", "3. Qué te devuelve", "4. El truco", "5. Comentá GUIA"]


def n2(im, d, t):
    worker_card(d, t, 300, "RADAR", "03:47", (96, 165, 250))
    card(d, (60, 580, 1020, 900), fill=(255, 255, 255), outline=(210, 215, 225), r=24)
    d.text((100, 600), "radar-virales.md", font=font("Black", 44), fill=(30, 40, 60))
    ph = prog(t, DURS[1] * 0.2, 0.3)
    d.rounded_rectangle((90, 680, 990, 760), 14, fill=mix((255, 243, 150), ph) if ph > 0 else (255, 255, 255))
    d.text((110, 692), "### PARA PRODUCIR HOY", font=font("Black", 46), fill=(205, 110, 70))
    d.text((110, 790), "Gancho · 5 frases · prompt", font=font("Medium", 40), fill=(90, 100, 120))
    pa = prog(t, DURS[1] * 0.4, 0.25)
    if pa > 0:
        cx = W // 2
        d.polygon([(cx - 50, 920), (cx + 50, 920), (cx, 975)], fill=mix(YEL, pa))
    card(d, (60, 990, 1020, 1440), fill=CARD, outline=AMBER, r=24, width=4)
    d.text((100, 1010), "Guion · 24 segundos", font=font("ExtraBold", 42), fill=AMBER)
    for i, ln in enumerate(N2_GUION):
        p = prog(t, DURS[1] * 0.45 + i * DURS[1] * 0.08, 0.2)
        if p > 0:
            d.text((110, 1080 + i * 68), ln, font=font("Medium", 44), fill=mix(WHITE, p))


N3_STEPS = [("Guion", "5 frases"), ("Voz", "5 audios"), ("Escenas", "30 cuadros/s"), ("Revisión", "palabra por palabra")]


def n3(im, d, t):
    ctext(d, 330, "LO ARMA SOLO", font("Black", 76), WHITE)
    for i, (name, sub) in enumerate(N3_STEPS):
        p = prog(t, 0.2 + i * DURS[2] * 0.15, 0.3)
        y = 470 + i * 175
        card(d, (80, y, 1000, y + 150), fill=CARD, outline=mix(GREEN, p) if p > 0 else LINE, r=24, width=4)
        d.text((130, y + 28), name, font=font("Black", 58), fill=WHITE if p > 0 else MUTED)
        d.text((130, y + 98), sub, font=font("Medium", 34), fill=MUTED)
        if p > 0:
            d.text((900, y + 35), "✓", font=font("Black", 72), fill=mix(GREEN, p))
    p2 = prog(t, DURS[2] * 0.72, 0.3)
    if p2 > 0:
        d.rounded_rectangle((140, 1200, 940, 1330), 34, fill=mix(GREEN, p2))
        ctext(d, 1222, "5 de 5 frases ✓", font("Black", 66), mix(BG, p2), 140, 940)


N4_SLOTS = [("00:30", "Sitio gratis"), ("02:30", "Parte 12"), ("04:30", "Parte 13")]


def n4(im, d, t):
    ctext(d, 320, "DOMINGO 29/11", font("Black", 62), WHITE)
    for i, (h, name) in enumerate(N4_SLOTS):
        x = 60 + i * 325
        p = prog(t, 0.2 + i * DURS[3] * 0.1, 0.25)
        card(d, (x, 420, x + 300, 640), fill=(255, 255, 255), outline=(210, 215, 225), r=22)
        ctext(d, 440, h, font("Black", 54), (30, 40, 60), x, x + 300)
        if p > 0:
            d.rounded_rectangle((x + 20, 520, x + 280, 610), 16, fill=mix((34, 160, 90), p))
            ctext(d, 540, name, font("Bold", 36), mix(WHITE, p), x + 20, x + 280)
    browser(d, 700, 1180, "javierravel.github.io/tareas-ia")
    for i in range(6):
        col, row = i % 3, i // 3
        n = 17 + i
        x, y = 85 + col * 310, 830 + row * 150
        if n == 22:
            p = prog(t, DURS[3] * 0.4, 0.35)
            if p > 0:
                tile(d, x, y, n, "Videos de noche", p, new=True)
            continue
        tile(d, x, y, n, W_TASKS[n - 1])
    p2 = prog(t, DURS[3] * 0.68, 0.3)
    if p2 > 0:
        d.rounded_rectangle((140, 1230, 940, 1360), 34, fill=mix(AMBER, p2))
        ctext(d, 1253, "A la mañana: reviso ✓", font("Black", 60), mix(BG, p2), 140, 940)


def n5(im, d, t):
    moon(d, W // 2 - 20, 420, 70)
    ctext(d, 560, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 700, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 950, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 1025, "con su prompt, gratis", font("Medium", 48), MUTED)
    by = 1160 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Parte 14: revisar un contrato antes de firmar ----------
def p14s1(im, d, t):
    n = int(min(12, 1 + t * 5))
    d.rounded_rectangle((150, 330, 930, 440), 40, fill=RED)
    ctext(d, 348, f"CONTRATO · {n} PÁGINAS", font("Black", 52), WHITE, 150, 930)
    k = min(6, int(t * 3) + 1)
    for i in range(k):
        x0, y0 = 250 + i * 14, 500 + i * 14
        d.rounded_rectangle((x0, y0, x0 + 520, y0 + 600), 16, fill=(255, 255, 255), outline=(200, 205, 215), width=3)
    x0, y0 = 250 + (k - 1) * 14, 500 + (k - 1) * 14
    d.text((x0 + 40, y0 + 40), "Contrato de", font=font("Black", 44), fill=(30, 40, 60))
    d.text((x0 + 40, y0 + 100), "servicios", font=font("Bold", 36), fill=(110, 120, 140))
    for j in range(8):
        w = 440 if j % 3 else 330
        d.rounded_rectangle((x0 + 40, y0 + 180 + j * 40, x0 + 40 + w, y0 + 196 + j * 40), 8, fill=(225, 230, 238))
    d.line((x0 + 60, y0 + 530, x0 + 300, y0 + 530), fill=(150, 160, 175), width=3)
    d.text((x0 + 60, y0 + 540), "Firma", font=font("Medium", 28), fill=(140, 150, 165))
    d.text((x0 + 380, y0 + 545), f"pág. {n}", font=font("Medium", 30), fill=(140, 150, 165))
    p = prog(t, DURS[0] * 0.5, 0.3)
    if p > 0:
        d.rounded_rectangle((240, 1250, 840, 1350), 30, fill=mix(AMBER, p))
        ctext(d, 1268, "Firmar: MAÑANA", font("Black", 50), mix(BG, p), 240, 840)
    stamp(d, t)


P14_CL = [("Renovación automática", "Se renueva solo cada año si no avisás", "pág. 3"),
          ("Aviso para cortar", "Hay que avisar con 90 días", "pág. 4"),
          ("Aumentos", "El precio puede subir sin tope", "pág. 5"),
          ("Multa", "Si cortás antes, pagás 3 meses", "pág. 7"),
          ("Jurisdicción", "Un juicio iría a otra ciudad", "pág. 11")]


def p14s3(im, d, t):
    d.text((90, 320), "Para preguntar", font=font("Black", 60), fill=WHITE)
    card(d, (60, 410, 1020, 1330), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    for i, (head, txt, pg) in enumerate(P14_CL):
        p = prog(t, 0.1 + i * DURS[2] * 0.13, 0.3)
        if p <= 0:
            continue
        yy = 440 + i * 176
        d.text((100, yy), "⚠", font=font("Black", 40), fill=mix(AMBER, p))
        d.text((160, yy), head.upper(), font=font("ExtraBold", 34), fill=mix((205, 110, 70), p))
        d.text((160, yy + 50), txt, font=font("Bold", 38), fill=mix((30, 40, 60), p))
        d.rounded_rectangle((820, yy - 6, 990, yy + 46), 20, fill=mix((255, 243, 196), p))
        ctext(d, yy + 2, pg, font("Bold", 32), mix((120, 90, 0), p), 820, 990)
        if i < len(P14_CL) - 1:
            d.line((100, yy + 150, 980, yy + 150), fill=mix((230, 233, 240), p), width=2)
    p = prog(t, DURS[2] * 0.75, 0.3)
    if p > 0:
        d.rounded_rectangle((150, 1360, 930, 1450), 30, fill=mix(RED, p))
        ctext(d, 1375, "No reemplaza a un abogado", font("Black", 46), mix(WHITE, p), 150, 930)


P14_PROMPT = ("Con estas cláusulas, armame las preguntas para llevarle a mi abogado, de la más importante a la menos. "
              "No me digas si firmo o no: eso lo decide un abogado.")


# ---------- Parte 15: responder una licitación ----------

def p15s1(im, d, t):
    n = int(min(30, 1 + t * 12))
    d.rounded_rectangle((150, 330, 930, 440), 40, fill=RED)
    ctext(d, 348, f"LICITACIÓN · {n} PÁGINAS", font("Black", 50), WHITE, 150, 930)
    k = min(6, int(t * 3) + 1)
    for i in range(k):
        x0, y0 = 250 + i * 14, 500 + i * 14
        d.rounded_rectangle((x0, y0, x0 + 520, y0 + 600), 16, fill=(255, 255, 255), outline=(200, 205, 215), width=3)
    x0, y0 = 250 + (k - 1) * 14, 500 + (k - 1) * 14
    d.text((x0 + 40, y0 + 40), "Pliego de", font=font("Black", 44), fill=(30, 40, 60))
    d.text((x0 + 40, y0 + 100), "condiciones", font=font("Bold", 36), fill=(110, 120, 140))
    for j in range(8):
        w = 440 if j % 3 else 330
        d.rounded_rectangle((x0 + 40, y0 + 180 + j * 40, x0 + 40 + w, y0 + 196 + j * 40), 8, fill=(225, 230, 238))
    d.text((x0 + 380, y0 + 545), f"pág. {n}", font=font("Medium", 30), fill=(140, 150, 165))
    p = prog(t, DURS[0] * 0.5, 0.3)
    if p > 0:
        d.rounded_rectangle((240, 1250, 840, 1350), 30, fill=mix(AMBER, p))
        ctext(d, 1268, "Entrega: VIERNES", font("Black", 50), mix(BG, p), 240, 840)
    stamp(d, t)


P15_REQ = [("Certificado de inscripción", "pág. 4", True), ("Balance del último año", "pág. 6", False),
           ("Seguro de responsabilidad", "pág. 9", False), ("3 trabajos parecidos", "pág. 12", True),
           ("Plan de trabajo", "pág. 15", True), ("Equipo y currículums", "pág. 18", True),
           ("Garantía de la oferta", "pág. 22", False)]


def p15s3(im, d, t):
    d.text((90, 320), "Lo que piden", font=font("Black", 60), fill=WHITE)
    d.rounded_rectangle((700, 322, 990, 392), 30, fill=AMBER)
    ctext(d, 332, "18 requisitos", font("Black", 38), BG, 700, 990)
    card(d, (60, 420, 1020, 1330), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    for i, (txt, pg, ok) in enumerate(P15_REQ):
        p = prog(t, 0.1 + i * DURS[2] * 0.09, 0.3)
        if p <= 0:
            continue
        yy = 450 + i * 122
        if ok:
            d.text((95, yy), "✓", font=font("Black", 44), fill=mix((22, 163, 74), p))
        else:
            d.text((95, yy), "✗", font=font("Black", 44), fill=mix((220, 38, 38), p))
        d.text((160, yy + 4), txt, font=font("Bold", 38), fill=mix((30, 40, 60), p))
        d.rounded_rectangle((830, yy - 2, 990, yy + 50), 20, fill=mix((255, 243, 196), p))
        ctext(d, yy + 6, pg, font("Bold", 32), mix((120, 90, 0), p), 830, 990)
        if not ok:
            d.text((160, yy + 56), "TE FALTA", font=font("ExtraBold", 28), fill=mix((220, 38, 38), p))
    d.text((780, 1278), "… y 11 más", font=font("Medium", 34), fill=(140, 150, 165))
    p = prog(t, DURS[2] * 0.75, 0.3)
    if p > 0:
        d.rounded_rectangle((150, 1360, 930, 1450), 30, fill=mix(RED, p))
        ctext(d, 1375, "3 papeles para conseguir", font("Black", 46), mix(WHITE, p), 150, 930)


P15_PROMPT = ("Ahora escribime un borrador de respuesta para cada requisito, en el orden del pliego. "
              "Dejá en blanco los precios y los plazos, y marcame qué dato tengo que completar yo.")


# ---------- Parte 16: informe mensual desde 3 planillas ----------
P16_FILES = [("ventas.xlsx", (22, 163, 74)), ("gastos.xlsx", (220, 38, 38)), ("horas.xlsx", (96, 165, 250))]


def mini_sheet(d, x0, y0, name, color, a=1.0):
    d.rounded_rectangle((x0, y0, x0 + 300, y0 + 380), 18, fill=mix((255, 255, 255), a), outline=mix((200, 205, 215), a), width=3)
    d.rounded_rectangle((x0, y0, x0 + 300, y0 + 70), 18, fill=mix(color, a))
    d.rectangle((x0, y0 + 50, x0 + 300, y0 + 70), fill=mix(color, a))
    ctext(d, y0 + 14, name, font("Bold", 32), mix(WHITE, a), x0, x0 + 300)
    for i in range(6):
        yy = y0 + 90 + i * 46
        for j, w in enumerate((80, 90, 90)):
            xx = x0 + 15 + sum((80, 90, 90)[:j]) + j * 10
            d.rectangle((xx, yy, xx + w, yy + 34), fill=mix((235, 240, 247), a), outline=mix((215, 220, 228), a))


def p16s1(im, d, t):
    d.rounded_rectangle((150, 330, 930, 440), 40, fill=RED)
    ctext(d, 348, "INFORME DEL MES", font("Black", 56), WHITE, 150, 930)
    for i, (nm, col) in enumerate(P16_FILES):
        a = prog(t, 0.2 + i * 0.35, 0.3)
        if a > 0:
            mini_sheet(d, 30 + i * 345, 520 + (i % 2) * 60, nm, col, a)
    p = prog(t, DURS[0] * 0.5, 0.3)
    if p > 0:
        d.rounded_rectangle((200, 1250, 880, 1350), 30, fill=mix(AMBER, p))
        ctext(d, 1268, "3 planillas · 1 informe", font("Black", 50), mix(BG, p), 200, 880)
    stamp(d, t)


P16_KPI = [("Ventas", "$ 4,2 M", "+18 %", (22, 163, 74), "ventas.xlsx · fila 31"),
           ("Gastos", "$ 2,9 M", "+9 %", (220, 38, 38), "gastos.xlsx · fila 58"),
           ("Horas extra", "142 h", "+35 %", (220, 38, 38), "horas.xlsx · fila 12"),
           ("Pedidos", "318", "-6 %", (220, 38, 38), "ventas.xlsx · fila 33")]


def p16s3(im, d, t):
    d.text((90, 320), "Informe · 1 página", font=font("Black", 58), fill=WHITE)
    card(d, (60, 420, 1020, 1330), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    d.text((100, 445), "Lo que más cambió vs. el mes pasado", font=font("ExtraBold", 34), fill=(205, 110, 70))
    for i, (name, val, var, col, src) in enumerate(P16_KPI):
        p = prog(t, 0.2 + i * DURS[2] * 0.14, 0.3)
        if p <= 0:
            continue
        yy = 520 + i * 200
        d.text((100, yy), name.upper(), font=font("ExtraBold", 32), fill=mix((110, 120, 140), p))
        d.text((100, yy + 44), val, font=font("Black", 60), fill=mix((30, 40, 60), p))
        good = var.startswith("+") and name == "Ventas"
        vc = (22, 163, 74) if good else (220, 38, 38)
        d.rounded_rectangle((560, yy + 40, 760, yy + 112), 30, fill=mix(vc, p))
        ctext(d, yy + 50, var, font("Black", 46), mix(WHITE, p), 560, 760)
        d.text((100, yy + 124), src, font=font("Medium", 28), fill=mix((150, 160, 175), p))
        if i < len(P16_KPI) - 1:
            d.line((100, yy + 180, 980, yy + 180), fill=mix((230, 233, 240), p), width=2)
    p = prog(t, DURS[2] * 0.75, 0.3)
    if p > 0:
        d.rounded_rectangle((150, 1360, 930, 1450), 30, fill=mix(AMBER, p))
        ctext(d, 1375, "4 cifras para explicar", font("Black", 46), mix(BG, p), 150, 930)


P16_PROMPT = ("Al lado de cada número del informe poné de qué planilla y de qué fila sale. "
              "Si un número lo calculaste vos, mostrame la cuenta.")


# ---------- Short suelto: "Mi IA escucha sus propios videos y se corrigió sola 7 veces" (30/11) ----------
E_FIXES = [("27/11", "te implicaron", "hicieron el triple"), ("28/11", "apluevo", "reviso y apruebo"),
           ("27/11", "Parterías", "Parte número diez"), ("26/11", "i a", "inteligencia artificial")]


def wave_bars(d, t, x0, y0, w, h, a=1.0, color=None):
    color = color or (96, 165, 250)
    n = 26
    bw = w / n
    for i in range(n):
        v = 0.25 + 0.75 * abs(((t * 3.1 + i * 0.37) % 2) - 1) * (0.5 + 0.5 * abs(((i * 0.61) % 2) - 1))
        bh = max(8, int(h * v))
        x = x0 + i * bw
        d.rounded_rectangle((x + 4, y0 + (h - bh) / 2, x + bw - 4, y0 + (h + bh) / 2), 6, fill=mix(color, a))


def e1(im, d, t):
    ctext(d, 320, "ESCUCHA CADA VIDEO", font("Black", 72), WHITE)
    # phone with the finished video
    card(d, (330, 430, 750, 1030), fill=(255, 255, 255), outline=(210, 215, 225), r=40)
    d.rounded_rectangle((360, 470, 720, 950), 24, fill=(22, 38, 61))
    d.polygon([(500, 640), (500, 780), (610, 710)], fill=YEL)
    ctext(d, 965, "video.mp4", font("Bold", 34), (90, 100, 120), 330, 750)
    p = prog(t, DURS[0] * 0.18, 0.3)
    if p > 0:
        card(d, (80, 1080, 1000, 1240), fill=CARD, outline=mix((96, 165, 250), p), r=26, width=4)
        wave_bars(d, t, 120, 1110, 520, 100, p)
        d.text((680, 1130), "verificando…", font=font("Bold", 42), fill=mix(WHITE, p))
    p2 = prog(t, DURS[0] * 0.55, 0.3)
    if p2 > 0:
        d.rounded_rectangle((110, 1270, 970, 1400), 34, fill=mix(AMBER, p2))
        ctext(d, 1292, "4 noches · 7 correcciones", font("Black", 60), mix(BG, p2), 110, 970)
    stamp(d, t)


E2_WORDS = [("Pone", "Pone"), ("la voz,", "la voz,"), ("arma", "arma"), ("las escenas", "las escenas"), ("y revisa", "y revisa")]


def e2(im, d, t):
    ctext(d, 320, "COMPARA PALABRA X PALABRA", font("Black", 60), WHITE)
    card(d, (60, 430, 530, 1390), fill=(255, 255, 255), outline=(210, 215, 225), r=26)
    card(d, (550, 430, 1020, 1390), fill=(255, 255, 255), outline=(210, 215, 225), r=26)
    ctext(d, 460, "GUION", font("Black", 50), (205, 110, 70), 60, 530)
    ctext(d, 460, "LO QUE SE OYÓ", font("Black", 46), (37, 99, 235), 550, 1020)
    for i, (a_, b_) in enumerate(E2_WORDS):
        y = 570 + i * 150
        d.text((100, y), a_, font=font("Bold", 48), fill=(30, 40, 60))
        p = prog(t, 0.3 + i * DURS[1] * 0.12, 0.25)
        if p > 0:
            d.text((590, y), b_, font=font("Bold", 48), fill=mix((30, 40, 60), p))
            d.text((940, y - 4), "✓", font=font("Black", 56), fill=mix((34, 160, 90), p))


def e3(im, d, t):
    ctext(d, 320, "SI NO COINCIDE…", font("Black", 72), WHITE)
    card(d, (60, 440, 1020, 700), fill=(255, 255, 255), outline=(210, 215, 225), r=26)
    d.text((100, 465), "Guion", font=font("Bold", 36), fill=(110, 120, 140))
    d.text((100, 520), "el pedido para copiar", font=font("Black", 56), fill=(30, 40, 60))
    p = prog(t, DURS[2] * 0.12, 0.25)
    card(d, (60, 730, 1020, 990), fill=(255, 255, 255), outline=mix((220, 38, 38), p) if p > 0 else (210, 215, 225), r=26, width=5)
    d.text((100, 755), "Se oyó", font=font("Bold", 36), fill=(110, 120, 140))
    if p > 0:
        d.text((100, 810), "el periodo para copiar", font=font("Black", 56), fill=mix((220, 38, 38), p))
        d.text((930, 800), "✗", font=font("Black", 72), fill=mix((220, 38, 38), p))
    pa = prog(t, DURS[2] * 0.4, 0.25)
    if pa > 0:
        cx = W // 2
        d.polygon([(cx - 50, 1010), (cx + 50, 1010), (cx, 1065)], fill=mix(YEL, pa))
    p2 = prog(t, DURS[2] * 0.5, 0.3)
    if p2 > 0:
        card(d, (60, 1085, 1020, 1400), fill=CARD, outline=mix(GREEN, p2), r=26, width=5)
        d.text((100, 1110), "Frase nueva · vuelve a probar", font=font("Bold", 38), fill=mix(AMBER, p2))
        d.text((100, 1175), "el texto para copiar", font=font("Black", 60), fill=mix(WHITE, p2))
        p3 = prog(t, DURS[2] * 0.72, 0.25)
        if p3 > 0:
            d.rounded_rectangle((100, 1280, 560, 1365), 20, fill=mix((34, 160, 90), p3))
            ctext(d, 1293, "se oye bien ✓", font("Black", 46), mix(WHITE, p3), 100, 560)


def e4(im, d, t):
    ctext(d, 310, "LO QUE CORRIGIÓ SOLA", font("Black", 64), WHITE)
    for i, (day, bad, good) in enumerate(E_FIXES):
        p = prog(t, 0.2 + i * DURS[3] * 0.1, 0.25)
        if p <= 0:
            continue
        y = 410 + i * 190
        card(d, (60, y, 1020, y + 170), fill=mix((255, 255, 255), p), outline=mix((210, 215, 225), p), r=22)
        d.text((95, y + 20), day, font=font("Bold", 32), fill=mix((110, 120, 140), p))
        d.text((95, y + 70), bad, font=font("Black", 44), fill=mix((220, 38, 38), p))
        bw = d.textlength(bad, font=font("Black", 44))
        d.line((95, y + 98, 95 + bw, y + 98), fill=mix((220, 38, 38), p), width=5)
        d.text((95 + bw + 25, y + 68), "→", font=font("Black", 46), fill=mix((90, 100, 120), p))
        d.text((95 + bw + 95, y + 70), good, font=font("Black", 44), fill=mix((34, 140, 80), p))
    p2 = prog(t, DURS[3] * 0.5, 0.3)
    if p2 > 0:
        d.rounded_rectangle((110, 1185, 970, 1290), 30, fill=mix(GREEN, p2))
        ctext(d, 1203, "Recién ahí: programado ✓", font("Black", 54), mix(BG, p2), 110, 970)
    p3 = prog(t, DURS[3] * 0.72, 0.3)
    if p3 > 0:
        d.rounded_rectangle((110, 1310, 970, 1415), 30, fill=mix(AMBER, p3))
        ctext(d, 1328, "A la mañana: reviso", font("Black", 54), mix(BG, p3), 110, 970)


def e5(im, d, t):
    card(d, (300, 330, 780, 480), fill=CARD, outline=(96, 165, 250), r=26, width=4)
    wave_bars(d, t, 330, 355, 420, 100)
    ctext(d, 560, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 700, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 950, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 1025, "con su prompt, gratis", font("Medium", 48), MUTED)
    by = 1160 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Parte 17: notas sueltas -> cronograma con fechas ----------
P17_NOTES = ["llamar a Marta", "¿presupuesto?", "diseño v2", "pedir fotos", "imprenta 3 días", "revisar textos",
             "reunión cliente", "web: Lucas", "¿fecha evento?", "permisos", "pruebas", "entrega final"]
P17_COLS = [(255, 236, 150), (190, 230, 255), (255, 205, 210), (200, 240, 200)]


def p17s1(im, d, t):
    n = int(min(20, 1 + t * 9))
    d.rounded_rectangle((150, 330, 930, 440), 40, fill=RED)
    ctext(d, 348, f"{n} NOTAS SUELTAS", font("Black", 56), WHITE, 150, 930)
    for i in range(min(len(P17_NOTES), int(t * 6) + 1)):
        x0 = 70 + (i % 3) * 320 + (17 * i) % 40
        y0 = 490 + (i // 3) * 175 + (29 * i) % 30
        col = P17_COLS[i % 4]
        d.rectangle((x0, y0, x0 + 280, y0 + 150), fill=col, outline=(200, 190, 150))
        d.rectangle((x0 + 110, y0 - 12, x0 + 170, y0 + 10), fill=(230, 225, 210))
        f = font("Bold", 34)
        for j, ln in enumerate(wrap(d, P17_NOTES[i], f, 240)):
            d.text((x0 + 20, y0 + 30 + j * 44), ln, font=f, fill=(60, 50, 40))
    p = prog(t, DURS[0] * 0.5, 0.3)
    if p > 0:
        d.rounded_rectangle((160, 1250, 920, 1350), 30, fill=mix(AMBER, p))
        ctext(d, 1268, "Jefe: ¿y el cronograma?", font("Black", 50), mix(BG, p), 160, 920)
    stamp(d, t)


P17_TASKS = [("Reunión con el cliente", "Marta", 0, 1, None), ("Presupuesto", "Vos", 0, 2, None),
             ("Diseño v2", "Sofi", 1, 3, 0), ("Textos", "", 1, 3, 0),
             ("Web", "Lucas", 2, 5, 2), ("Imprenta", "Vos", 4, 5, 2), ("Pruebas", "Lucas", 4, 6, 4)]


def p17s3(im, d, t):
    d.text((90, 320), "Cronograma", font=font("Black", 60), fill=WHITE)
    d.rounded_rectangle((640, 322, 990, 392), 30, fill=AMBER)
    ctext(d, 332, "12 tareas · 6 sem.", font("Black", 38), BG, 640, 990)
    card(d, (40, 420, 1040, 1330), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    gx0, cw = 440, 95
    for w in range(6):
        ctext(d, 445, f"S{w + 1}", font("ExtraBold", 32), (110, 120, 140), gx0 + w * cw, gx0 + (w + 1) * cw)
        d.line((gx0 + w * cw, 490, gx0 + w * cw, 1250), fill=(235, 238, 243), width=2)
    for i, (name, who, a0, a1, dep) in enumerate(P17_TASKS):
        p = prog(t, 0.15 + i * DURS[2] * 0.1, 0.3)
        if p <= 0:
            continue
        yy = 505 + i * 105
        d.text((70, yy), name, font=font("Bold", 34), fill=mix((30, 40, 60), p))
        if who:
            d.text((70, yy + 42), who, font=font("Medium", 28), fill=mix((120, 130, 150), p))
        else:
            d.text((70, yy + 42), "¿quién?", font=font("ExtraBold", 28), fill=mix((220, 38, 38), p))
        col = (96, 165, 250) if who else (220, 38, 38)
        x1 = gx0 + a0 * cw + 6
        x2 = gx0 + a0 * cw + 6 + (a1 - a0) * cw * min(1.0, p) - 12
        d.rounded_rectangle((x1, yy + 8, max(x1 + 10, x2), yy + 62), 14, fill=mix(col, p))
        if dep is not None and p >= 1:
            py = 505 + dep * 105 + 62
            px = gx0 + a0 * cw
            d.line((px, py, px, yy + 8), fill=(245, 158, 11), width=4)
            d.polygon([(px - 9, yy - 4), (px + 9, yy - 4), (px, yy + 8)], fill=(245, 158, 11))
    d.text((760, 1265), "… y 5 más", font=font("Medium", 32), fill=(140, 150, 165))
    p = prog(t, DURS[2] * 0.75, 0.3)
    if p > 0:
        d.rounded_rectangle((150, 1360, 930, 1450), 30, fill=mix(GREEN, p))
        ctext(d, 1375, "Entrega: semana 6", font("Black", 46), mix(BG, p), 150, 930)


P17_PROMPT = ("Marcame qué tareas de mis notas no tienen fecha ni responsable, y no las completes vos: "
              "preguntame. Avisame también si alguna fecha choca con otra.")


# ---------- Parte 18: grabación de la reunión -> pendientes de cada persona ----------
P18_LINES = [("Marta", "…lo del proveedor lo veo yo…"), ("Leo", "…la web para el 10, creo…"),
             ("Vos", "…¿y quién llama al cliente?…"), ("Sofi", "…el presupuesto lo mando…")]
P18_COLS = [(96, 165, 250), (52, 211, 153), (245, 158, 11), (244, 114, 182)]


def p18s1(im, d, t):
    card(d, (60, 330, 1020, 560), fill=CARD, outline=LINE, r=26)
    d.ellipse((100, 380, 150, 430), fill=RED)
    d.text((175, 372), "Reunión.mp4", font=font("Bold", 46), fill=WHITE)
    mm = int(min(45, t * 30))
    d.text((800, 372), f"{mm:02d}:00", font=font("Black", 50), fill=AMBER)
    wave_bars(d, t, 100, 450, 880, 80)
    for i, (who, txt) in enumerate(P18_LINES):
        p = prog(t, 0.2 + i * 0.35, 0.25)
        if p <= 0:
            continue
        yy = 610 + i * 150
        x0 = 80 if i % 2 == 0 else 200
        col = P18_COLS[i]
        d.rounded_rectangle((x0, yy, x0 + 800, yy + 120), 30, fill=mix((40, 48, 64), p))
        d.ellipse((x0 + 20, yy + 25, x0 + 90, yy + 95), fill=mix(col, p))
        ctext(d, yy + 38, who[0], font("Black", 40), mix(BG, p), x0 + 20, x0 + 90)
        d.text((x0 + 115, yy + 10), who, font=font("Bold", 32), fill=mix(col, p))
        d.text((x0 + 115, yy + 55), txt, font=font("Medium", 38), fill=mix(WHITE, p))
    p = prog(t, DURS[0] * 0.65, 0.25)
    if p > 0:
        d.rounded_rectangle((200, 1250, 880, 1360), 30, fill=mix(RED, p))
        ctext(d, 1268, "¿Quién hacía qué?", font("Black", 54), mix(WHITE, p), 200, 880)
    stamp(d, t)


P18_TASKS = [("Marta", 0, [("Pedir 3 presupuestos al proveedor", "vie 4/12")]),
             ("Leo", 1, [("Web nueva en prueba", "jue 10/12"), ("Pasar los textos a Sofi", "lun 7/12")]),
             ("Sofi", 3, [("Mandar el presupuesto", "mar 8/12"), ("Fotos del producto", "vie 11/12")]),
             ("Vos", 2, [("Llamar al cliente", "jue 3/12"), ("Mail con lo acordado", "hoy")])]


def p18s3(im, d, t):
    d.text((90, 320), "Pendientes", font=font("Black", 60), fill=WHITE)
    d.rounded_rectangle((640, 322, 990, 392), 30, fill=AMBER)
    ctext(d, 332, "9 · con dueño", font("Black", 40), BG, 640, 990)
    card(d, (40, 420, 1040, 1330), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    yy, k = 450, 0
    for who, ci, items in P18_TASKS:
        p = prog(t, 0.15 + k * DURS[2] * 0.06, 0.25)
        if p <= 0:
            break
        col = P18_COLS[ci]
        d.ellipse((70, yy + 4, 120, yy + 54), fill=mix(col, p))
        d.text((140, yy + 4), who, font=font("Black", 42), fill=mix((30, 40, 60), p))
        yy += 70
        for txt, when in items:
            k += 1
            q = prog(t, 0.15 + k * DURS[2] * 0.06, 0.25)
            if q <= 0:
                continue
            d.rounded_rectangle((100, yy + 14, 120, yy + 34), 5, outline=mix((120, 130, 150), q), width=3)
            d.text((140, yy), txt, font=font("Medium", 36), fill=mix((40, 50, 70), q))
            w = d.textlength(when, font=font("Bold", 32))
            d.rounded_rectangle((1000 - w - 30, yy - 4, 1010, yy + 46), 20, fill=mix((235, 240, 250), q))
            d.text((1000 - w - 15, yy + 2), when, font=font("Bold", 32), fill=mix((60, 90, 160), q))
            yy += 62
        yy += 12
        k += 1
    d.text((700, 1275), "… y 2 más", font=font("Medium", 32), fill=(140, 150, 165))
    p = prog(t, DURS[2] * 0.8, 0.3)
    if p > 0:
        d.rounded_rectangle((150, 1360, 930, 1450), 30, fill=mix(GREEN, p))
        ctext(d, 1375, "45 minutos → 1 lista", font("Black", 46), mix(BG, p), 150, 930)


P18_PROMPT = ("Ahora escribí un mensaje corto para cada persona, solo con sus pendientes y sus fechas, "
              "listo para mandar por WhatsApp. Si un pendiente no tiene dueño, no lo asignes: preguntame.")


# ---------- Short suelto: "5 noches, 15 videos: lo que hizo mi IA mientras dormía" (1/12) ----------
C_NIGHTS = [("26/11", ["Sueldos", "Parte 8", "Parte 9"]), ("27/11", ["Radar", "Parte 10", "Parte 11"]),
            ("28/11", ["Sitio", "Parte 12", "Parte 13"]), ("29/11", ["Noche", "Parte 14", "Parte 15"]),
            ("30/11", ["Escucha", "Parte 16", "Parte 17"])]


def c1(im, d, t):
    moon(d, 150, 370, 55)
    d.text((240, 320), "5 NOCHES", font=font("Black", 80), fill=WHITE)
    n = int(min(5, 1 + t * 5 / max(1.0, DURS[0] * 0.6)))
    for i in range(5):
        x = 95 + i * 185
        on = i < n
        d.rounded_rectangle((x, 470, x + 160, 640), 26, fill=AMBER if on else CARD, outline=AMBER, width=4)
        ctext(d, 485, "NOCHE", font("Bold", 30), BG if on else MUTED, x, x + 160)
        ctext(d, 520, str(i + 1), font("Black", 90), BG if on else MUTED, x, x + 160)
    v = int(min(15, t * 15 / max(1.0, DURS[0] * 0.75)))
    card(d, (120, 720, 960, 1100), fill=CARD, outline=(96, 165, 250), r=36, width=5)
    ctext(d, 745, str(v), font("Black", 230), YEL, 120, 960)
    ctext(d, 1010, "videos programados", font("Bold", 56), WHITE, 120, 960)
    p = prog(t, DURS[0] * 0.78, 0.3)
    if p > 0:
        d.rounded_rectangle((180, 1160, 900, 1280), 34, fill=mix(GREEN, p))
        ctext(d, 1180, "Yo: durmiendo", font("Black", 60), mix(BG, p), 180, 900)
    stamp(d, t)


C2_STEPS = [("Idea", "la mejor del radar"), ("Guion", "5 frases"), ("Voz", "5 audios"), ("Video", "escenas + revisión")]


def c2(im, d, t):
    ctext(d, 320, "CADA NOCHE", font("Black", 80), WHITE)
    for i, (name, sub) in enumerate(C2_STEPS):
        p = prog(t, 0.2 + i * DURS[1] * 0.18, 0.3)
        y = 460 + i * 205
        card(d, (80, y, 1000, y + 175), fill=CARD, outline=mix(GREEN, p) if p > 0 else LINE, r=26, width=4)
        d.rounded_rectangle((110, y + 35, 215, y + 140), 24, fill=AMBER if p > 0 else LINE)
        ctext(d, y + 45, str(i + 1), font("Black", 72), BG, 110, 215)
        d.text((250, y + 30), name, font=font("Black", 64), fill=WHITE if p > 0 else MUTED)
        d.text((250, y + 112), sub, font=font("Medium", 36), fill=MUTED)
        if p > 0:
            d.text((890, y + 45), "✓", font=font("Black", 76), fill=mix(GREEN, p))


def c3(im, d, t):
    ctext(d, 315, "PROGRAMADO", font("Black", 72), WHITE)
    slots = [("00:30", "video 1"), ("02:30", "video 2"), ("04:30", "video 3")]
    for i, (h, name) in enumerate(slots):
        x = 60 + i * 325
        p = prog(t, 0.2 + i * DURS[2] * 0.12, 0.25)
        card(d, (x, 410, x + 300, 630), fill=(255, 255, 255), outline=(210, 215, 225), r=22)
        ctext(d, 430, h, font("Black", 54), (30, 40, 60), x, x + 300)
        if p > 0:
            d.rounded_rectangle((x + 20, 510, x + 280, 600), 16, fill=mix((34, 160, 90), p))
            ctext(d, 530, name + " ✓", font("Bold", 36), mix(WHITE, p), x + 20, x + 280)
    browser(d, 690, 1400, "javierravel.github.io/tareas-ia")
    d.text((100, 805), "Tareas con IA", font=font("Black", 52), fill=(30, 40, 60))
    for i in range(9):
        col, row = i % 3, i // 3
        n = 19 + i
        x, y = 85 + col * 310, 890 + row * 150
        if n == 27:
            p = prog(t, DURS[2] * 0.5, 0.35)
            if p > 0:
                tile(d, x, y, n, W_TASKS[n - 1], p, new=True)
            continue
        tile(d, x, y, n, W_TASKS[n - 1])


def c4(im, d, t):
    total = DURS[3]
    first = t < total * 0.33
    k = 3 if first else int(min(15, 3 + (t - total * 0.33) * 12 / max(0.8, total * 0.4)))
    ctext(d, 315, "1 NOCHE = 3 VIDEOS" if first else "5 NOCHES", font("Black", 72), WHITE)
    for r_, (day, names) in enumerate(C_NIGHTS):
        y = 420 + r_ * 168
        d.text((70, y + 45), day, font=font("Black", 40), fill=MUTED)
        for c_, name in enumerate(names):
            i = r_ * 3 + c_
            x = 220 + c_ * 270
            on = i < k
            d.rounded_rectangle((x, y, x + 250, y + 148), 18, fill=(255, 255, 255) if on else CARD, outline=AMBER if on else LINE, width=3)
            if on:
                d.rounded_rectangle((x + 14, y + 14, x + 70, y + 60), 10, fill=(40, 50, 70))
                d.polygon([(x + 34, y + 24), (x + 34, y + 50), (x + 56, y + 37)], fill=YEL)
                d.text((x + 16, y + 80), name, font=font("Bold", 38), fill=(30, 40, 60))
    p = prog(t, total * 0.78, 0.25)
    if p > 0:
        d.rounded_rectangle((60, 1290, 1020, 1420), 34, fill=mix(GREEN, p))
        ctext(d, 1312, "15 videos · 15 páginas", font("Black", 66), mix(BG, p), 60, 1020)


def c5(im, d, t):
    moon(d, W // 2 - 20, 420, 70)
    ctext(d, 560, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 700, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 950, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 1025, "con su prompt, gratis", font("Medium", 48), MUTED)
    by = 1160 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Parte 19: Excel de 800 contactos desordenado → lista limpia sin repetidos ----------
P19_MESSY = [("juan perez", "11 4567-8901", True), ("Ana Gómez", "+54 9 11 2233 4455", False),
             ("PEREZ, Juan", "1145678901", True), ("Luis Ríos", "011-15-3344-5566", False),
             ("ana gomez", "(011) 2233-4455", True), ("Carla Sosa", "11.6677.8899", False),
             ("Juan Pérez", "+54 11 4567 8901", True), ("Martín Díaz", "15 5544 3322", False)]


def p19s1(im, d, t):
    n = int(min(800, 40 + t * 520))
    d.rounded_rectangle((200, 330, 880, 440), 40, fill=RED)
    ctext(d, 345, f"{n} CONTACTOS", font("Black", 60), WHITE, 200, 880)
    card(d, (40, 480, 1040, 1300), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    d.rectangle((40, 480, 1040, 560), fill=(225, 230, 238))
    ctext(d, 500, "Nombre", font("ExtraBold", 34), (90, 100, 120), 60, 520)
    ctext(d, 500, "Teléfono", font("ExtraBold", 34), (90, 100, 120), 520, 1020)
    show = prog(t, DURS[0] * 0.5, 0.3)
    for i, (nm, tel, dup) in enumerate(P19_MESSY):
        p = prog(t, 0.1 + i * 0.18, 0.2)
        if p <= 0:
            continue
        yy = 575 + i * 88
        if dup and show > 0:
            d.rectangle((50, yy - 6, 1030, yy + 70), fill=mix((254, 215, 215), show))
        c = mix((40, 50, 70), p)
        d.text((80, yy + 12), nm, font=font("Bold", 36), fill=c)
        d.text((560, yy + 12), tel, font=font("Medium", 36), fill=c)
        d.line((60, yy + 76, 1020, yy + 76), fill=mix((225, 228, 235), p), width=2)
    if show > 0:
        d.rounded_rectangle((170, 1330, 910, 1440), 30, fill=mix(AMBER, show))
        ctext(d, 1348, "¿Cuántos son repetidos?", font("Black", 50), mix(BG, show), 170, 910)
    stamp(d, t)


P19_CLEAN = [("Ana Gómez", "+54 9 11 2233-4455", False), ("Carla Sosa", "+54 9 11 6677-8899", False),
             ("Juan Pérez", "+54 9 11 4567-8901", False), ("Luis Ríos", "+54 9 11 3344-5566", False),
             ("Martín Díaz", "+54 9 11 5544-3322", True), ("Marta Díaz", "+54 9 11 5544-3322", True)]


def p19s3(im, d, t):
    d.text((90, 320), "Lista limpia", font=font("Black", 60), fill=WHITE)
    a = int(800 - (800 - 612) * min(1.0, max(0.0, (t - 0.3) / max(0.5, DURS[2] * 0.5))))
    d.rounded_rectangle((620, 322, 1000, 392), 30, fill=AMBER)
    ctext(d, 332, f"800 → {a}", font("Black", 42), BG, 620, 1000)
    card(d, (40, 420, 1040, 1100), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    ctext(d, 440, "Nombre", font("ExtraBold", 32), (90, 100, 120), 60, 460)
    ctext(d, 440, "Teléfono", font("ExtraBold", 32), (90, 100, 120), 460, 860)
    ctext(d, 440, "Revisar", font("ExtraBold", 32), (90, 100, 120), 860, 1030)
    d.line((60, 495, 1020, 495), fill=(210, 215, 225), width=3)
    marks = prog(t, DURS[2] * 0.6, 0.3)
    for i, (nm, tel, rev) in enumerate(P19_CLEAN):
        p = prog(t, 0.15 + i * DURS[2] * 0.07, 0.25)
        if p <= 0:
            continue
        yy = 515 + i * 92
        if rev and marks > 0:
            d.rectangle((50, yy - 8, 1030, yy + 70), fill=mix((255, 243, 196), marks))
        c = mix((40, 50, 70), p)
        d.text((80, yy + 10), nm, font=font("Bold", 34), fill=c)
        d.text((470, yy + 10), tel, font=font("Medium", 34), fill=c)
        if rev and marks > 0:
            ctext(d, yy + 8, "¿?", font("Black", 40), mix((200, 120, 0), marks), 860, 1030)
        elif not rev:
            ctext(d, yy + 8, "✓", font("Black", 40), mix((34, 160, 80), p), 860, 1030)
    pt = prog(t, DURS[2] * 0.45, 0.3)
    if pt > 0:
        d.rounded_rectangle((120, 1130, 960, 1230), 26, fill=mix(GREEN, pt))
        ctext(d, 1150, "188 repetidos juntados", font("Black", 48), mix(BG, pt), 120, 960)
    if marks > 0:
        card(d, (40, 1260, 1040, 1440), fill=mix(CARD, marks), outline=mix(AMBER, marks), r=22, width=3)
        d.text((80, 1280), "7 dudosos: decidís vos", font=font("ExtraBold", 42), fill=mix(AMBER, marks))
        d.text((80, 1345), "Mismo teléfono, otro nombre", font=font("Medium", 36), fill=mix(WHITE, marks))


P19_PROMPT = ("Juntá los contactos repetidos de esta planilla y poné todos los teléfonos en el mismo formato. "
              "No borres nada: si no estás seguro de que sean la misma persona, marcalos en una columna 'Revisar' y decido yo.")


# ---------- Short suelto: "Transcribo videos gratis en mi compu" (2/12) ----------
T_LINES = [("0:00", 640), ("0:04", 560), ("0:09", 700), ("0:13", 480)]


def laptop(d, x0, y0, w, h, a=1.0):
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 22, fill=mix((210, 215, 225), a))
    d.rounded_rectangle((x0 + 18, y0 + 18, x0 + w - 18, y0 + h - 18), 14, fill=mix((22, 38, 61), a))
    d.polygon([(x0 - 50, y0 + h), (x0 + w + 50, y0 + h), (x0 + w + 20, y0 + h + 40), (x0 - 20, y0 + h + 40)], fill=mix((170, 178, 190), a))


def t1(im, d, t):
    ctext(d, 320, "CADA MADRUGADA", font("Black", 72), WHITE)
    laptop(d, 190, 440, 700, 440)
    ctext(d, 490, "03:50", font("Black", 150), YEL, 190, 890)
    p = prog(t, DURS[0] * 0.15, 0.3)
    if p > 0:
        wave_bars(d, t, 260, 690, 300, 120, p)
        for i in range(3):
            d.rounded_rectangle((600, 700 + i * 40, 600 + int((220 - i * 50) * p), 722 + i * 40), 8, fill=mix(WHITE, p))
    ctext(d, 960, "video  →  texto", font("Black", 66), WHITE)
    p2 = prog(t, DURS[0] * 0.6, 0.3)
    if p2 > 0:
        s = 1 + 0.25 * (1 - p2)
        d.rounded_rectangle((150, 1100, 930, 1400), 40, fill=mix(GREEN, p2))
        ctext(d, 1115, "Costo", font("Black", 60), mix(BG, p2), 150, 930)
        ctext(d, 1180, "US$ 0", font("Black", int(160 * s)), mix(BG, p2), 150, 930)
    stamp(d, t)


def t2(im, d, t):
    ctext(d, 320, "WHISPER · GRATIS", font("Black", 72), WHITE)
    card(d, (60, 440, 1020, 640), fill=CARD, outline=(96, 165, 250), r=26, width=4)
    wave_bars(d, t, 100, 480, 880, 120)
    cx = W // 2
    pa = prog(t, DURS[1] * 0.15, 0.25)
    if pa > 0:
        d.polygon([(cx - 50, 665), (cx + 50, 665), (cx, 720)], fill=mix(YEL, pa))
    card(d, (60, 745, 1020, 1150), fill=(255, 255, 255), outline=(210, 215, 225), r=26)
    for i, (ts, ww) in enumerate(T_LINES):
        p = prog(t, DURS[1] * (0.22 + i * 0.1), 0.25)
        if p > 0:
            d.text((100, 782 + i * 90), ts, font=font("Bold", 40), fill=mix((37, 99, 235), p))
            d.rounded_rectangle((230, 795 + i * 90, 230 + int(ww * p), 825 + i * 90), 12, fill=mix((60, 70, 90), p))
    p2 = prog(t, DURS[1] * 0.62, 0.3)
    if p2 > 0:
        d.rounded_rectangle((110, 1200, 970, 1350), 34, fill=mix(AMBER, p2))
        # candado
        d.rounded_rectangle((160, 1255, 230, 1320), 10, fill=mix(BG, p2))
        d.arc((170, 1220, 220, 1275), 180, 360, fill=mix(BG, p2), width=9)
        ctext(d, 1240, "queda en tu compu", font("Black", 60), mix(BG, p2), 230, 970)


T_VIDS = [("Video A", "55 s"), ("Video B", "55 s")]


def t3(im, d, t):
    ctext(d, 320, "HOY: 2 VIDEOS", font("Black", 72), WHITE)
    for i, (name, dur) in enumerate(T_VIDS):
        p = prog(t, 0.2 + i * DURS[2] * 0.18, 0.25)
        if p <= 0:
            continue
        y = 450 + i * 460
        card(d, (60, y, 1020, y + 420), fill=mix((255, 255, 255), p), outline=mix((210, 215, 225), p), r=26)
        d.rounded_rectangle((100, y + 40, 300, y + 160), 18, fill=mix((40, 50, 70), p))
        d.polygon([(175, y + 70), (175, y + 130), (230, y + 100)], fill=mix(WHITE, p))
        d.text((340, y + 50), name, font=font("Black", 60), fill=mix((30, 40, 60), p))
        d.text((340, y + 120), dur, font=font("Bold", 44), fill=mix((110, 120, 140), p))
        pr = prog(t, 0.4 + i * DURS[2] * 0.18, DURS[2] * 0.4)
        d.rounded_rectangle((100, y + 210, 980, y + 260), 22, fill=mix((225, 228, 235), p))
        if pr > 0:
            d.rounded_rectangle((100, y + 210, 100 + int(880 * pr), y + 260), 22, fill=(37, 99, 235))
        d.text((100, y + 290), "palabra por palabra", font=font("Bold", 46), fill=mix((60, 70, 90), p))
        if pr >= 1:
            d.text((900, y + 270), "✓", font=font("Black", 80), fill=(34, 160, 90))


T_HEADS = [("Gancho", "la primera frase, literal"), ("Estructura", "los pasos del video"), ("Por qué pegó", "lo que lo hizo funcionar")]


def t4(im, d, t):
    ctext(d, 320, "CON ESE TEXTO…", font("Black", 72), WHITE)
    card(d, (60, 440, 1020, 1400), fill=(255, 255, 255), outline=(210, 215, 225), r=30)
    d.text((110, 480), "radar-virales.md", font=font("Black", 50), fill=(30, 40, 60))
    d.text((110, 550), "02/12 · 03:50", font=font("Medium", 40), fill=(110, 120, 140))
    d.line((110, 615, 970, 615), fill=(225, 228, 235), width=3)
    for i, (head, rest) in enumerate(T_HEADS):
        p = prog(t, 0.3 + i * DURS[3] * 0.18, 0.25)
        if p <= 0:
            continue
        y = 660 + i * 235
        d.rounded_rectangle((95, y - 10, 985, y + 190), 20, fill=mix((255, 244, 200), p))
        d.text((125, y + 10), "## " + head, font=font("Black", 56), fill=mix((205, 110, 70), p))
        d.text((150, y + 95), rest, font=font("Medium", 44), fill=mix((60, 70, 90), p))


def t5(im, d, t):
    card(d, (300, 330, 780, 480), fill=CARD, outline=(96, 165, 250), r=26, width=4)
    wave_bars(d, t, 330, 355, 420, 100)
    ctext(d, 560, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 700, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 950, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 1025, "con su prompt, gratis", font("Medium", 48), MUTED)
    by = 1160 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Parte 20: mensajes de clientes por tipo ----------
P20_MSGS = [("Laura", "¿Cuánto sale el envío a Córdoba?", 1), ("Diego", "¿Precio del modelo grande?", 0),
            ("Sofía", "¿Abren el sábado?", 2), ("Pablo", "Hola, ¿cuánto cuesta?", 0),
            ("Vero", "¿Cuándo me llega el pedido?", 1), ("Nico", "Quiero cambiar el talle", 3),
            ("Ana", "¿Precio por mayor?", 0)]
P20_TYPES = [("Precio", 14, (37, 99, 235)), ("Envío", 11, (22, 163, 74)), ("Horario", 6, (217, 119, 6)), ("Cambios", 4, (190, 70, 160))]


def p20s1(im, d, t):
    n = int(min(38, 3 + t * 26))
    d.rounded_rectangle((180, 330, 900, 440), 40, fill=RED)
    ctext(d, 345, f"{n} SIN CONTESTAR", font("Black", 60), WHITE, 180, 900)
    card(d, (40, 480, 1040, 1300), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    show = prog(t, DURS[0] * 0.5, 0.3)
    for i, (nm, msg, ty) in enumerate(P20_MSGS):
        p = prog(t, 0.1 + i * 0.18, 0.2)
        if p <= 0:
            continue
        yy = 500 + i * 112
        col = P20_TYPES[ty][2]
        if show > 0:
            d.rounded_rectangle((52, yy + 6, 64, yy + 96), 6, fill=mix(col, show))
        d.ellipse((80, yy + 18, 150, yy + 88), fill=mix((200, 205, 215), p))
        ctext(d, yy + 30, nm[0], font("Black", 38), mix(WHITE, p), 80, 150)
        d.text((175, yy + 10), nm, font=font("Bold", 36), fill=mix((40, 50, 70), p))
        d.text((175, yy + 55), msg, font=font("Medium", 36), fill=mix((90, 100, 120), p))
        d.line((70, yy + 108, 1010, yy + 108), fill=mix((230, 232, 238), p), width=2)
    if show > 0:
        d.rounded_rectangle((150, 1330, 930, 1440), 30, fill=mix(AMBER, show))
        ctext(d, 1348, "¿Otra vez lo mismo?", font("Black", 52), mix(BG, show), 150, 930)
    stamp(d, t)


def p20s3(im, d, t):
    d.text((90, 320), "4 tipos", font=font("Black", 64), fill=WHITE)
    d.rounded_rectangle((560, 322, 1000, 392), 30, fill=AMBER)
    ctext(d, 332, "38 mensajes", font("Black", 42), BG, 560, 1000)
    for i, (name, cnt, col) in enumerate(P20_TYPES):
        p = prog(t, 0.15 + i * DURS[2] * 0.1, 0.25)
        if p <= 0:
            continue
        y = 430 + i * 150
        card(d, (40, y, 1040, y + 130), fill=mix((255, 255, 255), p), outline=mix((210, 215, 225), p), r=22)
        d.rounded_rectangle((70, y + 30, 330, y + 100), 20, fill=mix(col, p))
        ctext(d, y + 40, name, font("Black", 42), mix(WHITE, p), 70, 330)
        bw = int(420 * cnt / 14 * p)
        d.rounded_rectangle((360, y + 45, 360 + bw, y + 85), 14, fill=mix((210, 220, 235), p))
        d.text((370 + bw, y + 35), str(cnt), font=font("Black", 48), fill=mix((30, 40, 60), p))
        pm = prog(t, DURS[2] * 0.55, 0.3)
        if pm > 0:
            d.text((930, y + 28), "✓", font=font("Black", 64), fill=mix((34, 160, 80), pm))
    pr = prog(t, DURS[2] * 0.55, 0.3)
    if pr > 0:
        card(d, (40, 1050, 1040, 1440), fill=mix(CARD, pr), outline=mix(AMBER, pr), r=22, width=3)
        d.text((80, 1075), "Respuesta modelo · Precio", font=font("ExtraBold", 42), fill=mix(AMBER, pr))
        f = font("Medium", 40)
        msg = "¡Hola, [NOMBRE]! [PRODUCTO] sale [PRECIO]. ¿Te paso el link para comprarlo?"
        for j, ln in enumerate(wrap(d, msg, f, 900)):
            d.text((80, 1150 + j * 58), ln, font=f, fill=mix(WHITE, pr))


P20_PROMPT = ("Separá estos mensajes de clientes por tipo de consulta, decime cuántos hay de cada tipo y escribí una "
              "respuesta modelo para cada tipo, con [corchetes] donde van los datos. Los que no encajan en ningún tipo, "
              "ponelos aparte: esos los contesto yo.")


# ---------- Parte 21: informe → 5 diapositivas ----------
P21_SLIDES = ["Resumen", "Qué pasó", "Números clave", "Problemas", "Próximos pasos"]


def p21s1(im, d, t):
    n = int(min(12, 1 + t * 9))
    d.rounded_rectangle((200, 330, 880, 440), 40, fill=RED)
    ctext(d, 345, f"INFORME · {n} PÁGINAS", font("Black", 56), WHITE, 200, 880)
    for i in range(min(n, 12)):
        p = prog(t, i * 0.09, 0.15)
        if p <= 0:
            continue
        x = 150 + i * 22
        y = 500 + i * 18
        card(d, (x, y, x + 520, y + 640), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=14)
        if i == min(n, 12) - 1:
            d.text((x + 40, y + 40), "Informe anual", font=font("Black", 44), fill=(30, 40, 60))
            for j in range(9):
                ww = 430 - (j % 3) * 70
                d.rounded_rectangle((x + 40, y + 130 + j * 52, x + 40 + ww, y + 150 + j * 52), 8, fill=(215, 220, 230))
            d.text((x + 400, y + 580), f"{n}/12", font=font("Bold", 32), fill=(120, 130, 150))
    pc = prog(t, DURS[0] * 0.5, 0.3)
    if pc > 0:
        card(d, (560, 1170, 1010, 1440), fill=mix((255, 255, 255), pc), outline=mix(RED, pc), r=22, width=4)
        d.rounded_rectangle((560, 1170, 1010, 1240), 20, fill=mix(RED, pc))
        ctext(d, 1180, "MAÑANA 9:00", font("Black", 44), mix(WHITE, pc), 560, 1010)
        ctext(d, 1270, "Presentación", font("Bold", 44), mix((30, 40, 60), pc), 560, 1010)
        ctext(d, 1340, "5 diapositivas", font("Black", 50), mix(RED, pc), 560, 1010)
    stamp(d, t)


def slide_card(d, x, y, w, h, num, title, a=1.0, big=False):
    card(d, (x, y, x + w, y + h), fill=mix((255, 255, 255), a), outline=mix((200, 205, 215), a), r=16)
    d.rectangle((x + 2, y + 2, x + w - 2, y + (70 if big else 46)), fill=mix((37, 99, 235), a))
    f = font("Black", 40 if big else 28)
    d.text((x + 20, y + (12 if big else 8)), f"{num}. {title}", font=f, fill=mix(WHITE, a))
    for j in range(3):
        yy = y + (110 if big else 72) + j * (60 if big else 40)
        d.ellipse((x + 22, yy + 4, x + (40 if big else 34), yy + (22 if big else 16)), fill=mix((37, 99, 235), a))
        ww = (w - 120) - j * 60
        d.rounded_rectangle((x + 55, yy, x + 55 + ww, yy + (24 if big else 18)), 8, fill=mix((215, 220, 230), a))


def p21s3(im, d, t):
    d.text((90, 320), "5 diapositivas", font=font("Black", 64), fill=WHITE)
    pos = [(40, 430), (550, 430), (40, 690), (550, 690), (295, 950)]
    for i, (title, (x, y)) in enumerate(zip(P21_SLIDES, pos)):
        p = prog(t, 0.15 + i * DURS[2] * 0.09, 0.25)
        if p <= 0:
            continue
        slide_card(d, x, y, 490, 230, i + 1, title, p)
    pm = prog(t, DURS[2] * 0.62, 0.3)
    if pm > 0:
        d.rounded_rectangle((90, 1230, 990, 1440), 30, fill=mix(CARD, pm), outline=mix(AMBER, pm), width=3)
        ctext(d, 1255, "1 título corto", font("Black", 56), mix(AMBER, pm), 90, 990)
        ctext(d, 1340, "+ 3 puntos", font("Black", 56), mix(WHITE, pm), 90, 990)


P21_PROMPT = ("Convertí este informe en una presentación de 5 diapositivas. Cada una: un título de hasta 6 palabras "
              "y 3 puntos cortos. Todo lo que no entra en la pantalla, ponelo en las notas del orador de esa "
              "diapositiva. Al final, decime qué dejaste afuera.")


# ---------- Parte 22: comparar 3 presupuestos ----------
P22_PROV = [("Proveedor A", "presupuesto.pdf", (37, 99, 235)), ("Proveedor B", "foto.jpg", (22, 163, 74)), ("Proveedor C", "mail", (217, 119, 6))]
P22_ROWS = ["Precio total", "Entrega", "Garantía", "Pago"]
P22_CELLS = [["US$ 4.800", "US$ 4.350", "US$ 5.100"], ["15 días", "30 días", "10 días"],
             ["12 meses", None, "6 meses"], ["50 % antes", "contado", None]]


def p22s1(im, d, t):
    d.rounded_rectangle((170, 330, 910, 440), 40, fill=RED)
    ctext(d, 345, "3 PRESUPUESTOS", font("Black", 60), WHITE, 170, 910)
    for i, (name, kind, col) in enumerate(P22_PROV):
        p = prog(t, 0.1 + i * 0.35, 0.25)
        if p <= 0:
            continue
        x, y = 60 + i * 330, 500 + (i % 2) * 60
        ang_box = (x, y, x + 300, y + 520)
        card(d, ang_box, fill=mix((255, 255, 255) if i != 1 else (245, 238, 220), p), outline=mix((200, 205, 215), p), r=16)
        d.rectangle((x + 2, y + 2, x + 298, y + 60), fill=mix(col, p))
        ctext(d, y + 12, kind, font("Black", 32), mix(WHITE, p), x, x + 300)
        d.text((x + 24, y + 85), name, font=font("Bold", 32), fill=mix((30, 40, 60), p))
        for j in range(6 + i * 2 % 5):
            ww = 240 - ((j + i) % 3) * 55
            hh = 16 if i != 2 else 12
            d.rounded_rectangle((x + 24, y + 150 + j * 44, x + 24 + ww, y + 150 + j * 44 + hh), 6, fill=mix((215, 220, 230), p))
    pc = prog(t, DURS[0] * 0.5, 0.3)
    if pc > 0:
        card(d, (150, 1160, 930, 1440), fill=mix((255, 255, 255), pc), outline=mix(RED, pc), r=22, width=4)
        d.rounded_rectangle((150, 1160, 930, 1235), 20, fill=mix(RED, pc))
        ctext(d, 1172, "JEFE", font("Black", 46), mix(WHITE, pc), 150, 930)
        ctext(d, 1265, "¿Con cuál vamos?", font("Black", 56), mix((30, 40, 60), pc), 150, 930)
        ctext(d, 1350, "Lo necesito HOY", font("Bold", 46), mix(RED, pc), 150, 930)
    stamp(d, t)


def p22s3(im, d, t):
    d.text((90, 320), "1 sola tabla", font=font("Black", 64), fill=WHITE)
    x0, cw, lw, y0, rh = 40, 250, 250, 440, 150
    card(d, (x0, y0, x0 + lw + 3 * cw, y0 + 100 + 4 * rh), fill=(255, 255, 255), outline=(200, 205, 215), r=20)
    for c, (name, _, col) in enumerate(P22_PROV):
        x = x0 + lw + c * cw
        d.rounded_rectangle((x + 10, y0 + 18, x + cw - 10, y0 + 82), 16, fill=col)
        ctext(d, y0 + 30, name.replace("Proveedor ", "Prov. "), font("Black", 36), WHITE, x, x + cw)
    miss = prog(t, DURS[2] * 0.6, 0.3)
    for r_, row in enumerate(P22_ROWS):
        p = prog(t, 0.15 + r_ * DURS[2] * 0.11, 0.25)
        if p <= 0:
            continue
        y = y0 + 100 + r_ * rh
        d.line((x0 + 10, y, x0 + lw + 3 * cw - 10, y), fill=mix((230, 232, 238), p), width=2)
        d.text((x0 + 25, y + 50), row, font=font("ExtraBold", 38), fill=mix((30, 40, 60), p))
        for c in range(3):
            x = x0 + lw + c * cw
            val = P22_CELLS[r_][c]
            if val:
                ctext(d, y + 50, val, font("Bold", 40), mix((40, 50, 70), p), x, x + cw)
            else:
                ctext(d, y + 50, "—", font("Bold", 40), mix((150, 155, 170), p), x, x + cw)
                if miss > 0:
                    d.rounded_rectangle((x + 15, y + 30, x + cw - 15, y + 115), 18, outline=mix(AMBER, miss), width=6)
                    ctext(d, y + 118, "no lo dice", font("Bold", 28), mix(AMBER, miss), x, x + cw)
    if miss > 0:
        d.rounded_rectangle((90, 1270, 990, 1440), 30, fill=mix(CARD, miss), outline=mix(AMBER, miss), width=3)
        ctext(d, 1290, "Uno al lado del otro", font("Black", 54), mix(WHITE, miss), 90, 990)
        ctext(d, 1365, "y lo que falta, marcado", font("Bold", 44), mix(AMBER, miss), 90, 990)


P22_PROMPT = ("Comparame estos 3 presupuestos en una tabla: precio total, plazo de entrega, garantía y forma de pago, "
              "uno al lado del otro. Si un presupuesto no dice algo, no lo inventes: marcalo \"no lo dice\" y armame "
              "las preguntas para mandarle a cada proveedor antes de elegir.")


# ---------- Parte 23: orden del día desde el hilo de mails ----------
P23_MAILS = [("Laura", "Re: reunión del martes", "¿Podemos ver la fecha de entrega?"),
             ("Martín", "Re: Re: reunión del martes", "Sumo el presupuesto 2027"),
             ("Sofía", "Re: Re: Re: reunión…", "¿Y lo de las vacaciones?"),
             ("Diego", "Re: Re: Re: Re: reunión…", "Traigo lo del proveedor nuevo"),
             ("Ana", "Re: Re: Re: Re: Re: reun…", "¿Alguien vio la web nueva?")]
P23_COLS = [(37, 99, 235), (22, 163, 74), (217, 119, 6), (147, 51, 234), (219, 39, 119)]
P23_AGENDA = [("Fecha de entrega", "Laura", 10), ("Presupuesto 2027", "Martín", 10),
              ("Proveedor nuevo", "Diego", 10), ("Cambios en la web", "Ana", 10),
              ("Vacaciones de enero", "Sofía", 5)]


def p23s1(im, d, t):
    card(d, (60, 330, 1020, 430), fill=CARD, outline=LINE, r=26)
    n = int(min(27, 1 + t * 14))
    d.text((100, 350), "Bandeja · hilo", font=font("Bold", 44), fill=WHITE)
    d.rounded_rectangle((760, 345, 990, 415), 30, fill=RED)
    ctext(d, 352, f"{n} mails", font("Black", 44), WHITE, 760, 990)
    for i, (who, subj, txt) in enumerate(P23_MAILS):
        p = prog(t, 0.15 + i * 0.3, 0.25)
        if p <= 0:
            continue
        yy = 460 + i * 145
        x0 = 60 + i * 12
        card(d, (x0, yy, x0 + 940, yy + 130), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=18)
        col = P23_COLS[i]
        d.ellipse((x0 + 20, yy + 30, x0 + 90, yy + 100), fill=mix(col, p))
        ctext(d, yy + 42, who[0], font("Black", 40), mix(WHITE, p), x0 + 20, x0 + 90)
        d.text((x0 + 115, yy + 14), subj, font=font("Bold", 32), fill=mix((90, 100, 120), p))
        d.text((x0 + 115, yy + 62), txt, font=font("Medium", 38), fill=mix((30, 40, 60), p))
    p = prog(t, DURS[0] * 0.6, 0.25)
    if p > 0:
        d.rounded_rectangle((150, 1230, 930, 1340), 30, fill=mix(RED, p))
        ctext(d, 1248, "¿De qué hablamos?", font("Black", 56), mix(WHITE, p), 150, 930)
    stamp(d, t)


def p23s3(im, d, t):
    d.text((90, 320), "Orden del día", font=font("Black", 60), fill=WHITE)
    d.rounded_rectangle((690, 322, 990, 392), 30, fill=AMBER)
    ctext(d, 332, "martes", font("Black", 40), BG, 690, 990)
    card(d, (40, 420, 1040, 1230), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    tot = 0
    for i, (tema, who, mins) in enumerate(P23_AGENDA):
        p = prog(t, 0.15 + i * DURS[2] * 0.12, 0.25)
        if p <= 0:
            continue
        tot += mins
        yy = 450 + i * 152
        if i:
            d.line((70, yy - 12, 1010, yy - 12), fill=mix((230, 232, 238), p), width=2)
        d.ellipse((70, yy + 20, 140, yy + 90), fill=mix((37, 99, 235), p))
        ctext(d, yy + 32, str(i + 1), font("Black", 42), mix(WHITE, p), 70, 140)
        d.text((165, yy + 8), tema, font=font("ExtraBold", 44), fill=mix((30, 40, 60), p))
        col = P23_COLS[[m[0] for m in P23_MAILS].index(who)]
        d.ellipse((165, yy + 76, 195, yy + 106), fill=mix(col, p))
        d.text((210, yy + 70), f"lo trajo {who}", font=font("Medium", 34), fill=mix((90, 100, 120), p))
        lab = f"{mins} min"
        w = d.textlength(lab, font=font("Black", 40))
        d.rounded_rectangle((1000 - w - 40, yy + 28, 1010, yy + 92), 24, fill=mix((235, 240, 250), p))
        d.text((1000 - w - 20, yy + 36), lab, font=font("Black", 40), fill=mix((60, 90, 160), p))
    p = prog(t, DURS[2] * 0.75, 0.3)
    if p > 0:
        d.rounded_rectangle((150, 1290, 930, 1400), 30, fill=mix(GREEN, p))
        ctext(d, 1308, "27 mails → 5 temas · 45 min", font("Black", 46), mix(BG, p), 150, 930)


P23_PROMPT = ("Con este hilo de mails armame el orden del día de la reunión: cada tema con quién lo propuso y cuántos "
              "minutos le damos, sin pasarnos de 45. Aparte, listame las preguntas que se pueden contestar por mail, "
              "sin reunión. No inventes temas que no estén en el hilo.")


# ---------- Parte 24: nota de traspaso antes de las vacaciones ----------
P24_TEMAS = ["Pedido de la sucursal norte", "Renovación del seguro", "Alta del proveedor nuevo",
             "Informe trimestral", "Reclamo del cliente Ríos", "Capacitación de enero", "Licencias de software"]
P24_NOTA = [("Renovación del seguro", "cotización pedida", "firmar la póliza", "Carla · seguros", True),
            ("Pedido sucursal norte", "aprobado, sin enviar", "confirmar la entrega", "Pablo · depósito", True),
            ("Alta proveedor nuevo", "faltan 2 papeles", "pedir el CUIT y el CBU", "Lucía · compras", False),
            ("Reclamo cliente Ríos", "respondido el lunes", "esperar su respuesta", "Martín · ventas", False),
            ("Informe trimestral", "borrador al 80 %", "revisar los números", "Sofía · finanzas", False)]


def p24s1(im, d, t):
    card(d, (60, 330, 1020, 560), fill=CARD, outline=LINE, r=26)
    d.text((100, 352), "Vacaciones", font=font("Bold", 44), fill=MUTED)
    for k in range(14):
        p = prog(t, 0.1 + k * 0.05, 0.15)
        x = 100 + (k % 7) * 128
        y = 420 + (k // 7) * 64
        d.rounded_rectangle((x, y, x + 112, y + 52), 12, fill=mix(AMBER, p) if p > 0 else LINE)
    d.text((620, 352), "2 semanas", font=font("Black", 44), fill=AMBER)
    card(d, (60, 600, 1020, 1380), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    n = int(min(14, 1 + max(0.0, t - 0.4) * 9))
    d.text((100, 625), "Temas abiertos", font=font("Black", 48), fill=(40, 50, 70))
    d.rounded_rectangle((800, 622, 990, 692), 30, fill=RED)
    ctext(d, 630, str(n), font("Black", 46), WHITE, 800, 990)
    for i, tema in enumerate(P24_TEMAS):
        p = prog(t, 0.3 + i * 0.22, 0.25)
        if p <= 0:
            continue
        yy = 712 + i * 84
        d.ellipse((100, yy + 16, 124, yy + 40), fill=mix(RED, p))
        d.text((150, yy), tema, font=font("Medium", 42), fill=mix((40, 50, 70), p))
    p = prog(t, 0.3 + 7 * 0.22, 0.25)
    if p > 0:
        d.text((150, 712 + 7 * 84), "… y 7 más", font=font("Bold", 40), fill=mix((120, 130, 150), p))
    stamp(d, t)


def p24s3(im, d, t):
    d.text((90, 320), "Nota de traspaso", font=font("Black", 58), fill=WHITE)
    card(d, (40, 420, 1040, 1250), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    for i, (tema, estado, sigue, quien, vence) in enumerate(P24_NOTA):
        p = prog(t, 0.15 + i * DURS[2] * 0.12, 0.25)
        if p <= 0:
            continue
        yy = 445 + i * 160
        if i:
            d.line((70, yy - 12, 1010, yy - 12), fill=mix((230, 232, 238), p), width=2)
        d.text((80, yy), tema, font=font("ExtraBold", 42), fill=mix((30, 40, 60), p))
        if vence:
            tw = d.textlength(tema, font=font("ExtraBold", 42))
            d.rounded_rectangle((80 + tw + 18, yy + 4, 80 + tw + 150, yy + 50), 20, fill=mix(RED, p))
            d.text((80 + tw + 36, yy + 9), "vence", font=font("Bold", 30), fill=mix(WHITE, p))
        d.text((80, yy + 56), "Está: " + estado, font=font("Medium", 32), fill=mix((90, 100, 120), p))
        d.text((80, yy + 98), "Sigue: " + sigue, font=font("Medium", 32), fill=mix((22, 120, 60), p))
        lab = quien
        w = d.textlength(lab, font=font("Bold", 30))
        d.rounded_rectangle((1010 - w - 40, yy + 4, 1010, yy + 54), 22, fill=mix((235, 240, 250), p))
        d.text((1010 - w - 20, yy + 10), lab, font=font("Bold", 30), fill=mix((60, 90, 160), p))
        d.text((1010 - w - 20, yy + 64), "a quién llamar", font=font("Medium", 28), fill=mix((120, 130, 150), p))
    p = prog(t, DURS[2] * 0.75, 0.3)
    if p > 0:
        d.rounded_rectangle((150, 1290, 930, 1400), 30, fill=mix(GREEN, p))
        ctext(d, 1308, "14 temas → 1 nota · 3 datos c/u", font("Black", 44), mix(BG, p), 150, 930)


P24_PROMPT = ("Con estas notas armame la nota de traspaso para quien me cubre en las vacaciones: cada tema con cómo está, "
              "qué sigue y a quién llamar. Marcame arriba los que vencen mientras no estoy, con su fecha. "
              "Si de un tema no sé algo, poné \"preguntar\", no lo inventes.")


# ---------- Parte 25: encuesta de 60 respuestas abiertas -> 5 temas ----------
P25_RESP = ["Me entero de los cambios por pasillo.", "Los turnos se avisan muy tarde.", "La compu tarda 10 minutos en prender.",
            "Nadie me explicó el sistema nuevo.", "Me gustaría saber el horario con tiempo.", "Faltan sillas en la sala."]
P25_TEMAS = [("Horarios y turnos", 18, "\u201cLos turnos se avisan muy tarde.\u201d", (37, 99, 235)),
             ("Comunicación", 14, "\u201cMe entero de los cambios por pasillo.\u201d", (22, 163, 74)),
             ("Herramientas", 11, "\u201cLa compu tarda 10 minutos en prender.\u201d", (217, 119, 6)),
             ("Capacitación", 9, "\u201cNadie me explicó el sistema nuevo.\u201d", (147, 51, 234)),
             ("Espacio de trabajo", 5, "\u201cFaltan sillas en la sala.\u201d", (219, 39, 119))]


def p25s1(im, d, t):
    card(d, (60, 330, 1020, 430), fill=CARD, outline=LINE, r=26)
    n = int(min(60, 1 + t * 26))
    d.text((100, 350), "Encuesta · respuestas", font=font("Bold", 44), fill=WHITE)
    d.rounded_rectangle((800, 345, 990, 415), 30, fill=RED)
    ctext(d, 352, str(n), font("Black", 46), WHITE, 800, 990)
    card(d, (60, 460, 1020, 1210), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    d.text((100, 485), "¿Qué cambiarías en tu trabajo?", font=font("ExtraBold", 42), fill=(40, 50, 70))
    for i, txt in enumerate(P25_RESP):
        p = prog(t, 0.15 + i * 0.3, 0.25)
        if p <= 0:
            continue
        yy = 565 + i * 105
        d.rounded_rectangle((100, yy, 980, yy + 88), 18, fill=mix((243, 245, 249), p))
        d.text((125, yy + 22), f"#{i * 9 + 3}", font=font("Bold", 34), fill=mix((140, 150, 170), p))
        d.text((225, yy + 20), txt, font=font("Medium", 38), fill=mix((30, 40, 60), p))
    p = prog(t, DURS[0] * 0.65, 0.25)
    if p > 0:
        d.rounded_rectangle((150, 1250, 930, 1360), 30, fill=mix(RED, p))
        ctext(d, 1268, "Resumen para hoy", font("Black", 56), mix(WHITE, p), 150, 930)
    stamp(d, t)


def p25s3(im, d, t):
    d.text((90, 320), "5 temas", font=font("Black", 60), fill=WHITE)
    d.rounded_rectangle((640, 322, 990, 392), 30, fill=AMBER)
    ctext(d, 332, "60 respuestas", font("Black", 40), BG, 640, 990)
    card(d, (40, 420, 1040, 1250), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    for i, (tema, n, frase, col) in enumerate(P25_TEMAS):
        p = prog(t, 0.15 + i * DURS[2] * 0.12, 0.25)
        if p <= 0:
            continue
        yy = 445 + i * 160
        if i:
            d.line((70, yy - 12, 1010, yy - 12), fill=mix((230, 232, 238), p), width=2)
        d.text((80, yy), tema, font=font("ExtraBold", 42), fill=mix((30, 40, 60), p))
        bw = int(560 * n / 18 * p)
        d.rounded_rectangle((80, yy + 62, 80 + max(bw, 24), yy + 92), 14, fill=mix(col, p))
        d.text((80 + max(bw, 24) + 16, yy + 54), f"{n} personas", font=font("Black", 36), fill=mix(col, p))
        d.text((80, yy + 104), frase, font=font("Medium", 32), fill=mix((100, 110, 130), p))
    p = prog(t, DURS[2] * 0.75, 0.3)
    if p > 0:
        d.rounded_rectangle((150, 1290, 930, 1400), 30, fill=mix(GREEN, p))
        ctext(d, 1308, "60 respuestas → 5 temas", font("Black", 46), mix(BG, p), 150, 930)


P25_PROMPT = ("Agrupá estas respuestas de la encuesta en 5 temas como máximo. Para cada tema: cuántas personas lo "
              "mencionan (contalas, no estimes) y una frase de ejemplo copiada tal cual, sin cambiarle nada. "
              "Las respuestas que no encajen en ningún tema, listalas aparte.")


# ---------- Parte 26: dos versiones de un documento -> los 7 cambios ----------
P26_CAMBIOS = [(3, "Plazo de pago", "30 días", "60 días", "FECHA"),
               (5, "Precio por hora", "$40", "$46", "PLATA"),
               (7, "Día de entrega", "viernes", "lunes", "FECHA"),
               (9, "Persona de contacto", "Laura", "Diego", None),
               (12, "Informes", "mensuales", "trimestrales", None),
               (15, "Firma", "en papel", "digital", None),
               (18, "Horario de soporte", "9 a 18", "9 a 17", None)]


def p26s1(im, d, t):
    for i, (lab, col) in enumerate([("v1", (100, 116, 139)), ("v2 · NUEVA", (37, 99, 235))]):
        p = prog(t, 0.1 + i * 0.45, 0.25)
        if p <= 0:
            continue
        x, y = 70 + i * 480, 360 + i * 40
        card(d, (x, y, x + 450, y + 700), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=18)
        d.rectangle((x + 2, y + 2, x + 448, y + 72), fill=mix(col, p))
        ctext(d, y + 14, lab, font("Black", 40), mix(WHITE, p), x, x + 450)
        d.text((x + 30, y + 100), "Acuerdo con", font=font("Bold", 34), fill=mix((30, 40, 60), p))
        d.text((x + 30, y + 145), "proveedor", font=font("Bold", 34), fill=mix((30, 40, 60), p))
        for j in range(9):
            ww = 380 - ((j + i) % 3) * 70
            d.rounded_rectangle((x + 30, y + 220 + j * 48, x + 30 + ww, y + 236 + j * 48), 6, fill=mix((215, 220, 230), p))
        ctext(d, y + 640, "20 páginas", font("Bold", 32), mix((120, 130, 150), p), x, x + 450)
    pc = prog(t, DURS[0] * 0.55, 0.3)
    if pc > 0:
        d.rounded_rectangle((150, 1160, 930, 1400), 30, fill=mix(CARD, pc), outline=mix(RED, pc), width=4)
        ctext(d, 1185, "¿Qué cambió?", font("Black", 72), mix(WHITE, pc), 150, 930)
        ctext(d, 1290, "No lo dice en ningún lado", font("Bold", 46), mix(RED, pc), 150, 930)
    stamp(d, t)


def p26s3(im, d, t):
    d.text((90, 320), "7 cambios", font=font("Black", 60), fill=WHITE)
    d.rounded_rectangle((640, 322, 990, 392), 30, fill=AMBER)
    ctext(d, 332, "con su página", font("Black", 40), BG, 640, 990)
    card(d, (40, 420, 1040, 1270), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    flag = prog(t, DURS[2] * 0.62, 0.3)
    for i, (pg, tema, antes, ahora, tag) in enumerate(P26_CAMBIOS):
        p = prog(t, 0.15 + i * DURS[2] * 0.075, 0.25)
        if p <= 0:
            continue
        yy = 440 + i * 118
        if i:
            d.line((70, yy - 8, 1010, yy - 8), fill=mix((230, 232, 238), p), width=2)
        if tag and flag > 0:
            d.rounded_rectangle((52, yy - 4, 1028, yy + 104), 16, fill=(255, 255, 255), outline=mix(RED, flag), width=4)
        d.rounded_rectangle((70, yy + 8, 200, yy + 56), 18, fill=mix((37, 99, 235), p))
        ctext(d, yy + 12, f"pág. {pg}", font("Black", 30), mix(WHITE, p), 70, 200)
        d.text((220, yy + 6), tema, font=font("ExtraBold", 40), fill=mix((30, 40, 60), p))
        d.text((220, yy + 58), antes, font=font("Medium", 34), fill=mix((150, 155, 170), p))
        wa = d.textlength(antes, font=font("Medium", 34))
        d.line((220, yy + 78, 220 + wa, yy + 78), fill=mix((150, 155, 170), p), width=3)
        d.text((235 + wa, yy + 56), "→ " + ahora, font=font("Bold", 34), fill=mix((22, 163, 74), p))
        if tag and flag > 0:
            d.rounded_rectangle((850, yy + 30, 1010, yy + 80), 22, fill=mix(RED, flag))
            ctext(d, yy + 36, tag, font("Black", 32), mix(WHITE, flag), 850, 1010)
    if flag > 0:
        d.rounded_rectangle((120, 1300, 960, 1410), 30, fill=mix(GREEN, flag))
        ctext(d, 1318, "Antes → ahora, sin releer", font("Black", 46), mix(BG, flag), 120, 960)


P26_PROMPT = ("Compará estas dos versiones del documento y listame todos los cambios: para cada uno, la página, "
              "lo que decía antes y lo que dice ahora. Poné arriba los que cambian plata o fechas. "
              "Si no estás seguro de un cambio, marcalo \"revisar\", no lo inventes.")


# ---------- Parte 27: 15 facturas vencidas -> 15 mails de cobro ----------
P27_FACT = [("Cliente 01", "0412", "$ 84.300", 12), ("Cliente 02", "0398", "$ 26.900", 47),
            ("Cliente 03", "0377", "$ 152.000", 71), ("Cliente 04", "0421", "$ 9.750", 5),
            ("Cliente 05", "0385", "[FALTA]", 38), ("Cliente 06", "0360", "$ 61.200", 90)]


def p27_tone(dias):
    if dias < 30:
        return "AMABLE", (22, 163, 74)
    if dias <= 60:
        return "FIRME", (217, 119, 6)
    return "LLAMAR", RED


def p27s1(im, d, t):
    card(d, (60, 330, 1020, 430), fill=CARD, outline=LINE, r=26)
    n = int(min(15, 1 + t * 7))
    d.text((100, 350), "Facturas vencidas", font=font("Bold", 44), fill=WHITE)
    d.rounded_rectangle((800, 345, 990, 415), 30, fill=RED)
    ctext(d, 352, str(n), font("Black", 46), WHITE, 800, 990)
    card(d, (60, 460, 1020, 1210), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    hdr = [("Cliente", 95), ("Factura", 380), ("Monto", 580), ("Días", 860)]
    d.rectangle((62, 462, 1018, 540), fill=(226, 232, 240))
    for txt, x in hdr:
        d.text((x, 478), txt, font=font("ExtraBold", 36), fill=(40, 50, 70))
    for i, (cli, fac, monto, dias) in enumerate(P27_FACT):
        p = prog(t, 0.12 + i * 0.22, 0.25)
        if p <= 0:
            continue
        yy = 560 + i * 104
        if i:
            d.line((80, yy - 10, 1000, yy - 10), fill=mix((230, 232, 238), p), width=2)
        d.text((95, yy + 14), cli, font=font("Medium", 36), fill=mix((30, 40, 60), p))
        d.text((380, yy + 14), "N.º " + fac, font=font("Medium", 36), fill=mix((30, 40, 60), p))
        d.text((580, yy + 14), monto, font=font("Bold", 36), fill=mix(RED if monto == "[FALTA]" else (30, 40, 60), p))
        d.text((860, yy + 14), str(dias), font=font("Bold", 36), fill=mix((30, 40, 60), p))
    p = prog(t, DURS[0] * 0.62, 0.25)
    if p > 0:
        d.rounded_rectangle((150, 1250, 930, 1360), 30, fill=mix(RED, p))
        ctext(d, 1268, "15 mails por escribir", font("Black", 56), mix(WHITE, p), 150, 930)
    stamp(d, t)


def p27s3(im, d, t):
    d.text((90, 320), "15 mails", font=font("Black", 60), fill=WHITE)
    d.rounded_rectangle((600, 322, 990, 392), 30, fill=AMBER)
    ctext(d, 332, "listos para revisar", font("Black", 38), BG, 600, 990)
    for i, (cli, fac, monto, dias) in enumerate(P27_FACT[:5]):
        p = prog(t, 0.15 + i * DURS[2] * 0.12, 0.25)
        if p <= 0:
            continue
        yy = 425 + i * 172
        card(d, (50, yy, 1030, yy + 156), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=20)
        d.text((80, yy + 16), "Para: " + cli, font=font("ExtraBold", 38), fill=mix((30, 40, 60), p))
        d.text((80, yy + 66), f"Asunto: Factura N.º {fac} vencida", font=font("Medium", 32), fill=mix((90, 100, 120), p))
        x = 80
        for chip, col in [(monto, RED if monto == "[FALTA]" else (37, 99, 235)), (f"{dias} días", (100, 116, 139))]:
            w = d.textlength(chip, font=font("Black", 30)) + 40
            d.rounded_rectangle((x, yy + 108, x + w, yy + 148), 18, fill=mix(col, p))
            d.text((x + 20, yy + 111), chip, font=font("Black", 30), fill=mix(WHITE, p))
            x += w + 16
        ec = mix((205, 110, 70), p)
        d.rectangle((900, yy + 30, 990, yy + 90), outline=ec, width=5)
        d.line((900, yy + 30, 945, yy + 64, 990, yy + 30), fill=ec, width=5)
    p = prog(t, DURS[2] * 0.72, 0.3)
    if p > 0:
        d.rounded_rectangle((120, 1300, 960, 1410), 30, fill=mix(GREEN, p))
        ctext(d, 1318, "+10 más · cada uno con sus datos", font("Black", 44), mix(BG, p), 120, 960)


def p27s4(im, d, t):
    prompt_scene(P27_PROMPT)(im, d, t)
    rows = [("menos de 30 días", "AMABLE", (22, 163, 74)), ("30 a 60 días", "FIRME", (217, 119, 6)), ("más de 60", "LLAMAR", RED)]
    for i, (lab, tag, col) in enumerate(rows):
        p = prog(t, DURS[3] * 0.72 + i * 0.12, 0.2)
        if p <= 0:
            continue
        x = 70 + i * 322
        d.rounded_rectangle((x, 1405, x + 300, 1470), 26, fill=mix(col, p))
        ctext(d, 1414, tag, font("Black", 40), mix(WHITE, p), x, x + 300)


P27_PROMPT = ("Con esta planilla de facturas vencidas, escribí un mail de cobro por cliente con su factura, monto "
              "y días de atraso. Tono: menos de 30 días, amable; de 30 a 60, firme; más de 60, pedí una llamada. "
              "Si falta un dato, poné [FALTA], no lo inventes.")


# ---------- Parte 28: planilla de stock de 200 productos -> 12 para reponer ----------
P28_ROWS = [("Resma A4", 18, 6), ("Tóner negro", 2, 1), ("Café 1 kg", 5, 1),
            ("Guantes M", 40, 10), ("Cinta de embalar", 12, 2), ("Bolsas 40x60", 150, 50)]
P28_PROV = [("Proveedor A", 5), ("Proveedor B", 4), ("Proveedor C", 3)]


def p28_col(dias):
    if dias <= 3:
        return RED
    if dias <= 5:
        return (217, 119, 6)
    return (100, 116, 139)


def p28s1(im, d, t):
    card(d, (60, 330, 1020, 430), fill=CARD, outline=LINE, r=26)
    n = int(min(200, 8 + t * 60))
    d.text((100, 350), "Stock", font=font("Bold", 44), fill=WHITE)
    d.rounded_rectangle((760, 345, 990, 415), 30, fill=RED)
    ctext(d, 352, str(n), font("Black", 46), WHITE, 760, 990)
    card(d, (60, 460, 1020, 1210), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    hdr = [("Producto", 95), ("Stock", 600), ("Vende/día", 790)]
    d.rectangle((62, 462, 1018, 540), fill=(226, 232, 240))
    for txt, x in hdr:
        d.text((x, 478), txt, font=font("ExtraBold", 36), fill=(40, 50, 70))
    for i, (prod, st, vd) in enumerate(P28_ROWS):
        p = prog(t, 0.12 + i * 0.22, 0.25)
        if p <= 0:
            continue
        yy = 560 + i * 104
        if i:
            d.line((80, yy - 10, 1000, yy - 10), fill=mix((230, 232, 238), p), width=2)
        d.text((95, yy + 14), prod, font=font("Medium", 36), fill=mix((30, 40, 60), p))
        d.text((600, yy + 14), str(st), font=font("Bold", 36), fill=mix((30, 40, 60), p))
        d.text((790, yy + 14), str(vd), font=font("Bold", 36), fill=mix((30, 40, 60), p))
    p = prog(t, DURS[0] * 0.62, 0.25)
    if p > 0:
        d.rounded_rectangle((150, 1250, 930, 1360), 30, fill=mix(RED, p))
        ctext(d, 1268, "Pedido: el viernes", font("Black", 56), mix(WHITE, p), 150, 930)
    stamp(d, t)


def p28s3(im, d, t):
    d.text((90, 320), "12 para reponer", font=font("Black", 60), fill=WHITE)
    for i, (prod, st, vd) in enumerate(sorted(P28_ROWS, key=lambda r_: r_[1] // r_[2])):
        p = prog(t, 0.15 + i * DURS[2] * 0.1, 0.25)
        if p <= 0:
            continue
        dias = st // vd
        yy = 425 + i * 140
        card(d, (50, yy, 1030, yy + 124), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=20)
        d.text((80, yy + 16), prod, font=font("ExtraBold", 40), fill=mix((30, 40, 60), p))
        d.text((80, yy + 70), f"stock {st} · vende {vd} por día", font=font("Medium", 30), fill=mix((90, 100, 120), p))
        chip = f"quedan {dias} días"
        w = d.textlength(chip, font=font("Black", 34)) + 44
        d.rounded_rectangle((1000 - w, yy + 34, 1000, yy + 90), 24, fill=mix(p28_col(dias), p))
        d.text((1000 - w + 22, yy + 39), chip, font=font("Black", 34), fill=mix(WHITE, p))
    p = prog(t, DURS[2] * 0.72, 0.3)
    if p > 0:
        d.rounded_rectangle((120, 1300, 960, 1410), 30, fill=mix(GREEN, p))
        ctext(d, 1318, "+6 más · ordenados por urgencia", font("Black", 44), mix(BG, p), 120, 960)


def p28s4(im, d, t):
    prompt_scene(P28_PROMPT)(im, d, t)
    for i, (prov, n) in enumerate(P28_PROV):
        p = prog(t, DURS[3] * 0.62 + i * 0.12, 0.2)
        if p <= 0:
            continue
        x = 70 + i * 322
        d.rounded_rectangle((x, 1405, x + 300, 1470), 26, fill=mix((37, 99, 235), p))
        ctext(d, 1417, f"Prov. {prov[-1]} · {n}", font("Black", 36), mix(WHITE, p), x, x + 300)


P28_PROMPT = ("Con esta planilla de stock y lo que vendí las últimas 4 semanas, decime qué productos hay que "
              "reponer: los que tienen menos de 7 días de stock. Para cada uno, cuántos días le quedan y cuánto "
              "pedir para 30 días. Después armá un pedido por proveedor. Si falta un dato, poné [FALTA].")


# ---------- Parte 29: un mes de fichadas de 9 personas -> horas extra ----------
P29_ROWS = [("Ana", "lun 3", "08:02", "19:15"), ("Bruno", "lun 3", "08:30", "17:31"),
            ("Carla", "mar 4", "07:55", "18:40"), ("Diego", "mar 4", "09:10", None),
            ("Elena", "mié 5", "08:00", "18:05"), ("Fede", "mié 5", "08:45", "17:50")]
P29_EXTRA = [("Ana", 14, "6 días: 3, 4, 10, 11, 17, 24"), ("Bruno", 11, "5 días: 3, 9, 16, 23, 30"),
             ("Carla", 8, "4 días: 4, 12, 18, 26"), ("Diego", 6, "3 días: 2, 10, 19"),
             ("Elena", 3, "2 días: 5, 25")]


def p29s1(im, d, t):
    card(d, (60, 330, 1020, 430), fill=CARD, outline=LINE, r=26)
    n = int(min(9, 1 + t * 3))
    d.text((100, 350), "Fichadas · el mes", font=font("Bold", 44), fill=WHITE)
    d.rounded_rectangle((700, 345, 990, 415), 30, fill=RED)
    ctext(d, 352, f"{n} personas", font("Black", 42), WHITE, 700, 990)
    card(d, (60, 460, 1020, 1210), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    hdr = [("Nombre", 95), ("Día", 390), ("Entra", 600), ("Sale", 820)]
    d.rectangle((62, 462, 1018, 540), fill=(226, 232, 240))
    for txt, x in hdr:
        d.text((x, 478), txt, font=font("ExtraBold", 36), fill=(40, 50, 70))
    for i, (nom, dia, ent, sal) in enumerate(P29_ROWS):
        p = prog(t, 0.12 + i * 0.22, 0.25)
        if p <= 0:
            continue
        yy = 560 + i * 104
        if i:
            d.line((80, yy - 10, 1000, yy - 10), fill=mix((230, 232, 238), p), width=2)
        c = mix((30, 40, 60), p)
        d.text((95, yy + 14), nom, font=font("Medium", 36), fill=c)
        d.text((390, yy + 14), dia, font=font("Medium", 36), fill=c)
        d.text((600, yy + 14), ent, font=font("Bold", 36), fill=c)
        if sal:
            d.text((820, yy + 14), sal, font=font("Bold", 36), fill=c)
        else:
            d.text((820, yy + 14), "— ?", font=font("Black", 36), fill=mix(RED, p))
    p = prog(t, DURS[0] * 0.62, 0.25)
    if p > 0:
        d.rounded_rectangle((120, 1250, 960, 1360), 30, fill=mix(RED, p))
        ctext(d, 1268, "Horas extra: mañana", font("Black", 56), mix(WHITE, p), 120, 960)
    stamp(d, t)


def p29s3(im, d, t):
    d.text((90, 320), "5 con horas extra", font=font("Black", 60), fill=WHITE)
    for i, (nom, hs, dias) in enumerate(P29_EXTRA):
        p = prog(t, 0.15 + i * DURS[2] * 0.12, 0.25)
        if p <= 0:
            continue
        yy = 425 + i * 160
        card(d, (50, yy, 1030, yy + 140), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=20)
        d.text((80, yy + 18), nom, font=font("ExtraBold", 44), fill=mix((30, 40, 60), p))
        d.text((80, yy + 80), dias, font=font("Medium", 30), fill=mix((90, 100, 120), p))
        chip = f"+{hs} h"
        w = d.textlength(chip, font=font("Black", 44)) + 50
        d.rounded_rectangle((1000 - w, yy + 38, 1000, yy + 102), 28, fill=mix((37, 99, 235), p))
        d.text((1000 - w + 25, yy + 43), chip, font=font("Black", 44), fill=mix(WHITE, p))
    p = prog(t, DURS[2] * 0.72, 0.3)
    if p > 0:
        d.rounded_rectangle((120, 1270, 960, 1380), 30, fill=mix(GREEN, p))
        ctext(d, 1288, "Total: 42 h · día por día", font("Black", 46), mix(BG, p), 120, 960)


def p29s4(im, d, t):
    prompt_scene(P29_PROMPT)(im, d, t)
    p = prog(t, DURS[3] * 0.62, 0.2)
    if p > 0:
        d.rounded_rectangle((170, 1400, 910, 1475), 30, fill=mix(RED, p))
        ctext(d, 1412, "4 días sin fichar → revisar", font("Black", 42), mix(WHITE, p), 170, 910)


P29_PROMPT = ("Te paso las fichadas del mes: entrada y salida de cada persona, día por día. La jornada es de "
              "[HORAS] horas. Decime quién hizo horas extra: el total de cada persona y en qué días. No completes "
              "nada: si un día falta la entrada o la salida, ponelo aparte como \"sin fichar\" para revisarlo.")


# ---------- Parte 30: manual de 40 páginas -> las 10 preguntas del nuevo ----------
P30_TOC = [("1. Horarios y fichada", 4), ("2. Vestimenta", 6), ("3. Sueldo y recibos", 9),
           ("4. Vacaciones y licencias", 12), ("5. Trabajo desde casa", 15), ("6. Sistemas y accesos", 21),
           ("7. Gastos y reintegros", 27)]
P30_Q = [("¿A qué hora entro?", 4), ("¿Hay ropa obligatoria?", 6), ("¿Cuándo cobro?", 9),
         ("¿Cómo pido vacaciones?", 12), ("¿Y si me enfermo?", 13), ("¿Puedo trabajar desde casa?", 15),
         ("¿Cómo entro al sistema?", 21), ("¿A quién pido una compu?", 22), ("¿Cómo cargo un gasto?", 27),
         ("¿Quién es mi referente?", 3)]


def p30s1(im, d, t):
    card(d, (60, 330, 1020, 430), fill=CARD, outline=LINE, r=26)
    n = int(min(40, 2 + t * 14))
    d.text((100, 350), "Manual del empleado", font=font("Bold", 44), fill=WHITE)
    d.rounded_rectangle((700, 345, 990, 415), 30, fill=RED)
    ctext(d, 352, f"{n} páginas", font("Black", 42), WHITE, 700, 990)
    card(d, (60, 460, 1020, 1210), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    d.rectangle((62, 462, 1018, 540), fill=(226, 232, 240))
    d.text((95, 478), "Índice", font=font("ExtraBold", 36), fill=(40, 50, 70))
    d.text((870, 478), "pág.", font=font("ExtraBold", 36), fill=(40, 50, 70))
    for i, (cap, pg) in enumerate(P30_TOC):
        p = prog(t, 0.12 + i * 0.2, 0.25)
        if p <= 0:
            continue
        yy = 560 + i * 90
        c = mix((30, 40, 60), p)
        d.text((95, yy + 10), cap, font=font("Medium", 38), fill=c)
        d.text((890, yy + 10), str(pg), font=font("Bold", 38), fill=c)
    p = prog(t, DURS[0] * 0.6, 0.25)
    if p > 0:
        d.rounded_rectangle((120, 1250, 960, 1360), 30, fill=mix(RED, p))
        ctext(d, 1268, "Entra el lunes · no lo lee", font("Black", 52), mix(WHITE, p), 120, 960)
    stamp(d, t)


def p30s3(im, d, t):
    d.text((90, 320), "10 preguntas del nuevo", font=font("Black", 58), fill=WHITE)
    for i, (q, pg) in enumerate(P30_Q):
        p = prog(t, 0.1 + i * DURS[2] * 0.06, 0.2)
        if p <= 0:
            continue
        yy = 415 + i * 86
        card(d, (50, yy, 1030, yy + 74), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=16)
        d.text((80, yy + 14), q, font=font("Bold", 38), fill=mix((30, 40, 60), p))
        chip = f"pág. {pg}"
        f = font("Black", 34)
        w = d.textlength(chip, font=f) + 40
        d.rounded_rectangle((1010 - w, yy + 12, 1010, yy + 62), 24, fill=mix((37, 99, 235), p))
        d.text((1010 - w + 20, yy + 16), chip, font=f, fill=mix(WHITE, p))
    p = prog(t, DURS[2] * 0.72, 0.3)
    if p > 0:
        d.rounded_rectangle((120, 1290, 960, 1390), 30, fill=mix(GREEN, p))
        ctext(d, 1305, "Respuesta corta + su página", font("Black", 46), mix(BG, p), 120, 960)


def p30s4(im, d, t):
    prompt_scene(P30_PROMPT)(im, d, t)
    p = prog(t, DURS[3] * 0.62, 0.2)
    if p > 0:
        d.rounded_rectangle((110, 1400, 970, 1475), 30, fill=mix(RED, p))
        ctext(d, 1412, "+3 que el manual no responde", font("Black", 42), mix(WHITE, p), 110, 970)


P30_PROMPT = ("Te paso el manual del empleado. Armame las 10 preguntas que más hace alguien nuevo la primera "
              "semana, cada una con una respuesta de 2 renglones y la página donde lo dice. Usá solo lo que dice "
              "el manual. Las preguntas típicas que el manual no responde, ponelas aparte.")


# ---------- Parte 31: inventario de 60 computadoras -> cuáles renovar primero ----------
P31_ROWS = [("PC-03", "2015", "4 GB", "HDD"), ("PC-11", "2021", "16 GB", "SSD"),
            ("PC-14", "2016", "4 GB", "HDD"), ("PC-22", "2019", "8 GB", "SSD"),
            ("PC-27", None, "8 GB", "HDD"), ("PC-35", "2017", "4 GB", "HDD")]
P31_TOP = [("PC-03 · Recepción", "2015 · 4 GB · disco HDD", 3), ("PC-14 · Compras", "2016 · 4 GB · disco HDD", 3),
           ("PC-35 · Sala 2", "2017 · 4 GB · disco HDD", 2), ("PC-08 · Caja", "2016 · 8 GB · disco HDD", 2),
           ("PC-41 · Depósito", "2017 · 4 GB · SSD", 1), ("PC-19 · Secretaría", "2018 · 8 GB · disco HDD", 1)]


def p31_col(n):
    if n >= 3:
        return RED
    if n == 2:
        return (217, 119, 6)
    return (37, 99, 235)


def p31s1(im, d, t):
    card(d, (60, 330, 1020, 430), fill=CARD, outline=LINE, r=26)
    n = int(min(60, 3 + t * 20))
    d.text((100, 350), "Inventario · PCs", font=font("Bold", 44), fill=WHITE)
    d.rounded_rectangle((640, 345, 990, 415), 30, fill=RED)
    ctext(d, 352, f"{n} equipos", font("Black", 42), WHITE, 640, 990)
    card(d, (60, 460, 1020, 1210), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    hdr = [("Equipo", 95), ("Año", 360), ("RAM", 560), ("Disco", 790)]
    d.rectangle((62, 462, 1018, 540), fill=(226, 232, 240))
    for txt, x in hdr:
        d.text((x, 478), txt, font=font("ExtraBold", 36), fill=(40, 50, 70))
    for i, (pc, an, ram, disco) in enumerate(P31_ROWS):
        p = prog(t, 0.12 + i * 0.22, 0.25)
        if p <= 0:
            continue
        yy = 560 + i * 104
        if i:
            d.line((80, yy - 10, 1000, yy - 10), fill=mix((230, 232, 238), p), width=2)
        c = mix((30, 40, 60), p)
        d.text((95, yy + 14), pc, font=font("Bold", 36), fill=c)
        if an:
            d.text((360, yy + 14), an, font=font("Medium", 36), fill=c)
        else:
            d.text((360, yy + 14), "— ?", font=font("Black", 36), fill=mix(RED, p))
        d.text((560, yy + 14), ram, font=font("Medium", 36), fill=c)
        d.text((790, yy + 14), disco, font=font("Medium", 36), fill=c)
    p = prog(t, DURS[0] * 0.6, 0.25)
    if p > 0:
        d.rounded_rectangle((120, 1250, 960, 1360), 30, fill=mix(RED, p))
        ctext(d, 1268, "¿Cuáles cambio primero?", font("Black", 54), mix(WHITE, p), 120, 960)
    stamp(d, t)


def p31s3(im, d, t):
    d.text((90, 320), "8 para cambiar ya", font=font("Black", 60), fill=WHITE)
    for i, (pc, det, fallas) in enumerate(P31_TOP):
        p = prog(t, 0.15 + i * DURS[2] * 0.1, 0.25)
        if p <= 0:
            continue
        yy = 425 + i * 140
        card(d, (50, yy, 1030, yy + 124), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=20)
        d.text((80, yy + 16), f"{i + 1}. {pc}", font=font("ExtraBold", 40), fill=mix((30, 40, 60), p))
        d.text((80, yy + 70), det, font=font("Medium", 30), fill=mix((90, 100, 120), p))
        chip = f"{fallas} falla" + ("s" if fallas > 1 else "")
        f = font("Black", 34)
        w = d.textlength(chip, font=f) + 44
        d.rounded_rectangle((1000 - w, yy + 34, 1000, yy + 90), 24, fill=mix(p31_col(fallas), p))
        d.text((1000 - w + 22, yy + 39), chip, font=f, fill=mix(WHITE, p))
    p = prog(t, DURS[2] * 0.72, 0.3)
    if p > 0:
        d.rounded_rectangle((120, 1300, 960, 1410), 30, fill=mix(GREEN, p))
        ctext(d, 1318, "+2 más · y por qué va cada una", font("Black", 44), mix(BG, p), 120, 960)


def p31s4(im, d, t):
    prompt_scene(P31_PROMPT)(im, d, t)
    p = prog(t, DURS[3] * 0.62, 0.2)
    if p > 0:
        d.rounded_rectangle((170, 1400, 910, 1475), 30, fill=mix(RED, p))
        ctext(d, 1412, "5 sin dato → revisar", font("Black", 42), mix(WHITE, p), 170, 910)


P31_PROMPT = ("Te paso el inventario de las computadoras: año de compra, memoria, disco y fallas del último año. "
              "Ordenalas de la más urgente a la menos urgente para renovar, con una línea de por qué va cada una. "
              "No adivines: si falta el año u otro dato, marcala \"revisar\" y no la ordenes.")


# ---------- Parte 32: 120 tickets de soporte -> los 5 problemas que más se repiten ----------
P32_ROWS = [("#1043", "La impresora no imprime", "lun"), ("#1044", "Me bloqueó la contraseña", "lun"),
            ("#1047", "Se corta el wifi en la sala", "mar"), ("#1051", "La impresora de nuevo…", "mar"),
            ("#1058", "El proyector no da imagen", "mié"), ("#1062", "Outlook no sincroniza", "jue")]
P32_TOP = [("Impresora no imprime", "Cola trabada · driver viejo", 31), ("Contraseña bloqueada", "Vence cada 30 días sin aviso", 24),
           ("Wifi que se corta", "Un solo punto de acceso", 18), ("Outlook no sincroniza", "Perfil dañado tras update", 12),
           ("Proyector sin imagen", "Cable HDMI suelto en el atril", 9)]


def p32s1(im, d, t):
    card(d, (60, 330, 1020, 430), fill=CARD, outline=LINE, r=26)
    n = int(min(120, 6 + t * 40))
    d.text((100, 350), "Soporte · el mes", font=font("Bold", 44), fill=WHITE)
    d.rounded_rectangle((640, 345, 990, 415), 30, fill=RED)
    ctext(d, 352, f"{n} tickets", font("Black", 42), WHITE, 640, 990)
    card(d, (60, 460, 1020, 1210), fill=(255, 255, 255), outline=(200, 205, 215), r=24)
    hdr = [("N.º", 95), ("Pedido", 270), ("Día", 900)]
    d.rectangle((62, 462, 1018, 540), fill=(226, 232, 240))
    for txt, x in hdr:
        d.text((x, 478), txt, font=font("ExtraBold", 36), fill=(40, 50, 70))
    for i, (num, txt, dia) in enumerate(P32_ROWS):
        p = prog(t, 0.12 + i * 0.22, 0.25)
        if p <= 0:
            continue
        yy = 560 + i * 104
        if i:
            d.line((80, yy - 10, 1000, yy - 10), fill=mix((230, 232, 238), p), width=2)
        c = mix((30, 40, 60), p)
        d.text((95, yy + 14), num, font=font("Bold", 34), fill=mix((90, 100, 120), p))
        d.text((270, yy + 14), txt, font=font("Medium", 36), fill=c)
        d.text((900, yy + 14), dia, font=font("Medium", 34), fill=c)
    p = prog(t, DURS[0] * 0.6, 0.25)
    if p > 0:
        d.rounded_rectangle((120, 1250, 960, 1360), 30, fill=mix(RED, p))
        ctext(d, 1268, "¿Qué se repite más?", font("Black", 54), mix(WHITE, p), 120, 960)
    stamp(d, t)


def p32s3(im, d, t):
    d.text((90, 320), "Los 5 que más se repiten", font=font("Black", 56), fill=WHITE)
    for i, (prob, sol, n) in enumerate(P32_TOP):
        p = prog(t, 0.15 + i * DURS[2] * 0.11, 0.25)
        if p <= 0:
            continue
        yy = 420 + i * 165
        card(d, (50, yy, 1030, yy + 148), fill=mix((255, 255, 255), p), outline=mix((200, 205, 215), p), r=20)
        d.text((80, yy + 14), f"{i + 1}. {prob}", font=font("ExtraBold", 40), fill=mix((30, 40, 60), p))
        bw = int(560 * n / 31 * p)
        d.rounded_rectangle((80, yy + 70, 80 + max(bw, 12), yy + 86), 8, fill=mix(RED if i == 0 else (217, 119, 6) if i < 3 else (37, 99, 235), p))
        d.text((80, yy + 96), "Fondo: " + sol, font=font("Medium", 30), fill=mix((22, 120, 60), p))
        chip = f"{n} veces"
        f = font("Black", 34)
        w = d.textlength(chip, font=f) + 44
        d.rounded_rectangle((1000 - w, yy + 20, 1000, yy + 76), 24, fill=mix((30, 40, 60), p))
        d.text((1000 - w + 22, yy + 25), chip, font=f, fill=mix(WHITE, p))
    p = prog(t, DURS[2] * 0.72, 0.3)
    if p > 0:
        d.rounded_rectangle((120, 1270, 960, 1380), 30, fill=mix(GREEN, p))
        ctext(d, 1288, "94 de 120 · con solución de fondo", font("Black", 42), mix(BG, p), 120, 960)


def p32s4(im, d, t):
    prompt_scene(P32_PROMPT)(im, d, t)
    p = prog(t, DURS[3] * 0.55, 0.2)
    if p > 0:
        d.rounded_rectangle((170, 1400, 910, 1475), 30, fill=mix(GREEN, p))
        ctext(d, 1412, "3 tickets de ejemplo c/u", font("Black", 42), mix(BG, p), 170, 910)


P32_PROMPT = ("Te paso los tickets de soporte del mes. Agrupalos por problema y decime los 5 que más se repiten, "
              "con cuántos tickets tiene cada uno (contalos, no estimes) y una solución de fondo para que no vuelva. "
              "De cada problema mostrame 3 números de ticket de ejemplo.")


# ---------- Short suelto: "Mi IA usa 3 conectores a las 3:47" (3/12) ----------
K_PLUGS = [("Mac", (96, 165, 250)), ("Chrome", (34, 197, 94)), ("Proyecto", (205, 110, 70))]


def plug(d, cx, cy, name, color, on):
    c = color if on else (70, 80, 100)
    if on:
        d.ellipse((cx - 120, cy - 120, cx + 120, cy + 120), fill=mix(color, 0.25))
    d.rounded_rectangle((cx - 85, cy - 85, cx + 85, cy + 85), 30, fill=(30, 40, 60), outline=c, width=6)
    d.rounded_rectangle((cx - 42, cy - 30, cx - 22, cy + 22), 8, fill=c)
    d.rounded_rectangle((cx + 22, cy - 30, cx + 42, cy + 22), 8, fill=c)
    ctext(d, cy + 110, name, font("Black", 50), c if on else MUTED, cx - 170, cx + 170)


def plugs_row(d, y, n_on):
    for i, (name, col) in enumerate(K_PLUGS):
        plug(d, 200 + i * 340, y, name, col, i < n_on)


def k1(im, d, t):
    moon(d, 175, 390, 55)
    ctext(d, 330, "CADA MADRUGADA", font("Black", 66), WHITE, 230, W)
    card(d, (240, 470, 840, 700), fill=CARD, outline=LINE, r=30)
    ctext(d, 480, "03:47", font("Black", 190), YEL, 240, 840)
    ctext(d, 760, "3 CONECTORES", font("Black", 86), WHITE)
    n_on = sum(1 for i in range(3) if t > DURS[0] * (0.3 + i * 0.15))
    plugs_row(d, 1060, n_on)
    stamp(d, t)


K_TERM = ["$ python3 radar.py", "4 videos nuevos", "bajando 4 de 4…  ✓", "whisper → texto  ✓"]


def k2(im, d, t):
    ctext(d, 320, "1 · MI MAC", font("Black", 80), (96, 165, 250))
    card(d, (60, 450, 1020, 900), fill=(15, 23, 42), outline=(96, 165, 250), r=26, width=4)
    for i, ln in enumerate(K_TERM):
        p = prog(t, DURS[1] * (0.05 + i * 0.13), 0.2)
        if p > 0:
            d.text((110, 490 + i * 95), ln, font=font("Bold", 50), fill=mix((134, 239, 172) if "✓" in ln else WHITE, p))
    pw = prog(t, DURS[1] * 0.45, 0.3)
    if pw > 0:
        card(d, (60, 950, 1020, 1120), fill=mix(CARD, pw), outline=mix(LINE, pw), r=26)
        wave_bars(d, t, 100, 975, 360, 120, pw)
        ctext(d, 990, "→", font("Black", 90), mix(YEL, pw), 460, 600)
        for j in range(3):
            d.rounded_rectangle((620, 985 + j * 40, 620 + int((340 - j * 70) * pw), 1007 + j * 40), 8, fill=mix(WHITE, pw))
    pc = prog(t, DURS[1] * 0.7, 0.3)
    if pc > 0:
        d.rounded_rectangle((150, 1170, 930, 1290), 34, fill=mix((96, 165, 250), pc))
        ctext(d, 1188, "video → texto", font("Black", 66), mix(BG, pc), 150, 930)


K_REELS = [("Reel A", "28,8 K envíos"), ("Reel B", "24,3 K envíos"), ("Reel C", "11,9 K envíos")]


def k3(im, d, t):
    ctext(d, 320, "2 · CHROME", font("Black", 80), (34, 197, 94))
    browser(d, 440, 1150, "reels · los más compartidos")
    for i, (name, n) in enumerate(K_REELS):
        p = prog(t, DURS[2] * (0.08 + i * 0.14), 0.25)
        if p <= 0:
            continue
        y = 570 + i * 185
        card(d, (100, y, 980, y + 160), fill=mix((255, 255, 255), p), outline=mix((210, 215, 225), p), r=20)
        d.rounded_rectangle((125, y + 22, 225, y + 138), 14, fill=mix((40, 50, 70), p))
        d.polygon([(160, y + 55), (160, y + 105), (200, y + 80)], fill=mix(WHITE, p))
        d.text((260, y + 25), name, font=font("Black", 52), fill=mix((30, 40, 60), p))
        d.text((260, y + 90), n, font=font("Bold", 44), fill=mix((22, 140, 70), p))
    pl = prog(t, DURS[2] * 0.6, 0.3)
    if pl > 0:
        d.rounded_rectangle((150, 1200, 930, 1340), 34, fill=mix(AMBER, pl))
        d.rounded_rectangle((200, 1255, 270, 1320), 10, fill=mix(BG, pl))
        d.arc((210, 1220, 260, 1275), 180, 360, fill=mix(BG, pl), width=9)
        ctext(d, 1235, "solo lectura", font("Black", 66), mix(BG, pl), 270, 930)


K_DOC = [("## 2026-12-03", (110, 120, 140), False), ("Gancho · Estructura · Por qué pegó", (60, 70, 90), False),
         ("### PARA PRODUCIR HOY", (205, 110, 70), True), ("La idea del video de la noche", (60, 70, 90), True)]


def k4(im, d, t):
    ctext(d, 320, "3 · MI PROYECTO", font("Black", 80), (205, 110, 70))
    card(d, (60, 450, 1020, 1300), fill=(255, 255, 255), outline=(210, 215, 225), r=30)
    d.text((110, 490), "radar-virales.md", font=font("Black", 56), fill=(30, 40, 60))
    d.text((110, 565), "03/12 · 03:47", font=font("Medium", 40), fill=(110, 120, 140))
    d.line((110, 630, 970, 630), fill=(225, 228, 235), width=3)
    for i, (ln, col, hl) in enumerate(K_DOC):
        p = prog(t, DURS[3] * (0.08 + i * 0.12), 0.25)
        if p <= 0:
            continue
        y = 680 + i * 140
        if hl:
            ph = prog(t, DURS[3] * 0.55, 0.3)
            if ph > 0:
                d.rounded_rectangle((95, y - 15, 985, y + 95), 18, fill=mix((255, 236, 150), ph * p))
        d.text((125, y + 10), ln, font=font("Black" if hl else "Bold", 50 if hl else 42), fill=mix(col, p))
    pc = prog(t, DURS[3] * 0.7, 0.3)
    if pc > 0:
        d.rounded_rectangle((150, 1340, 930, 1450), 34, fill=mix(GREEN, pc))
        ctext(d, 1356, "listo para la noche", font("Black", 58), mix(BG, pc), 150, 930)


def k5(im, d, t):
    plugs_row(d, 420, 3)
    ctext(d, 640, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 780, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 1030, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 1105, "con su prompt, gratis", font("Medium", 48), MUTED)
    by = 1220 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Short suelto: "Pago 200 dólares de IA y trabaja 4 turnos" (4/12) ----------
U_TURNS = [("03:47", "radar de virales", (96, 165, 250)), ("07:41", "novedad del día", (245, 158, 11)),
           ("21:43", "arma este video", (205, 110, 70)), ("23:13", "contesta comentarios", (34, 197, 94))]


def u_bar(d, y, val):
    """Barra de progreso NN / 04 (val puede ser fraccionario para animar)."""
    card(d, (60, y, 1020, y + 100), fill=CARD, outline=LINE, r=26)
    if val > 0:
        d.rounded_rectangle((66, y + 6, 66 + int(948 * min(1.0, val / 4)), y + 94), 22, fill=(34, 120, 70))
    ctext(d, y + 18, f"TURNOS   {int(val + 0.001):02d} / 04", font("Black", 56), WHITE)


def u_rows(d, t, done, active=None, pa=1.0, x1=600):
    for i, (hh, lab, col) in enumerate(U_TURNS):
        y = 450 + i * 245
        is_done = i < done
        is_act = i == active
        oc = GREEN if is_done else (YEL if is_act else LINE)
        card(d, (60, y, x1, y + 220), fill=CARD, outline=oc, r=26, width=5 if (is_done or is_act) else 2)
        if is_done:
            d.ellipse((90, y + 72, 166, y + 148), fill=GREEN)
            d.line((108, y + 110, 124, y + 128), fill=BG, width=9)
            d.line((124, y + 128, 150, y + 92), fill=BG, width=9)
        else:
            d.ellipse((90, y + 72, 166, y + 148), outline=(90, 100, 120), width=5)
        d.text((190, y + 22), f"TURNO {i + 1}", font=font("Black", 36), fill=MUTED)
        hc = col if (is_done or is_act) else (90, 100, 120)
        d.text((190, y + 62), hh, font=font("Black", 72), fill=hc)
        lc = WHITE if (is_done or is_act) else (90, 100, 120)
        d.text((190, y + 152), lab, font=font("Bold", 34), fill=lc)


def u_clock(d, cx, cy, rr, hh, mm, col=YEL):
    import math
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=CARD, outline=LINE, width=6)
    for h in range(24):
        a = math.radians(h / 24 * 360 - 90)
        r0 = rr - (30 if h % 6 == 0 else 16)
        d.line((cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + (rr - 6) * math.cos(a), cy + (rr - 6) * math.sin(a)),
               fill=WHITE if h % 6 == 0 else MUTED, width=5 if h % 6 == 0 else 3)
    for h, (dx, dy) in [(0, (0, -1)), (6, (1, 0)), (12, (0, 1)), (18, (-1, 0))]:
        f = font("Black", 34)
        s = str(h)
        w = d.textlength(s, font=f)
        px, py = cx + dx * (rr - 62), cy + dy * (rr - 62)
        d.text((px - w / 2, py - 20), s, font=f, fill=MUTED)
    a = math.radians((hh + mm / 60) / 24 * 360 - 90)
    d.line((cx, cy, cx + (rr - 45) * math.cos(a), cy + (rr - 45) * math.sin(a)), fill=col, width=12)
    d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=col)


def u_side(d, t, hh, mm, col, line1, line2, pc):
    u_clock(d, 815, 640, 180, hh, mm, col)
    card(d, (635, 850, 1000, 970), fill=CARD, outline=col, r=24, width=4)
    ctext(d, 862, f"{int(hh):02d}:{int(mm):02d}", font("Black", 80), col, 635, 1000)
    if pc > 0:
        card(d, (635, 1010, 1000, 1400), fill=mix((255, 255, 255), pc), outline=mix((210, 215, 225), pc), r=24)
        f = font("Black", 44)
        yy = 1050
        for ln in wrap(d, line1, f, 320):
            ctext(d, yy, ln, f, mix((30, 40, 60), pc), 635, 1000)
            yy += 56
        yy += 20
        for ln in wrap(d, line2, font("Bold", 36), 320):
            ctext(d, yy, ln, font("Bold", 36), mix((22, 140, 70), pc), 635, 1000)
            yy += 46


def u1(im, d, t):
    v = int(200 * prog(t, 0.2, DURS[0] * 0.35))
    card(d, (60, 300, 1020, 520), fill=CARD, outline=AMBER, r=30, width=4)
    ctext(d, 325, f"US$ {v} / mes", font("Black", 116), AMBER)
    pr = prog(t, DURS[0] * 0.45, 0.3)
    if pr > 0:
        ctext(d, 560, "4 TURNOS POR DÍA", font("Black", 80), mix(WHITE, pr))
        for i, (hh, lab, col) in enumerate(U_TURNS):
            p = prog(t, DURS[0] * (0.5 + i * 0.08), 0.25)
            if p <= 0:
                continue
            y = 690 + i * 170
            card(d, (60, y, 1020, y + 145), fill=mix(CARD, p), outline=mix(LINE, p), r=24)
            d.ellipse((95, y + 42, 155, y + 102), outline=mix((90, 100, 120), p), width=5)
            d.text((190, y + 35), f"TURNO {i + 1}", font=font("Black", 60), fill=mix(WHITE, p))
            d.text((560, y + 45), "?", font=font("Black", 60), fill=mix(MUTED, p))
    stamp(d, t)


def u2(im, d, t):
    u_bar(d, 300, prog(t, DURS[1] * 0.4, 0.4))
    u_rows(d, t, 1 if t > DURS[1] * 0.55 else 0, 0)
    u_side(d, t, 3, 47, (96, 165, 250), "busca videos que explotan", "deja la idea del día", prog(t, DURS[1] * 0.45, 0.3))


def u3(im, d, t):
    u_bar(d, 300, 1 + prog(t, DURS[2] * 0.4, 0.4))
    u_rows(d, t, 2 if t > DURS[2] * 0.55 else 1, 1)
    u_side(d, t, 7, 41, (245, 158, 11), "prepara la novedad", "programada 18:00", prog(t, DURS[2] * 0.45, 0.3))


def u4(im, d, t):
    k = prog(t, DURS[3] * 0.45, 0.25)
    mins = 21 * 60 + 43 + (23 * 60 + 13 - 21 * 60 - 43) * k
    hh, mm = divmod(int(mins), 60)
    val = 2 + prog(t, DURS[3] * 0.2, 0.3) + prog(t, DURS[3] * 0.7, 0.3)
    done = 2 + (1 if t > DURS[3] * 0.35 else 0) + (1 if t > DURS[3] * 0.8 else 0)
    act = 2 if k < 1 else 3
    u_bar(d, 300, val)
    u_rows(d, t, done, act)
    col = U_TURNS[act][2]
    if k < 1:
        u_side(d, t, hh, mm, col, "arma este video", "programado 00:30", prog(t, DURS[3] * 0.1, 0.3))
    else:
        u_side(d, t, hh, mm, col, "contesta comentarios", "y fija el de la guía", 1.0)


def u5(im, d, t):
    u_bar(d, 300, 4)
    ctext(d, 520, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 660, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 910, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 985, "con su prompt, gratis", font("Medium", 48), MUTED)
    by = 1110 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Short suelto: "Armé un empleado digital con Claude en 5 pasos" (6/12) ----------
A_STEPS = [("carpeta", (96, 165, 250)), ("lista de cuentas", (245, 158, 11)), ("permisos", (34, 197, 94)),
           ("regla escrita", (205, 110, 70)), ("ajuste", (167, 139, 250))]


def a_bar(d, y, val):
    """Barra PASO N / 5 (val fraccionario para animar)."""
    card(d, (60, y, 1020, y + 100), fill=CARD, outline=LINE, r=26)
    if val > 0:
        d.rounded_rectangle((66, y + 6, 66 + int(948 * min(1.0, val / 5)), y + 94), 22, fill=(34, 120, 70))
    ctext(d, y + 18, f"PASOS   {int(val + 0.001)} / 5", font("Black", 56), WHITE)


def a_rows(d, t, done, active=None, x1=440):
    for i, (lab, col) in enumerate(A_STEPS):
        y = 440 + i * 196
        is_done = i < done
        is_act = i == active and not is_done
        oc = GREEN if is_done else (YEL if is_act else LINE)
        card(d, (60, y, x1, y + 176), fill=CARD, outline=oc, r=24, width=5 if (is_done or is_act) else 2)
        if is_done:
            d.ellipse((84, y + 54, 152, y + 122), fill=GREEN)
            d.line((101, y + 88, 115, y + 104), fill=BG, width=8)
            d.line((115, y + 104, 138, y + 72), fill=BG, width=8)
        else:
            d.ellipse((84, y + 54, 152, y + 122), outline=(90, 100, 120), width=5)
        d.text((172, y + 22), f"PASO {i + 1}", font=font("Black", 34), fill=col if (is_done or is_act) else (90, 100, 120))
        f = font("Bold", 34)
        for j, ln in enumerate(wrap(d, lab, f, x1 - 190)[:2]):
            d.text((172, y + 70 + j * 42), ln, font=f, fill=WHITE if (is_done or is_act) else (90, 100, 120))


def a_folder(d, x, y, w, h, col, open_=0.0, a=1.0):
    d.rounded_rectangle((x, y, x + int(w * 0.42), y + 40), 12, fill=mix(col, a))
    d.rounded_rectangle((x, y + 24, x + w, y + h), 20, fill=mix(col, a))
    if open_ > 0:
        lift = int(h * 0.35 * open_)
        d.polygon([(x + 10, y + 60 - lift), (x + w - 10, y + 60 - lift), (x + w, y + h), (x, y + h)], fill=mix(tuple(min(255, c + 40) for c in col), a))


def a1(im, d, t):
    moon(d, 175, 360, 50)
    card(d, (250, 290, 830, 500), fill=CARD, outline=LINE, r=30)
    ctext(d, 300, "03:47", font("Black", 170), YEL, 250, 830)
    robot(d, W // 2, 690, 1.25)
    ctext(d, 830, "EMPLEADO DIGITAL", font("Black", 72), WHITE)
    pr = prog(t, DURS[0] * 0.35, 0.3)
    if pr > 0:
        for i, (lab, col) in enumerate(A_STEPS):
            p = prog(t, DURS[0] * (0.38 + i * 0.07), 0.25)
            if p <= 0:
                continue
            x = 70 + i * 192
            card(d, (x, 960, x + 172, 1160), fill=mix(CARD, p), outline=mix(LINE, p), r=22)
            ctext(d, 975, "PASO", font("Black", 30), mix(MUTED, p), x, x + 172)
            ctext(d, 1010, str(i + 1), font("Black", 110), mix(col, p), x, x + 172)
        a_bar(d, 1220, 0)
    stamp(d, t)


A_CUENTAS = ["cuenta 1", "cuenta 2", "cuenta 3", "cuenta 4", "cuenta 5", "cuenta 6"]


def a2(im, d, t):
    half = DURS[1] * 0.45
    a_bar(d, 300, prog(t, 0.2, half * 0.6) + prog(t, half + 0.2, half * 0.6))
    a_rows(d, t, (1 if t > half * 0.7 else 0) + (1 if t > DURS[1] * 0.85 else 0), 0 if t < half else 1)
    x0, x1 = 470, 1020
    # paso 1: carpeta _radar
    po = prog(t, 0.3, 0.5)
    a_folder(d, x0 + 70, 460, 400, 260, (96, 165, 250), po)
    ctext(d, 740, "_radar", font("Black", 64), (96, 165, 250), x0, x1)
    # paso 2: creadores.json con filas borrosas
    pj = prog(t, half, 0.35)
    if pj > 0:
        card(d, (x0, 850, x1, 1420), fill=mix((255, 255, 255), pj), outline=mix((210, 215, 225), pj), r=24)
        d.text((x0 + 30, 875), "creadores.json", font=font("Black", 44), fill=mix((30, 40, 60), pj))
        for i, c in enumerate(A_CUENTAS):
            p = prog(t, half + 0.15 + i * 0.12, 0.2)
            if p <= 0:
                continue
            y = 955 + i * 75
            d.rounded_rectangle((x0 + 30, y, x0 + 90, y + 52), 12, fill=mix((245, 158, 11), p * pj))
            d.rounded_rectangle((x0 + 110, y + 8, x0 + 110 + 150 + (i * 37) % 80, y + 44), 14, fill=mix((205, 210, 220), p * pj))
            d.text((x1 - 190, y + 4), c, font=font("Bold", 34), fill=mix((120, 130, 150), p * pj))


def a3(im, d, t):
    half = DURS[2] * 0.6
    a_bar(d, 300, 2 + prog(t, 0.2, half * 0.5) + prog(t, half + 0.1, 0.5))
    a_rows(d, t, 2 + (1 if t > half * 0.6 else 0) + (1 if t > DURS[2] * 0.85 else 0), 2 if t < half else 3)
    x0, x1 = 470, 1020
    # paso 3: Mac + Chrome solo lectura
    pm = prog(t, 0.2, 0.35)
    card(d, (x0, 440, x1, 820), fill=mix(CARD, pm), outline=mix((34, 197, 94), pm), r=24, width=4)
    d.rounded_rectangle((x0 + 40, 480, x0 + 240, 610), 12, fill=mix((200, 205, 215), pm))
    d.rounded_rectangle((x0 + 52, 492, x0 + 228, 598), 8, fill=mix(BG, pm))
    d.text((x0 + 85, 520), ">_", font=font("Black", 48), fill=mix(GREEN, pm))
    d.rounded_rectangle((x0 + 20, 610, x0 + 260, 630), 8, fill=mix((170, 175, 190), pm))
    ctext(d, 650, "Mac", font("Black", 46), mix(WHITE, pm), x0 + 20, x0 + 260)
    pc = prog(t, 0.5, 0.35)
    cx, cy = x0 + 410, 555
    for k, c in enumerate([(239, 68, 68), (245, 181, 68), (34, 197, 94)] if pc > 0 else []):
        d.pieslice((cx - 75, cy - 75, cx + 75, cy + 75), -90 + k * 120, 30 + k * 120, fill=mix(c, pc))
    if pc > 0:
        d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), fill=mix((255, 255, 255), pc))
        d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=mix((59, 130, 246), pc))
    ctext(d, 650, "Chrome", font("Black", 46), mix(WHITE, pc), x0 + 300, x1 - 10)
    pl = prog(t, 0.9, 0.3)
    if pl > 0:
        d.rounded_rectangle((x0 + 40, 720, x1 - 40, 800), 30, fill=mix(AMBER, pl))
        d.rounded_rectangle((x0 + 70, 748, x0 + 115, 790), 8, fill=mix(BG, pl))
        d.arc((x0 + 76, 726, x0 + 109, 762), 180, 360, fill=mix(BG, pl), width=7)
        ctext(d, 730, "solo lectura", font("Black", 46), mix(BG, pl), x0 + 110, x1 - 40)
    # paso 4: regla escrita
    pr = prog(t, half, 0.35)
    if pr > 0:
        card(d, (x0, 860, x1, 1420), fill=mix((255, 255, 255), pr), outline=mix((205, 110, 70), pr), r=24, width=4)
        d.text((x0 + 30, 885), "REGLA", font=font("Black", 48), fill=mix((205, 110, 70), pr))
        rules = [("últimos 7 días", 0), ("≥ 3× lo normal", 1), ("≥ 20.000 vistas", 2)]
        for txt, i in rules:
            p = prog(t, half + 0.2 + i * 0.25, 0.25)
            if p <= 0:
                continue
            y = 975 + i * 140
            d.rounded_rectangle((x0 + 30, y, x1 - 30, y + 115), 18, fill=mix((255, 243, 214), p * pr))
            d.text((x0 + 55, y + 28), txt, font=font("Black", 50), fill=mix((30, 40, 60), p * pr))


def a4(im, d, t):
    a_bar(d, 300, 4 + prog(t, DURS[3] * 0.25, 0.5))
    a_rows(d, t, 4 + (1 if t > DURS[3] * 0.5 else 0), 4)
    x0, x1 = 470, 1020
    pc = prog(t, 0.2, 0.35)
    card(d, (x0, 440, x1, 880), fill=mix((255, 255, 255), pc), outline=mix((210, 215, 225), pc), r=24)
    d.rounded_rectangle((x0, 440, x1, 530), 24, fill=mix((167, 139, 250), pc))
    d.rectangle((x0, 500, x1, 530), fill=mix((167, 139, 250), pc))
    ctext(d, 455, "NOVIEMBRE", font("Black", 50), mix(WHITE, pc), x0, x1)
    for k, (day, lab, at) in enumerate([("24", "lo armé", 0.3), ("26", "ajuste", 0.55)]):
        p = prog(t, DURS[3] * at, 0.3)
        y = 560 + k * 155
        d.rounded_rectangle((x0 + 30, y, x0 + 170, y + 130), 20, fill=mix((240, 242, 247), pc), outline=mix((167, 139, 250) if p > 0.5 else (210, 215, 225), pc), width=4)
        ctext(d, y + 25, day, font("Black", 70), mix((30, 40, 60), pc), x0 + 30, x0 + 170)
        if p > 0:
            d.text((x0 + 200, y + 35), lab, font=font("Black", 54), fill=mix((109, 80, 220), p))
    pf = prog(t, DURS[3] * 0.6, 0.35)
    if pf > 0:
        card(d, (x0, 920, x1, 1420), fill=mix(CARD, pf), outline=mix(YEL, pf), r=24, width=4)
        # embudo: muchos puntos arriba → pocos abajo
        cx = (x0 + x1) // 2
        d.polygon([(cx - 200, 960), (cx + 200, 960), (cx + 40, 1150), (cx - 40, 1150)], outline=mix(WHITE, pf), width=6)
        d.rectangle((cx - 40, 1150, cx + 40, 1210), outline=mix(WHITE, pf), width=6)
        for i in range(12):
            d.ellipse((cx - 170 + (i % 6) * 64, 975 + (i // 6) * 50, cx - 146 + (i % 6) * 64, 999 + (i // 6) * 50), fill=mix(MUTED, pf))
        d.ellipse((cx - 14, 1225, cx + 14, 1253), fill=mix(YEL, pf))
        ctext(d, 1290, "solo los más virales", font("Black", 46), mix(YEL, pf), x0, x1)


def a5(im, d, t):
    a_bar(d, 300, 5)
    ctext(d, 520, "COMENTÁ", font("Black", 120), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 660, "GUIA", font("Black", int(200 * pulse)), YEL)
    ctext(d, 910, "y te mando 10 tareas más", font("Bold", 56), WHITE)
    ctext(d, 985, "con su prompt, gratis", font("Medium", 48), MUTED)
    by = 1110 + int(25 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 60, by), (cx + 60, by), (cx, by + 80)], fill=YEL)


# ---------- Short suelto "unvideo": un video -> 2 redes + 1 página (7/12) ----------
M_TIMES = ["00:30", "02:30", "04:30"]
M_COLS = [(96, 165, 250), (245, 181, 68), (34, 197, 94)]


def m_video(d, cx, cy, w, h, a=1.0, n=None):
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), 22, fill=mix((40, 50, 70), a), outline=mix(YEL, a), width=5)
    s = min(w, h) // 5
    d.polygon([(cx - s // 2, cy - s), (cx - s // 2, cy + s), (cx + s, cy)], fill=mix(WHITE, a))
    if n:
        d.text((cx - w // 2 + 16, cy - h // 2 + 10), n, font=font("Black", 34), fill=mix(YEL, a))


def m_check(d, cx, cy, rr, a=1.0, col=GREEN):
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=mix(col, a))
    d.line((cx - rr * 0.45, cy + rr * 0.02, cx - rr * 0.1, cy + rr * 0.38), fill=mix(BG, a), width=max(4, rr // 4))
    d.line((cx - rr * 0.1, cy + rr * 0.38, cx + rr * 0.5, cy - rr * 0.35), fill=mix(BG, a), width=max(4, rr // 4))


def m1(im, d, t):
    moon(d, 160, 360, 50)
    ctext(d, 320, "ANOCHE", font("Black", 80), WHITE, 220, W)
    for i, hh in enumerate(M_TIMES):
        p = prog(t, DURS[0] * (0.12 + i * 0.12), 0.25)
        x = 70 + i * 320
        card(d, (x, 470, x + 300, 830), fill=CARD, outline=mix(M_COLS[i], p) if p > 0 else LINE, r=26, width=5 if p > 0 else 2)
        ctext(d, 490, hh, font("Black", 78), YEL if p > 0 else (90, 100, 120), x, x + 300)
        if p > 0:
            m_video(d, x + 150, 690, 190, 190, p, None)
    ctext(d, 880, "3 VIDEOS", font("Black", 130), WHITE)
    pr = prog(t, DURS[0] * 0.55, 0.3)
    if pr > 0:
        labs = [("YouTube", (239, 68, 68)), ("TikTok", (45, 212, 191)), ("sitio", (205, 110, 70))]
        for i, (lab, c) in enumerate(labs):
            p = prog(t, DURS[0] * (0.55 + i * 0.1), 0.25)
            if p <= 0:
                continue
            x = 70 + i * 320
            d.rounded_rectangle((x, 1100, x + 300, 1210), 30, fill=mix(c, p))
            ctext(d, 1118, lab, font("Black", 56), mix(BG, p), x, x + 300)
    stamp(d, t)


M_TXT = [("Título YouTube", (239, 68, 68), [520, 380]), ("Descripción", (205, 110, 70), [560, 500, 420, 300]),
         ("Texto TikTok", (45, 212, 191), [480, 340])]


def m2(im, d, t):
    ctext(d, 300, "UNA SOLA VEZ", font("Black", 80), YEL)
    pv = prog(t, 0.1, 0.35)
    m_video(d, W // 2, 560, 380, 260, pv, "1 video")
    for i, (lab, c, lens) in enumerate(M_TXT):
        p = prog(t, DURS[1] * (0.35 + i * 0.13), 0.3)
        if p <= 0:
            continue
        y = 790 + i * 225
        card(d, (70, y, 1010, y + 200), fill=mix((255, 255, 255), p), outline=mix(c, p), r=24, width=5)
        d.rounded_rectangle((95, y + 20, 95 + d.textlength(lab, font=font("Black", 44)) + 40, y + 82), 18, fill=mix(c, p))
        d.text((115, y + 24), lab, font=font("Black", 44), fill=mix(BG, p))
        for j, ln in enumerate(lens[:2] if len(lens) > 2 else lens):
            d.rounded_rectangle((100, y + 105 + j * 42, 100 + int(ln * 1.4 * p), y + 127 + j * 42), 9, fill=mix((205, 210, 220), p))
        ctext(d, y + 20, "texto propio", font("Bold", 34), mix((120, 130, 150), p), 640, 990)
    # flechas del video a las tarjetas
    pa = prog(t, DURS[1] * 0.3, 0.3)
    if pa > 0:
        cx = W // 2
        d.polygon([(cx - 40, 712), (cx + 40, 712), (cx, 770)], fill=mix(YEL, pa))


def m3(im, d, t):
    ctext(d, 300, "PROGRAMADO", font("Black", 86), WHITE)
    cols = [("YouTube", (239, 68, 68), 70), ("TikTok", (45, 212, 191), 560)]
    for ci, (lab, c, x) in enumerate(cols):
        card(d, (x, 430, x + 450, 1420), fill=CARD, outline=c, r=28, width=5)
        d.rounded_rectangle((x + 30, 460, x + 420, 560), 26, fill=c)
        ctext(d, 472, lab, font("Black", 62), BG, x + 30, x + 420)
        for i, hh in enumerate(M_TIMES):
            y = 620 + i * 260
            p = prog(t, DURS[2] * (0.15 + i * 0.18 + ci * 0.06), 0.25)
            card(d, (x + 30, y, x + 420, y + 220), fill=(30, 46, 72), outline=LINE, r=22)
            d.text((x + 50, y + 66), hh, font=font("Black", 70), fill=WHITE if p > 0 else (90, 100, 120))
            if p > 0:
                m_check(d, x + 362, y + 110, 40, p)


M_SITE = [(37, "Nota de traspaso"), (38, "Resumir una encuesta"), (39, "Comparar versiones"),
          (40, "Empleado digital"), (41, "Mails de cobro"), (42, "Reponer stock")]


def m4(im, d, t):
    browser(d, 300, 1440, "javierravel.github.io/tareas-ia")
    d.text((100, 420), "Tareas con IA", font=font("Black", 64), fill=(30, 40, 60))
    for i, (n, txt) in enumerate(M_SITE):
        col, row = i % 2, i // 2
        x, y = 100 + col * 450, 530 + row * 200
        if n >= 40:
            p = prog(t, DURS[3] * (0.1 + (n - 40) * 0.14), 0.3)
            if p <= 0:
                d.rounded_rectangle((x, y, x + 420, y + 170), 16, outline=(215, 220, 230), width=3)
                continue
        else:
            p = 1.0
        new = n >= 40
        d.rounded_rectangle((x, y, x + 420, y + 170), 16, fill=mix((255, 255, 255), p), outline=mix((205, 110, 70) if new else (215, 220, 230), p), width=5 if new else 2)
        d.text((x + 20, y + 14), f"#{n}", font=font("Black", 44), fill=mix((205, 110, 70), p))
        d.text((x + 20, y + 72), txt, font=font("Bold", 32), fill=mix((40, 50, 70), p))
        if new:
            d.rounded_rectangle((x + 20, y + 118, x + 175, y + 158), 14, fill=mix((40, 50, 70), p))
            d.polygon([(x + 38, y + 126), (x + 38, y + 150), (x + 58, y + 138)], fill=mix(WHITE, p))
            d.text((x + 68, y + 120), "video", font=font("Bold", 28), fill=mix(WHITE, p))
    nshown = 39 + sum(1 for k in range(3) if t > DURS[3] * (0.1 + k * 0.14))
    pc = prog(t, DURS[3] * 0.55, 0.3)
    if pc > 0:
        s = 1 + 0.15 * (1 - pc)
        d.rounded_rectangle((150, 1170, 930, 1400), 40, fill=mix((205, 110, 70), pc))
        ctext(d, 1180, f"{nshown}", font("Black", int(120 * s)), mix(WHITE, pc), 150, 930)
        ctext(d, 1320, "páginas", font("Bold", 52), mix(WHITE, pc), 150, 930)



# ---------- Short suelto "regla": la IA descarta 31 reels por una regla con números (8/12) ----------
G_RED = (239, 68, 68)


def g_cross(d, x0, y0, x1, y1, a=1.0, w=8):
    d.line((x0 + 14, y0 + 14, x1 - 14, y1 - 14), fill=mix(G_RED, a), width=w)
    d.line((x0 + 14, y1 - 14, x1 - 14, y0 + 14), fill=mix(G_RED, a), width=w)


def g1(im, d, t):
    u_clock(d, 210, 470, 130, 3, 47)
    card(d, (110, 620, 310, 700), fill=CARD, outline=YEL, r=20, width=4)
    ctext(d, 628, "03:47", font("Black", 56), YEL, 110, 310)
    n = int(round(31 * prog(t, 0.2, DURS[0] * 0.35)))
    ctext(d, 330, f"{n}", font("Black", 230), WHITE, 380, 1020)
    ctext(d, 600, "reels mirados", font("Bold", 52), MUTED, 380, 1020)
    tx0 = DURS[0] * 0.5
    killed = 0
    for i in range(31):
        col, row = i % 8, i // 8
        x, y = 68 + col * 118, 760 + row * 150
        p = prog(t, 0.2 + i * DURS[0] * 0.35 / 31, 0.2)
        if p <= 0:
            continue
        d.rounded_rectangle((x, y, x + 100, y + 130), 14, fill=mix((40, 56, 84), p), outline=mix(LINE, p), width=3)
        d.polygon([(x + 40, y + 45), (x + 40, y + 85), (x + 68, y + 65)], fill=mix(MUTED, p))
        pk = prog(t, tx0 + i * DURS[0] * 0.4 / 31, 0.12)
        if pk > 0:
            g_cross(d, x, y, x + 100, y + 130, pk, 9)
            killed += 1
    if killed:
        d.rounded_rectangle((150, 1370, 930, 1460), 30, fill=G_RED)
        ctext(d, 1380, f"descartados: {killed} / 31", font("Black", 56), WHITE, 150, 930)
    stamp(d, t)


def g2(im, d, t):
    ctext(d, 320, "NO ERAN MALOS", font("Black", 80), WHITE)
    pc = prog(t, DURS[1] * 0.25, 0.3)
    if pc > 0:
        card(d, (80, 470, 1000, 1180), fill=mix((255, 255, 255), pc), outline=mix(YEL, pc), r=30, width=6)
        ctext(d, 500, "MI REGLA", font("Black", 58), mix((205, 110, 70), pc), 80, 1000)
        p1 = prog(t, DURS[1] * 0.4, 0.3)
        if p1 > 0:
            ctext(d, 600, "≥ 20.000", font("Black", 150), mix((30, 40, 60), p1), 80, 1000)
            ctext(d, 770, "me gusta", font("Bold", 56), mix((90, 100, 120), p1), 80, 1000)
        p2 = prog(t, DURS[1] * 0.55, 0.3)
        if p2 > 0:
            ctext(d, 850, "o", font("Black", 56), mix((205, 110, 70), p2), 80, 1000)
            ctext(d, 920, "≥ 5.000", font("Black", 150), mix((30, 40, 60), p2), 80, 1000)
            ctext(d, 1090, "envíos", font("Bold", 56), mix((90, 100, 120), p2), 80, 1000)
    p3 = prog(t, DURS[1] * 0.72, 0.3)
    if p3 > 0:
        d.rounded_rectangle((110, 1240, 970, 1400), 30, fill=mix(CARD, p3), outline=mix(G_RED, p3), width=5)
        ctext(d, 1258, "si no llega:", font("Bold", 48), mix(MUTED, p3), 110, 970)
        ctext(d, 1318, "NO SE ANALIZA", font("Black", 62), mix(G_RED, p3), 110, 970)


G_BARS = [("Reel A", 4577), ("Reel B", 1512), ("Reel C", 1178), ("Reel D", 930)]


def g3(im, d, t):
    ctext(d, 320, "EL MEJOR DE AYER", font("Black", 76), WHITE)
    x0, x1, yb, ytop = 110, 990, 1300, 560
    card(d, (60, 440, 1020, 1420), fill=CARD, outline=LINE, r=26)
    # línea roja 20.000
    for xx in range(x0, x1, 46):
        d.line((xx, ytop, xx + 26, ytop), fill=G_RED, width=8)
    d.rounded_rectangle((640, ytop - 78, 990, ytop - 14), 18, fill=G_RED)
    ctext(d, ytop - 72, "20.000 me gusta", font("Black", 38), WHITE, 640, 990)
    d.line((x0, yb, x1, yb), fill=MUTED, width=4)
    g = prog(t, DURS[2] * 0.1, DURS[2] * 0.4)
    for i, (lab, v) in enumerate(G_BARS):
        bx = x0 + 30 + i * 215
        h = (yb - ytop) * v / 20000 * g
        col = YEL if i == 0 else (96, 110, 140)
        d.rounded_rectangle((bx, yb - max(6, h), bx + 160, yb), 14, fill=col)
        ctext(d, yb + 18, lab, font("Bold", 36), WHITE if i == 0 else MUTED, bx - 20, bx + 180)
        if g > 0.2:
            num = f"{int(v * g):,}".replace(",", ".")
            ctext(d, yb - h - 62, num, font("Black", 44 if i == 0 else 34), YEL if i == 0 else MUTED, bx - 30, bx + 190)
    p = prog(t, DURS[2] * 0.6, 0.25)
    if p > 0:
        s = 1 + 0.2 * (1 - p)
        d.rounded_rectangle((300, 720, 780, 880), 30, fill=mix(G_RED, p))
        ctext(d, 738, "NO LLEGÓ", font("Black", int(84 * s)), mix(WHITE, p), 300, 780)
    p2 = prog(t, DURS[2] * 0.8, 0.25)
    if p2 > 0:
        ctext(d, 920, "sin analizar", font("Bold", 54), mix(MUTED, p2), 300, 780)


def g4(im, d, t):
    ctext(d, 320, "EN TIKTOK", font("Black", 80), WHITE)
    for i in range(4):
        p = prog(t, 0.1 + i * DURS[3] * 0.08, 0.25)
        if p <= 0:
            continue
        x = 70 + i * 240
        sel = i == 1 and t > DURS[3] * 0.5
        d.rounded_rectangle((x, 450, x + 220, 730), 20, fill=mix((40, 56, 84), p), outline=mix(YEL if sel else LINE, p), width=6 if sel else 3)
        d.polygon([(x + 90, 545), (x + 90, 615), (x + 140, 580)], fill=mix(MUTED, p))
        m_check(d, x + 185, 485, 30, p)
    pc = prog(t, DURS[3] * 0.35, 0.25)
    if pc > 0:
        d.rounded_rectangle((280, 770, 800, 870), 30, fill=mix(GREEN, pc))
        ctext(d, 782, "pasaron 4", font("Black", 62), mix(BG, pc), 280, 800)
    pw = prog(t, DURS[3] * 0.5, 0.25)
    if pw > 0:
        card(d, (60, 910, 1020, 1430), fill=mix(CARD, pw), outline=mix((96, 165, 250), pw), r=26, width=4)
        d.text((100, 935), "bajado  →  texto", font=font("Black", 50), fill=mix(WHITE, pw))
        wave_bars(d, t, 100, 1020, 880, 110, pw)
        for j, wl in enumerate([820, 760, 640, 700]):
            pl = prog(t, DURS[3] * (0.62 + j * 0.07), 0.2)
            if pl > 0:
                d.rounded_rectangle((100, 1170 + j * 60, 100 + int(wl * pl), 1200 + j * 60), 10, fill=mix(WHITE, pl * 0.85))


def g5(im, d, t):
    ctext(d, 420, "COMENTÁ", font("Black", 130), WHITE)
    pulse = 1 + 0.05 * abs(((t * 2) % 2) - 1)
    ctext(d, 580, "GUIA", font("Black", int(220 * pulse)), YEL)
    ctext(d, 860, "y te mando 10 tareas más", font("Bold", 58), WHITE)
    ctext(d, 945, "con su prompt, gratis", font("Medium", 50), MUTED)
    by = 1110 + int(30 * abs(((t * 1.6) % 2) - 1))
    cx = W // 2
    d.polygon([(cx - 80, by), (cx + 80, by), (cx, by + 110)], fill=YEL)


PARTS = {
    "regla": [g1, g2, g3, g4, g5],
    "unvideo": [m1, m2, m3, m4, w5],
    32: [p32s1, chat_scene("Le pasás los tickets", "Decime qué problemas se repiten más en los tickets de este mes y cómo los soluciono de fondo.", "tickets_noviembre.csv"), p32s3, p32s4, s5],
    31: [p31s1, chat_scene("Le pasás el inventario", "Decime qué computadoras tengo que renovar primero con este inventario.", "inventario.xlsx"), p31s3, p31s4, s5],
    30: [p30s1, chat_scene("Le pasás el manual", "Armame las preguntas que siempre hace alguien nuevo, con la respuesta del manual.", "manual.pdf"), p30s3, p30s4, s5],
    29: [p29s1, chat_scene("Le pasás la planilla", "Sacame las horas extra de cada uno con estas fichadas del mes.", "fichadas.xlsx"), p29s3, p29s4, s5],
    28: [p28s1, chat_scene("Le pasás la planilla", "Decime qué productos tengo que reponer para el pedido del viernes.", "stock.xlsx"), p28s3, p28s4, s5],
    27: [p27s1, chat_scene("Le pasás la planilla", "Escribile un mail de cobro a cada cliente de esta planilla.", "vencidas.xlsx"), p27s3, p27s4, s5],
    "agente": [a1, a2, a3, a4, a5],
    26: [p26s1, chat_scene("Le pasás las dos", "Decime qué cambió entre estas dos versiones del acuerdo.", "v1.pdf + v2.pdf"), p26s3, prompt_scene(P26_PROMPT), s5],
    25: [p25s1, chat_scene("Le pasás las respuestas", "Agrupame estas 60 respuestas de la encuesta por tema y decime qué es lo que más se repite.", "encuesta.xlsx"), p25s3, prompt_scene(P25_PROMPT), s5],
    24: [p24s1, chat_scene("Le pasás tus notas", "Me voy dos semanas de vacaciones. Con estas notas armame la nota de traspaso para quien me cubre.", "notas.txt"), p24s3, prompt_scene(P24_PROMPT), s5],
    "turnos": [u1, u2, u3, u4, u5],
    23: [p23s1, chat_scene("Le pasás el hilo", "Armame el orden del día de la reunión del martes con este hilo de mails.", "27 mails"), p23s3, prompt_scene(P23_PROMPT), s5],
    22: [p22s1, chat_scene("Le pasás los tres", "Comparame estos tres presupuestos y decime cuál conviene.", "3 presupuestos"), p22s3, prompt_scene(P22_PROMPT), s5],
    "conectores": [k1, k2, k3, k4, k5],
    21: [p21s1, chat_scene("Le pasás el informe", "Armame la presentación de mañana con este informe: cinco diapositivas.", "informe.pdf"), p21s3, prompt_scene(P21_PROMPT), s5],
    20: [p20s1, chat_scene("Le pasás los mensajes", "Separame estos mensajes de clientes por tipo y armame una respuesta para cada tipo.", "38 mensajes"), p20s3, prompt_scene(P20_PROMPT), s5],
    "transcribe": [t1, t2, t3, t4, t5],
    19: [p19s1, chat_scene("Le pasás el Excel", "Limpiame esta lista de contactos: sacá los repetidos y ordená los teléfonos.", "contactos.xlsx"), p19s3, prompt_scene(P19_PROMPT), s5],
    18: [p18s1, chat_scene("Le pasás la transcripción", "Sacame los pendientes de cada persona de esta reunión, con la fecha que se dijo.", "reunión.txt"), p18s3, prompt_scene(P18_PROMPT), s5],
    "cinconoches": [c1, c2, c3, c4, c5],
    17: [p17s1, chat_scene("Se las pegás a Claude", "Con estas notas armame el cronograma del proyecto, con fechas, hasta la entrega.", "20 notas"), p17s3, prompt_scene(P17_PROMPT), s5],
    16: [p16s1, chat_scene("Le pasás las tres", "Armame el informe de noviembre en una página para mi jefe, con estas tres planillas.", "3 planillas"), p16s3, prompt_scene(P16_PROMPT), s5],
    "escucha": [e1, e2, e3, e4, e5],
    15: [p15s1, chat_scene("Se la pasás a Claude", "Haceme la lista de todo lo que pide esta licitación, con la página de cada cosa y qué papel va en cada una.", "pliego.pdf"), p15s3, prompt_scene(P15_PROMPT), s5],
    14: [p14s1, chat_scene("Se lo pasás a Claude", "Marcame las cláusulas que debería preguntar antes de firmar este contrato. Con la página de cada una.", "contrato.pdf"), p14s3, prompt_scene(P14_PROMPT), s5],
    "noche": [n1, n2, n3, n4, n5],
    13: [p13s1, chat_scene("Se lo pegás a Claude", "Estas son las notas de mi jefe y lo que hace hoy la persona en el puesto. Armame el aviso para publicar la búsqueda.", "notas.txt"), p13s3, prompt_scene(P13_PROMPT), s5],
    12: [p12s1, chat_scene("Se lo contás a Claude", "Mañana le pido a mi jefe dos semanas más para el proyecto. Entró un cliente nuevo y faltan datos de otra área.", None), p12s3, prompt_scene(P12_PROMPT), s5],
    "sitio": [w1, w2, w3, w4, w5],
    11: [p11s1, chat_scene("Le pasás las fotos", "Armame la rendición de gastos de noviembre con estos tickets.", "23 fotos"), p11s3, prompt_scene(P11_PROMPT), s5],
    10: [p10s1, chat_scene("Le subís el PDF", "Resumime este informe en una carilla para mi jefe, que tiene que decidir si renueva el proveedor.", "Adjunto: informe.pdf"), p10s3, prompt_scene(P10_PROMPT), s5],
    "radar": [r1, r2, r3, r4, r5],
    9: [p9s1, chat_scene("Le pasás la lista", "Armame el presupuesto con este pedido: 6 sillas, 3 escritorios, 6 lámparas, 2 archiveros y un monitor.", "Adjunto: precios.xlsx"), p9s3, prompt_scene(P9_PROMPT), s5],
    "sueldos": [v1, v2, v3, v4, v5],
    8: [p8s1, chat_scene("Le pasás el Excel", "Armame un gráfico de ventas por mes para la reunión.", "Adjunto: ventas.xlsx"), p8s3, prompt_scene(P8_PROMPT), s5],
    1: [s1, s2, s3, s4, s5],
    2: [p2s1, chat_scene("Se los pegás a Claude", "Resumime estos 40 mails en 5 renglones: qué es urgente y a quién contesto primero.", "Adjunto: 40 mails"), p2s3, prompt_scene(P2_PROMPT), s5],
    3: [p3s1, chat_scene("Se lo pasás a Claude", "Ayudame a contestarle sin pelear. Puedo mandarlo el jueves y devolverle el envío.", "Adjunto: mail"), p3s3, prompt_scene(P3_PROMPT), s5],
    5: [p5s1, chat_scene("Le pasás el audio", "Convertí esta nota de voz en un mail para mi jefa, tono formal y corto.", "Audio: 3:12"), p5s3, prompt_scene(P5_PROMPT), s5],
    6: [p6s1, chat_scene("Lo escribís en castellano", "Pasalo a inglés formal: le aviso al CEO que el informe se atrasa hasta el jueves por problemas con los datos.", None), p6s3, prompt_scene(P6_PROMPT), s5],
    7: [p7s1, chat_scene("Le pegás la lista", "Estas son mis 22 tareas y mi agenda. Armame la semana: lo urgente primero.", "Adjunto: agenda.pdf"), p7s3, prompt_scene(P7_PROMPT), s5],
    4: [p4s1, chat_scene("Le mandás la foto", "Armame el acta de esta reunión con tareas, responsables y fechas.", "Foto: pizarrón.jpg"), p4s3, prompt_scene(P4_PROMPT), s5],
}
FNS = PARTS[PART]

if __name__ == "__main__":
    out = os.path.join(HERE, "scenes")
    os.makedirs(out, exist_ok=True)
    for k, (fn, dur) in enumerate(zip(FNS, DURS)):
        name = f"s{k + 1}"
        f = (lambda kk, ff: (lambda tt: frame(kk, tt, ff)))(k, fn)
        if sys.argv[2:] == ["frames"]:
            for j, tt in enumerate([0.3, dur * 0.5, dur - 0.05]):
                f(tt).save(os.path.join(out, f"{name}_{j}.jpg"), quality=80)
        else:
            r.render(name, f, dur, out)
    print("done")
