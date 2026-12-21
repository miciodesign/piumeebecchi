#!/usr/bin/env python3
"""Post "Solstizio d'inverno" in due formati: 1080x1350 per Instagram e 1200x630 per Facebook.
La foto è la miniatura 960px di Wikimedia Commons European_Robin_(Erithacus_rubecula)_-snow-8.jpg,
scaricata in una cartella passata come argomento (nome file: pettirosso.jpg).
Uso: python3 make_solstizio.py <cartella_foto>"""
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

FOTO = ("pettirosso.jpg", (440, 760, 420))   # (cx, cy, raggio) sulla foto 960x1327

def circle(path, box, size):
    im = Image.open(path).convert("RGB")
    cx, cy, r = box
    im = im.crop((cx-r, cy-r, cx+r, cy+r)).resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size*4, size*4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size*4-1, size*4-1), fill=255)
    return im, mask.resize((size, size), Image.LANCZOS)

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur+" "+w).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]

def logo(d, x, y, size, url_x=None, url_size=30):
    f1 = serif(size); fi = serif(size, 400)
    d.text((x, y), "Piume ", font=f1, fill=W, anchor="ls"); x += d.textlength("Piume ", font=f1)
    d.text((x, y), "e", font=fi, fill=G, anchor="ls"); x += d.textlength("e ", font=fi)
    d.text((x, y), "Becchi", font=f1, fill=W, anchor="ls")
    if url_x: d.text((url_x, y), "piumeebecchi.it", font=font("Regular", url_size), fill=VC, anchor="rs")

TESTO = "Da domani la luce torna a crescere, un minuto alla volta. Gli uccelli se ne accorgono prima di noi: a gennaio cince e merli ricominciano a cantare."
LISTA = ["semi di girasole", "palline di grasso senza rete", "acqua non gelata"]

# ---------- Instagram 1080x1350 ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1080, 190), fill=V)
d.text((540, 70), "21 DICEMBRE · SOLSTIZIO D'INVERNO", font=font("Bold", 26), fill=G, anchor="mm")
d.text((540, 130), "Il giorno più corto", font=serif(66), fill=W, anchor="mm")
d.rectangle((0, 190, 1080, 204), fill=G)
R = 250; cx, cy = 540, 500
ph, mk = circle(SRC/FOTO[0], FOTO[1], 2*R)
d.ellipse((cx-R-8, cy-R-8, cx+R+8, cy+R+8), fill=V)
im.paste(ph, (cx-R, cy-R), mk)
d.text((540, 800), "PETTIROSSO", font=font("ExtraBold", 30), fill=VS, anchor="mm")
fl = font("Regular", 31); y = 850
for l in wrap(d, TESTO, fl, 880):
    d.text((540, y), l, font=fl, fill=GR, anchor="mm"); y += 40
d.rectangle((70, 1020, 1010, 1160), fill=VC)
d.text((540, 1058), "Cosa serve adesso alla mangiatoia", font=font("Bold", 30), fill=VS, anchor="mm")
d.text((540, 1108), "  ·  ".join(LISTA), font=font("Regular", 27), fill=GR, anchor="mm")
d.rectangle((0, 1200, 1080, 1350), fill=V)
logo(d, 70, 1262, 52, url_x=1010)
im.save(OUT/"13-solstizio.png")

# ---------- Facebook 1200x630 ----------
im = Image.new("RGB", (1200, 630), CR); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1200, 14), fill=G)
R = 230; cx, cy = 290, 315
ph, mk = circle(SRC/FOTO[0], FOTO[1], 2*R)
d.ellipse((cx-R-8, cy-R-8, cx+R+8, cy+R+8), fill=V)
im.paste(ph, (cx-R, cy-R), mk)
x0 = 580
d.text((x0, 110), "21 DICEMBRE · SOLSTIZIO D'INVERNO", font=font("Bold", 22), fill=A, anchor="ls")
d.text((x0, 190), "Il giorno più corto", font=serif(60), fill=VS, anchor="ls")
fl = font("Regular", 26); y = 245
for l in wrap(d, "Da domani la luce torna a crescere, un minuto alla volta. Gli uccelli se ne accorgono prima di noi.", fl, 560):
    d.text((x0, y), l, font=fl, fill=GR, anchor="ls"); y += 34
d.rectangle((x0, 370, 1140, 500), fill=VC)
d.text((x0+20, 410), "Alla mangiatoia adesso:", font=font("Bold", 24), fill=VS, anchor="ls")
fl = font("Regular", 22); y = 446
for l in wrap(d, ", ".join(LISTA) + ".", fl, 520):
    d.text((x0+20, y), l, font=fl, fill=GR, anchor="ls"); y += 30
d.rectangle((0, 540, 1200, 630), fill=V)
logo(d, 60, 600, 40, url_x=1140, url_size=26)
im.save(OUT/"13-solstizio-facebook.png")
print("ok")
