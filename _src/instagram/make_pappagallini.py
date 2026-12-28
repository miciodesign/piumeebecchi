#!/usr/bin/env python3
"""Carosello Instagram 1080x1350 "Pappagallino, cocorita, calopsite o inseparabile?" (2 slide).
Le foto sono miniature 960px di Wikimedia Commons (vedi FOTO), scaricate in una cartella passata come argomento:
  cocorita.jpg     = File:Budgerigar_RWD.jpg
  calopsite.jpg    = File:Cockatiel_3.jpg
  inseparabile.jpg = File:Peach-faced_Lovebird_RWD.jpg
  parrocchetto.jpg = File:Rose-ringed_Parakeet_RWD.jpg
Uso: python3 make_pappagallini.py <cartella_foto>"""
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

# nome, sottotitolo, file, (cx, cy, raggio) del ritaglio sulla foto 960px, come lo riconosci
FOTO = [
 ("Cocorita", "= pappagallino ondulato", "cocorita.jpg", (510, 215, 185),
  "Circa 18 cm. Coda lunga e sottile, righe nere ondulate sulla nuca. È lei il \"pappagallino\"."),
 ("Calopsite", "Nymphicus hollandicus", "calopsite.jpg", (440, 430, 330),
  "Circa 30 cm, il triplo. Ciuffo che si alza e si abbassa, guance arancioni."),
 ("Inseparabile", "Agapornis", "inseparabile.jpg", (620, 330, 320),
  "Circa 15 cm ma tozzo. Coda corta, becco grosso, faccia pesca. Sempre in coppia."),
 ("Parrocchetto dal collare", "Psittacula krameri", "parrocchetto.jpg", (580, 300, 280),
  "Circa 40 cm. Verde, becco rosso. Vive libero nei parchi delle città."),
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

def header(d, kicker, title, size=62):
    d.rectangle((0, 0, 1080, 190), fill=V)
    d.text((540, 70), kicker, font=font("Bold", 26), fill=G, anchor="mm")
    d.text((540, 130), title, font=serif(size), fill=W, anchor="mm")
    d.rectangle((0, 190, 1080, 204), fill=G)

# ---------- slide 1 ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
header(d, "IN NEGOZIO LI CHIAMANO TUTTI \"PAPPAGALLINI\"", "Ma chi è chi?", 70)
R = 100; rows = [325, 545, 765, 985]
for i, (nome, sotto, fn, box, come) in enumerate(FOTO):
    y = rows[i]
    ph, mk = circle(SRC/fn, box, 2*R)
    d.ellipse((70-6, y-R-6, 70+2*R+6, y+R+6), fill=V)
    im.paste(ph, (70, y-R), mk)
    tx = 320
    d.text((tx, y-58), nome.upper(), font=font("ExtraBold", 31), fill=VS, anchor="ls")
    d.text((tx, y-24), sotto, font=font("Italic", 25), fill=A, anchor="ls")
    fl = font("Regular", 27); ly = y+16
    for l in wrap(d, come, fl, 690)[:3]:
        d.text((tx, ly), l, font=fl, fill=GR, anchor="ls"); ly += 33
d.rectangle((70, 1110, 1010, 1172), fill=VC)
d.text((540, 1141), "Come riconoscerli in 5 secondi  Scorri →", font=font("Bold", 32), fill=VS, anchor="mm")
footer(d, im)
im.save(OUT/"16-pappagallini-chi-e-chi.png")

# ---------- slide 2 ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
header(d, "COCORITA, CALOPSITE O INSEPARABILE?", "Riconoscili in 5 secondi", 62)
STEP = [
 ("Guarda la testa", "Ciuffo che si alza: calopsite. Testa liscia: cocorita o inseparabile."),
 ("Guarda la coda", "Lunga e sottile come una matita: cocorita. Corta e squadrata: inseparabile."),
 ("Guarda la nuca", "Righe nere ondulate su giallo, bianco o azzurro: cocorita. Non sbaglia quasi mai."),
 ("Guarda il becco", "Piccolo, color corno, con la cera blu o marrone sopra: cocorita. Grosso e rosso: inseparabile."),
 ("Chiedi il nome scientifico", "Un venditore serio lo sa. \"È un pappagallino\" non è una risposta."),
]
y = 290
for i, (t, s) in enumerate(STEP, 1):
    d.ellipse((70, y-40, 134, y+24), fill=A)
    d.text((102, y-8), str(i), font=font("ExtraBold", 36), fill=W, anchor="mm")
    d.text((165, y), t, font=font("ExtraBold", 36), fill=VS, anchor="ls")
    fl = font("Regular", 28); ly = y+42
    for l in wrap(d, s, fl, 840)[:2]:
        d.text((165, ly), l, font=fl, fill=GR, anchor="ls"); ly += 34
    y = ly + 44
d.rectangle((70, 1030, 1010, 1172), fill=VC)
d.text((540, 1072), "Cocorita, cocorito, pappagallino ondulato, budgie:", font=font("Bold", 29), fill=VS, anchor="mm")
d.text((540, 1110), "stesso uccello, Melopsittacus undulatus. E in casa vanno almeno in due.", font=font("Regular", 26), fill=GR, anchor="mm")
d.text((540, 1146), "Guida completa e confronto sul sito.", font=font("Regular", 26), fill=GR, anchor="mm")
footer(d, im)
im.save(OUT/"17-pappagallini-riconoscerli.png")
print("ok")
