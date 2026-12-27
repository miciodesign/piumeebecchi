#!/usr/bin/env python3
"""Immagine "Uccello a terra? Cosa fare": Facebook 1200x630 e Instagram 1080x1350. Nessuna foto."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
OUT = pathlib.Path(__file__).parent
V="#1f4d3a"; VS="#153627"; G="#f5c518"; W="#ffffff"; VC="#e4efe7"; CR="#fbf8f1"; R="#d9453b"; RC="#fdecea"
F="/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-"
B="/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf"
def font(w, s): return ImageFont.truetype(F+w+".ttf", s)
def serif(s, wght=700):
    f = ImageFont.truetype(B, s)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur+" "+w).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]
def logo(d, x, y, size, url_x, url_size):
    f1 = serif(size); fi = serif(size, 400)
    d.text((x, y), "Piume ", font=f1, fill=W, anchor="ls"); x += d.textlength("Piume ", font=f1)
    d.text((x, y), "e", font=fi, fill=G, anchor="ls"); x += d.textlength("e ", font=fi)
    d.text((x, y), "Becchi", font=f1, fill=W, anchor="ls")
    d.text((url_x, y), "piumeebecchi.it", font=font("Regular", url_size), fill=VC, anchor="rs")
STEPS = [("Se è piumato e vispo", "Lascialo lì e guarda da lontano per un'ora: i genitori sono vicini."),
         ("Se è ferito o nudo", "Scatola di cartone con fori, al buio. Niente cibo né acqua."),
         ("Chiama il 1515", "Carabinieri Forestali: ti dicono il centro di recupero della tua zona.")]
def badge(d, x, y, h):
    f = font("ExtraBold", int(h*0.55)); w = int(d.textlength("SOS", font=f)) + int(h*0.7)
    d.rounded_rectangle((x, y, x+w, y+h), radius=int(h*0.25), fill=R)
    d.text((x+w/2, y+h/2+2), "SOS", font=f, fill=W, anchor="mm"); return w

# Facebook 1200x630
im = Image.new("RGB", (1200, 630), CR); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1200, 150), fill=V); d.rectangle((0, 150, 1200, 160), fill=G)
w = badge(d, 50, 32, 86)
d.text((50+w+30, 76), "Uccello a terra? Cosa fare", font=serif(58), fill=W, anchor="lm")
cw = 340; gap = 40; x0 = 50
for i, (t, s) in enumerate(STEPS):
    x = x0 + i*(cw+gap); y = 195
    d.rounded_rectangle((x, y, x+cw, y+310), radius=18, fill=RC if i == 2 else VC)
    d.ellipse((x+20, y+20, x+80, y+80), fill=R if i == 2 else V)
    d.text((x+50, y+50), str(i+1), font=font("ExtraBold", 36), fill=W, anchor="mm")
    d.text((x+20, y+112), t, font=font("ExtraBold", 31), fill=VS, anchor="lm")
    yy = y+150
    for l in wrap(d, s, font("Regular", 27), cw-40):
        d.text((x+20, yy), l, font=font("Regular", 27), fill="#2f3a34", anchor="lm"); yy += 36
d.rectangle((0, 550, 1200, 630), fill=V)
logo(d, 50, 603, 40, 1150, 28)
im.save(OUT/"14-sos-uccello-facebook.png")

# Instagram 1080x1350
im = Image.new("RGB", (1080, 1350), CR); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1080, 260), fill=V); d.rectangle((0, 260, 1080, 274), fill=G)
w = badge(d, 60, 70, 120)
d.text((60+w+30, 130), "Uccello a terra?", font=serif(70), fill=W, anchor="lm")
d.text((60, 220), "Cosa fare, in 3 mosse", font=font("Regular", 40), fill=VC, anchor="lm")
cw = 960; y = 310
for i, (t, s) in enumerate(STEPS):
    d.rounded_rectangle((60, y, 60+cw, y+270), radius=22, fill=RC if i == 2 else VC)
    d.ellipse((90, y+30, 170, y+110), fill=R if i == 2 else V)
    d.text((130, y+70), str(i+1), font=font("ExtraBold", 48), fill=W, anchor="mm")
    d.text((200, y+70), t, font=font("ExtraBold", 44), fill=VS, anchor="lm")
    yy = y+140
    for l in wrap(d, s, font("Regular", 36), cw-80):
        d.text((90, yy), l, font=font("Regular", 36), fill="#2f3a34", anchor="lm"); yy += 48
    y += 300
d.text((540, 1240), "Non tenerlo in casa. Dettagli su piumeebecchi.it/aiuto-uccello-ferito", font=font("Regular", 28), fill=VS, anchor="mm")
d.rectangle((0, 1275, 1080, 1350), fill=V)
logo(d, 60, 1325, 38, 1020, 28)
im.save(OUT/"14-sos-uccello.png")
