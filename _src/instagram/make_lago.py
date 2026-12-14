#!/usr/bin/env python3
"""Carosello Instagram 1080x1350 "D'inverno al lago: chi vedi sull'acqua?" (2 slide).
Le foto sono miniature 960px di Wikimedia Commons (vedi FOTO), scaricate in una cartella passata come argomento.
Uso: python3 make_lago.py <cartella_foto>"""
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

# nome, file, (cx, cy, raggio) del ritaglio sulla foto 960px, come si riconosce
# File Commons: Mute_Swan_Cape_May_RWD.jpg · Anas_platyrhynchos_male.jpg · Fulica_atra_-_Common_coot_27.jpg
#  · Common_Moorhen_(Gallinula_chloropus)_by_RWD.jpg · Ardea_cinerea_qtl1.jpg · Larus_michahellis,_Kavala,_Greece_2013.JPG
FOTO = [
 ("Cigno reale",        "cigno.jpg",      (560, 330, 300), "Bianco, collo a S, becco arancione con il bernoccolo nero."),
 ("Germano reale",      "germano.jpg",    (650, 310, 280), "Il maschio ha la testa verde; la femmina è tutta marrone."),
 ("Folaga",             "folaga.jpg",     (330, 250, 250), "Nera, con lo scudo bianco sulla fronte. Si tuffa."),
 ("Gallinella d'acqua", "gallinella.jpg", (420, 380, 320), "Scura, becco rosso e giallo, alza la coda camminando."),
 ("Airone cenerino",    "airone.jpg",     (660, 340, 300), "Grigio, immobile sulla riva: aspetta un pesce."),
 ("Gabbiano reale",     "gabbiano.jpg",   (560, 320, 300), "Grande, becco giallo con la macchia rossa."),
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
d.text((540, 70), "D'INVERNO AL LAGO", font=font("Bold", 26), fill=G, anchor="mm")
d.text((540, 130), "Chi vedi sull'acqua?", font=serif(66), fill=W, anchor="mm")
d.rectangle((0, 190, 1080, 204), fill=G)
R = 110; rows = [330, 620, 910]; cols = [(70, 316), (800, 572)]
for i, (nome, fn, box, cosa) in enumerate(FOTO):
    y = rows[i//2]; x0, tx = cols[i%2]
    ph, mk = circle(SRC/fn, box, 2*R)
    d.ellipse((x0-6, y-R-6, x0+2*R+6, y+R+6), fill=V)
    im.paste(ph, (x0, y-R), mk)
    fn_name = font("ExtraBold", 30 if len(nome) < 16 else 22)
    d.text((tx, y-62), nome.upper(), font=fn_name, fill=VS, anchor="ls")
    fl = font("Regular", 27); ly = y-28
    for l in wrap(d, cosa, fl, 218)[:4]:
        d.text((tx, ly), l, font=fl, fill=GR, anchor="ls"); ly += 33
d.rectangle((70, 1075, 1010, 1160), fill=VC)
d.text((540, 1118), "E il pane? Scorri →", font=font("Bold", 34), fill=VS, anchor="mm")
footer(d, im)
im.save(OUT/"09-lago-chi-vedi.png")

# ---------- slide 2 ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1080, 190), fill=V)
d.text((540, 70), "AL LAGO E AL PARCO", font=font("Bold", 26), fill=G, anchor="mm")
d.text((540, 130), "Niente pane, grazie", font=serif(66), fill=W, anchor="mm")
d.rectangle((0, 190, 1080, 204), fill=G)
NO = [
 ("Pane, grissini, cracker", "Riempiono la pancia senza nutrire, ammuffiscono e sporcano l'acqua."),
 ("Patatine e cose salate", "Il sale fa male a tutti gli uccelli, grandi e piccoli."),
 ("Avvicinarsi a nidi e piccoli", "Il cigno difende la famiglia a colpi d'ala: si guarda da lontano."),
 ("Rincorrerli per la foto", "Scappare costa energie che d'inverno servono per scaldarsi."),
 ("Lenze e piombi abbandonati", "Si impigliano nelle zampe e nel becco: raccogli i tuoi e segnala gli altri."),
]
y = 290
for t, s in NO:
    d.rectangle((70, y-30, 118, y+18), fill=A)
    d.line((84, y-16, 104, y+4), fill=W, width=5); d.line((104, y-16, 84, y+4), fill=W, width=5)
    d.text((145, y), t, font=font("ExtraBold", 34), fill=VS, anchor="ls")
    fl = font("Regular", 27); ly = y+38
    for l in wrap(d, s, fl, 860)[:2]:
        d.text((145, ly), l, font=fl, fill=GR, anchor="ls"); ly += 32
    y = ly + 62
d.rectangle((70, 1030, 1010, 1160), fill=VC)
d.text((540, 1072), "Sì a: binocolo, quaderno e contare le specie.", font=font("Bold", 29), fill=VS, anchor="mm")
d.text((540, 1112), "Se proprio vuoi dare qualcosa: poche foglie di insalata o piselli.", font=font("Regular", 26), fill=GR, anchor="mm")
d.text((540, 1144), "La scheda sul cigno reale è sul sito.", font=font("Regular", 26), fill=GR, anchor="mm")
footer(d, im)
im.save(OUT/"10-lago-niente-pane.png")
print("ok")
