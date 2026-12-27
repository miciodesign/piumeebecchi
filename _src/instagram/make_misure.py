#!/usr/bin/env python3
"""Immagine "Quanto sono grandi gli uccelli del giardino" 1080x1350 (grafico a barre nostro, nessuna foto altrui)."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
OUT = pathlib.Path(__file__).parent
V="#1f4d3a"; VS="#153627"; G="#f5c518"; W="#ffffff"; VC="#e4efe7"; CR="#fbf8f1"
F="/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-"
B="/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf"
def font(w, s): return ImageFont.truetype(F+w+".ttf", s)
def serif(s, wght=700):
    f = ImageFont.truetype(B, s)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
DATI=[("Merlo",24,"24 cm · 100 g"),("Tordo bottaccio",23,"23 cm · 83 g"),("Storno",22,"22 cm · 85 g"),
("Passera d'Italia",15.5,"15-16 cm"),("Pettirosso",14,"14 cm · 18 g"),("Cinciallegra",14,"14 cm · 18 g"),
("Cinciarella",12,"12 cm · 11 g"),("Scricciolo",9.5,"9-10 cm · 7-12 g"),("Regolo",9,"9 cm · 6 g")]
im=Image.new("RGB",(1080,1350),CR); d=ImageDraw.Draw(im)
d.rectangle((0,0,1080,230),fill=V); d.rectangle((0,230,1080,244),fill=G)
d.text((540,80),"UCCELLI DEL GIARDINO",font=font("Bold",28),fill=G,anchor="mm")
d.text((540,150),"Quanto sono grandi?",font=serif(72),fill=W,anchor="mm")
d.text((540,205),"Lunghezza, dal becco alla coda",font=font("Regular",30),fill=VC,anchor="mm")
y=268; x0=60; maxw=560
for n,l,t in DATI:
    d.text((x0,y+22),n,font=font("ExtraBold",32),fill=VS,anchor="lm")
    by=y+52; w=int(maxw*l/24)
    d.rounded_rectangle((x0,by,x0+maxw,by+26),radius=13,fill=VC)
    d.rounded_rectangle((x0,by,x0+max(w,26),by+26),radius=13,fill=V)
    d.text((x0+maxw+24,by+13),t,font=font("Regular",30),fill="#2f3a34",anchor="lm")
    y+=105
d.text((540,1252),"Valori medi: variano da un esemplare all'altro",font=font("Regular",26),fill="#5e6a63",anchor="mm")
d.rectangle((0,1275,1080,1350),fill=V)
f1=serif(38); fi=serif(38,400); x=60; yy=1325
d.text((x,yy),"Piume ",font=f1,fill=W,anchor="ls"); x+=d.textlength("Piume ",font=f1)
d.text((x,yy),"e",font=fi,fill=G,anchor="ls"); x+=d.textlength("e ",font=fi)
d.text((x,yy),"Becchi",font=f1,fill=W,anchor="ls")
d.text((1020,yy),"piumeebecchi.it",font=font("Regular",28),fill=VC,anchor="rs")
im.save(OUT/"15-misure-uccelli-giardino.png")
