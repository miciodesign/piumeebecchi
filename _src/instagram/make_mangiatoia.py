#!/usr/bin/env python3
"""Carosello Instagram 1080x1350 "Chi viene alla mangiatoia?" (2 slide).
Le foto sono miniature 960px di Wikimedia Commons (vedi FOTO), scaricate in una cartella passata come argomento.
Uso: python3 make_mangiatoia.py <cartella_foto>"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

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

# nome, file, (cx, cy, raggio) del ritaglio sulla foto 960px, cosa mangia
FOTO = [
 ("Cinciallegra", "cinciallegra.jpg", (470, 300, 300), "Girasole e palline di grasso. Arriva per prima."),
 ("Cardellino",   "cardellino.jpg",   (600, 300, 250), "Semi piccoli: niger e girasole decorticato."),
 ("Pettirosso",   "pettirosso.jpg",   (480, 480, 470), "A terra: fiocchi d'avena, uvetta, vermi della farina."),
 ("Merlo",        "merlo.jpg",        (330, 300, 300), "A terra: mele a pezzi e uvetta."),
 ("Fringuello",   "fringuello.jpg",   (480, 600, 470), "Raccoglie i semi caduti sotto la mangiatoia."),
 ("Verdone",      "verdone2.jpg",     (560, 330, 320), "Girasole, e tanto. Vorace e un po' prepotente."),
]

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

# ---------- slide 1 ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1080, 190), fill=V)
d.text((540, 70), "IN INVERNO", font=font("Bold", 26), fill=G, anchor="mm", spacing=4)
d.text((540, 130), "Chi viene alla mangiatoia?", font=serif(66), fill=W, anchor="mm")
d.rectangle((0, 190, 1080, 204), fill=G)
R = 110; rows = [330, 620, 910]; cols = [(70, 316), (800, 572)]
for i, (nome, fn, box, cosa) in enumerate(FOTO):
    y = rows[i//2]; x0, tx = cols[i%2]
    ph, mk = circle(SRC/fn, box, 2*R)
    d.ellipse((x0-6, y-R-6, x0+2*R+6, y+R+6), fill=V)
    im.paste(ph, (x0, y-R), mk)
    d.text((tx, y-62), nome.upper(), font=font("ExtraBold", 30), fill=VS, anchor="ls")
    fl = font("Regular", 27); ly = y-28
    for l in wrap(d, cosa, fl, 218)[:4]:
        d.text((tx, ly), l, font=fl, fill=GR, anchor="ls"); ly += 33
d.rectangle((70, 1075, 1010, 1160), fill=VC)
d.text((540, 1118), "E cosa non dare mai?  Scorri →", font=font("Bold", 34), fill=VS, anchor="mm")
footer(d, im)
im.save(OUT/"07-mangiatoia-chi-viene.png")

# ---------- slide 2 ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1080, 190), fill=V)
d.text((540, 70), "ALLA MANGIATOIA", font=font("Bold", 26), fill=G, anchor="mm")
d.text((540, 130), "Cosa non dare mai", font=serif(66), fill=W, anchor="mm")
d.rectangle((0, 190, 1080, 204), fill=G)
NO = [
 ("Pane, grissini, biscotti, pasta", "Riempiono senza nutrire, ammuffiscono e attirano piccioni e ratti."),
 ("Tutto ciò che è salato", "Arachidi da aperitivo, patatine, salumi: i reni di 15 grammi non reggono il sale."),
 ("Latte e latticini freschi", "Gli uccelli non digeriscono il lattosio."),
 ("Avanzi fritti, burro, margarina", "Imbrattano le piume: l'uccello perde l'isolamento dal freddo."),
 ("Cocco grattugiato essiccato", "Si gonfia nello stomaco. La mezza noce fresca con il grasso va bene."),
 ("Semi ammuffiti o rancidi", "Se il sacco odora di stantio, buttalo."),
 ("Cibo per cani e gatti", "Non è per loro e attira gatti e ratti sotto la mangiatoia."),
]
y = 268
for t, s in NO:
    d.rectangle((70, y-30, 118, y+18), fill=A)
    d.line((84, y-16, 104, y+4), fill=W, width=5); d.line((104, y-16, 84, y+4), fill=W, width=5)
    d.text((145, y), t, font=font("ExtraBold", 34), fill=VS, anchor="ls")
    fl = font("Regular", 27); ly = y+38
    for l in wrap(d, s, fl, 860)[:2]:
        d.text((145, ly), l, font=fl, fill=GR, anchor="ls"); ly += 32
    y = ly + 40
d.rectangle((70, 1050, 1010, 1160), fill=VC)
d.text((540, 1088), "Sì a: girasole, palline di grasso, mele, fiocchi d'avena.", font=font("Bold", 29), fill=VS, anchor="mm")
d.text((540, 1130), "E acqua sempre, anche quando gela. Guida completa sul sito.", font=font("Regular", 27), fill=GR, anchor="mm")
footer(d, im)
im.save(OUT/"08-mangiatoia-cosa-non-dare.png")
print("ok")
