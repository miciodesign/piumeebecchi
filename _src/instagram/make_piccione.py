#!/usr/bin/env python3
"""Carosello Instagram 1080x1350 "Piccione di città: giovane o adulto?" (2 slide).
Le foto sono miniature 960px di Wikimedia Commons, scaricate in una cartella passata come argomento:
  adulto.jpg  = File:Feral_pigeon_(Columba_livia_domestica)_head_close-up.jpg
  giovane.jpg = File:Columba_livia_22_days_old.jpg
Uso: python3 make_piccione.py <cartella_foto>"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont

SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(__file__).parent
V="#1f4d3a"; VS="#153627"; G="#f5c518"; A="#e07a2f"; W="#ffffff"; VC="#e4efe7"; CR="#fbf8f1"; GR="#5e6a63"
F="/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-"
B="/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf"
def font(w, s): return ImageFont.truetype(F+w+".ttf", s)
def serif(s, wght=700):
    f = ImageFont.truetype(B, s)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f

def circle(path, box, size):
    im = Image.open(path).convert("RGB")
    cx, cy, r = box
    im = im.crop((cx-r, cy-r, cx+r, cy+r)).resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size*4, size*4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size*4-1, size*4-1), fill=255)
    mask = mask.resize((size, size), Image.LANCZOS)
    return im, mask

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur+" "+w).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]

def footer(d, im):
    d.rectangle((0, 1200, 1080, 1350), fill=V)
    f1 = serif(52); fi = serif(52, 400)
    x = 70; y = 1262
    d.text((x, y), "Piume ", font=f1, fill=W, anchor="ls"); x += d.textlength("Piume ", font=f1)
    d.text((x, y), "e", font=fi, fill=G, anchor="ls"); x += d.textlength("e ", font=fi)
    d.text((x, y), "Becchi", font=f1, fill=W, anchor="ls")
    d.text((1010, 1262), "piumeebecchi.it", font=font("Regular", 30), fill=VC, anchor="rs")

def header(d, kicker, title, size=66):
    d.rectangle((0, 0, 1080, 190), fill=V)
    d.text((540, 70), kicker, font=font("Bold", 26), fill=G, anchor="mm")
    d.text((540, 130), title, font=serif(size), fill=W, anchor="mm")
    d.rectangle((0, 190, 1080, 204), fill=G)

def badge(d, xy, n, r=26):
    x, y = xy
    d.ellipse((x-r-4, y-r-4, x+r+4, y+r+4), fill=W)
    d.ellipse((x-r, y-r, x+r, y+r), fill=A)
    d.text((x, y+1), str(n), font=font("ExtraBold", 30), fill=W, anchor="mm")

INDIZI = [
 ("Gli occhi", "Giovane: grigio-bruno, primi mesi.", "Adulto: arancione o rosso."),
 ("La cera", "Giovane: grigio-rosata, liscia.", "Adulto: bianca, come infarinata."),
 ("I riflessi del collo", "Giovane: opachi, appena accennati.", "Adulto: verdi e viola brillanti."),
]

# ---------- slide 1: la foto dell'adulto con i tre indizi ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
header(d, "PICCIONE DI CITTÀ", "Giovane o adulto?", 70)
# cerchio grande: testa dell'adulto (foto 960x1442), ritaglio centro (520,600) raggio 420
R = 250; cx, cy = 300, 500
ph, mk = circle(SRC/"adulto.jpg", (520, 600, 420), 2*R)
d.ellipse((cx-R-7, cy-R-7, cx+R+7, cy+R+7), fill=V)
im.paste(ph, (cx-R, cy-R), mk)
# badge sui tre punti (coordinate relative al ritaglio)
def rel(px, py): return (cx + int((px-520)/420*R), cy + int((py-600)/420*R))
badge(d, rel(470, 300), 1); badge(d, rel(800, 540), 2); badge(d, rel(330, 870), 3)
# legenda a destra
y = 300
for i, (t, g, a) in enumerate(INDIZI, 1):
    d.ellipse((590, y-28, 646, y+28), fill=A)
    d.text((618, y+1), str(i), font=font("ExtraBold", 30), fill=W, anchor="mm")
    d.text((665, y+12), t, font=font("ExtraBold", 34), fill=VS, anchor="ls")
    fl = font("Regular", 25); ly = y+50
    for txt in (g, a):
        d.text((665, ly), txt, font=fl, fill=GR, anchor="ls"); ly += 31
    y = ly + 46
d.text((540, 820), "Tre indizi che si vedono a occhio nudo, dal marciapiede.", font=font("Italic", 27), fill=GR, anchor="mm")
d.rectangle((70, 880, 1010, 1010), fill=VC)
d.text((540, 925), "L'età precisa in anni non si legge a occhio.", font=font("Bold", 32), fill=VS, anchor="mm")
d.text((540, 972), "Si capisce solo se è giovane (primo anno) oppure adulto.", font=font("Regular", 27), fill=GR, anchor="mm")
d.rectangle((70, 1040, 1010, 1160), fill=V)
d.text((540, 1082), "Trovato un piccione ferito o un piccolo a terra?", font=font("Bold", 30), fill=W, anchor="mm")
d.text((540, 1126), "Non curarlo da solo: chiama un CRAS. Chi contattare è sul sito.  Scorri →", font=font("Regular", 26), fill=VC, anchor="mm")
footer(d, im)
im.save(OUT/"18-piccione-giovane-o-adulto.png")

# ---------- slide 2: confronto a due colonne ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
header(d, "PICCIONE DI CITTÀ", "Giovane e adulto a confronto", 58)
R = 140; colx = [300, 780]
for x, fn, box, lab, sub in [
    (colx[0], "giovane.jpg", (690, 190, 180), "GIOVANE", "Piccolo di circa tre settimane"),
    (colx[1], "adulto.jpg",  (560, 470, 330), "ADULTO",  "Più di un anno"),
]:
    ph, mk = circle(SRC/fn, box, 2*R)
    d.ellipse((x-R-6, 240-6, x+R+6, 240+2*R+6), fill=V)
    im.paste(ph, (x-R, 240), mk)
    d.text((x, 565), lab, font=font("ExtraBold", 36), fill=VS, anchor="mm")
    d.text((x, 603), sub, font=font("Italic", 24), fill=A, anchor="mm")
d.line((540, 650, 540, 1040), fill=VC, width=4)
y = 655
for t, g, a in INDIZI:
    d.rectangle((70, y-4, 1010, y+40), fill=VC)
    d.text((540, y+18), t.upper(), font=font("Bold", 24), fill=VS, anchor="mm")
    fl = font("Regular", 27); ly = y+74
    for x, txt in ((colx[0], g.split(": ",1)[1]), (colx[1], a.split(": ",1)[1])):
        d.text((x, ly), txt, font=fl, fill=GR, anchor="mm")
    y = ly + 58
d.rectangle((70, 1060, 1010, 1160), fill=V)
d.text((540, 1092), "Il piccolo lascia il nido già grande come un adulto:", font=font("Bold", 28), fill=W, anchor="mm")
d.text((540, 1132), "per questo in città non si vedono quasi mai \"piccioncini\".", font=font("Regular", 26), fill=VC, anchor="mm")
footer(d, im)
im.save(OUT/"19-piccione-confronto.png")
print("ok")
