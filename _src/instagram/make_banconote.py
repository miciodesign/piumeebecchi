#!/usr/bin/env python3
"""Carosello Instagram 1080x1350 "Gli uccelli delle nuove banconote euro" (2 slide).
Le foto sono miniature 960px di Wikimedia Commons (vedi FOTO), scaricate in una cartella passata come argomento.
Uso: python3 make_banconote.py <cartella_foto>"""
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

# taglio, nome, file, (cx, cy, raggio) del ritaglio sulla foto 960px, una riga
# File Commons: Wallcreeper_(Tichodroma_muraria)_(51181111456).jpg · Common_Kingfisher,_Alcedo_atthis,_Eisvogel.jpg
#  · Bienenfresser_Merops_apiaster-0972.jpg · White_Stork_(Ciconia_ciconia)_(5).jpg
#  · Saebelschnaebler_(Recurvirostra_avosetta).jpg · Northern_gannet_in_flight,_Lummenfelsen,_Heligoland,_Germany.jpg
FOTO = [
 ("5 €",   "Picchio muraiolo", "picchio.jpg",   (420, 380, 260), "Grigio, ma apre ali rosse. Vive sulle pareti di roccia."),
 ("10 €",  "Martin pescatore", "martin.jpg",    (480, 400, 320), "Azzurro e arancione, si tuffa per i pesciolini."),
 ("20 €",  "Gruccione",        "gruccione.jpg", (520, 300, 240), "Il più colorato d'Italia. Scava il nido nella sabbia."),
 ("50 €",  "Cicogna bianca",   "cicogna.jpg",   (560, 380, 330), "Nidi enormi su pali e campanili."),
 ("100 €", "Avocetta",         "avocetta.jpg",  (430, 300, 270), "Becco curvo all'insù, cammina nelle saline."),
 ("200 €", "Sula bassana",     "sula.jpg",      (560, 320, 290), "Uccello marino: si tuffa dall'alto come un missile."),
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

def header(d, kicker, title):
    d.rectangle((0, 0, 1080, 190), fill=V)
    d.text((540, 70), kicker, font=font("Bold", 26), fill=G, anchor="mm")
    d.text((540, 130), title, font=serif(62), fill=W, anchor="mm")
    d.rectangle((0, 190, 1080, 204), fill=G)

# ---------- slide 1: i sei uccelli ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
header(d, "LE NUOVE BANCONOTE EURO", "Sei tagli, sei uccelli")
R = 110; rows = [330, 620, 910]; cols = [(70, 316), (800, 572)]
for i, (taglio, nome, fn, box, cosa) in enumerate(FOTO):
    y = rows[i//2]; x0, tx = cols[i%2]
    ph, mk = circle(SRC/fn, box, 2*R)
    d.ellipse((x0-6, y-R-6, x0+2*R+6, y+R+6), fill=V)
    im.paste(ph, (x0, y-R), mk)
    # etichetta gialla con il taglio, in basso a destra del cerchio
    bf = font("ExtraBold", 26); bw = d.textlength(taglio, font=bf) + 28
    bx, by = x0 + 2*R - bw + 10, y + R - 44
    d.rounded_rectangle((bx, by, bx+bw, by+44), radius=12, fill=G)
    d.text((bx+bw/2, by+22), taglio, font=bf, fill=VS, anchor="mm")
    fn_name = font("ExtraBold", 30 if len(nome) < 16 else 24)
    d.text((tx, y-62), nome.upper(), font=fn_name, fill=VS, anchor="ls")
    fl = font("Regular", 27); ly = y-28
    for l in wrap(d, cosa, fl, 218)[:4]:
        d.text((tx, ly), l, font=fl, fill=GR, anchor="ls"); ly += 33
d.rectangle((70, 1075, 1080-70, 1160), fill=VC)
d.text((540, 1118), "Quali puoi vedere in Italia? Scorri →", font=font("Bold", 34), fill=VS, anchor="mm")
footer(d, im)
im.save(OUT/"11-banconote-sei-uccelli.png")

# ---------- slide 2: dove vederli ----------
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
header(d, "LE NUOVE BANCONOTE EURO", "Dove vederli in Italia")
DOVE = [
 ("Picchio muraiolo", "D'inverno su gole, dighe e vecchi castelli: un puntino grigio che apre le ali rosse."),
 ("Martin pescatore", "Fiumi e canali con acqua pulita, tutto l'anno: un lampo azzurro a pelo d'acqua."),
 ("Gruccione", "Da maggio ad agosto, cave di sabbia e rive alte dei fiumi. Si sente prima di vederlo."),
 ("Cicogna bianca", "In primavera sui nidi giganti di pali e campanili, dal Piemonte alla Sicilia."),
 ("Avocetta", "Saline e lagune, anche d'inverno: Delta del Po, Comacchio, Cervia, Cagliari."),
 ("Sula bassana", "Solo in mare aperto, di passaggio: con fortuna da un traghetto o da un promontorio."),
]
y = 275
for i, (t, s) in enumerate(DOVE):
    col = A if i % 2 == 0 else V
    d.ellipse((70, y-30, 118, y+18), fill=col)
    d.text((94, y-6), str(i+1), font=font("ExtraBold", 26), fill=W, anchor="mm")
    d.text((145, y), t, font=font("ExtraBold", 32), fill=VS, anchor="ls")
    fl = font("Regular", 26); ly = y+36
    for l in wrap(d, s, fl, 860)[:2]:
        d.text((145, ly), l, font=fl, fill=GR, anchor="ls"); ly += 31
    y = ly + 40
d.rectangle((70, 1050, 1010, 1160), fill=VC)
d.text((540, 1088), "Le schede per la scuola di gruccione, picchio muraiolo e avocetta", font=font("Bold", 27), fill=VS, anchor="mm")
d.text((540, 1128), "sono sul sito, con la pagina su tutte le banconote.", font=font("Regular", 26), fill=GR, anchor="mm")
footer(d, im)
im.save(OUT/"12-banconote-dove-vederli.png")
print("ok")
