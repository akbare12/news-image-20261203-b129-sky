#!/usr/bin/env python3
"""Sky/navy broadsheet for Thursday 3 December 2026. Deterministic PIL render."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
NAVY = (10, 42, 84); NAVY2 = (16, 64, 116); SKY = (205, 233, 247)
SKYBG = (218, 240, 250); PALE = (240, 249, 253); WHITE = (255, 255, 255)
INK = (18, 34, 52); MUT = (74, 96, 116); RED = (192, 32, 40)
TEAL = (0, 112, 112); GOLD = (232, 164, 32); LINE = (150, 196, 222)
FDIR = "/usr/share/fonts/truetype/liberation/"
def F(name, size): return ImageFont.truetype(FDIR + name, size)
SERB = lambda s: F("LiberationSerif-Bold.ttf", s)
SER = lambda s: F("LiberationSerif-Regular.ttf", s)
SANB = lambda s: F("LiberationSans-Bold.ttf", s)
SAN = lambda s: F("LiberationSans-Regular.ttf", s)

# n, kicker, headline, body, source, badge, why (leads only)
CARDS = [
 (1,"UKRAINE \u00b7 WAR","Missile hits Kyiv mall roof, 4 dead",
  "Obolon mall struck Thursday. Wednesday barrage killed 25, hit the German embassy + National Opera; 90+ wounded.",
  "BBC \u00b7 Reuters","CONFIRMED","WHY IT MATTERS: Kyiv civilians and diplomats are in the direct line of fire."),
 (2,"NEPAL \u00b7 DISASTER","5,366 dead: Nepal declares missing lost",
  "3,915 missing declared dead after the August glacial flood. 1,370 still missing, 33,000 affected; rebuild $4.77bn.",
  "Reuters \u00b7 AP","OFFICIAL","WHY IT MATTERS: The official toll turns a flood into a national recovery bill."),
 (3,"IRAN \u00b7 ENERGY","Hormuz tanker blast: mine claim denied",
  "IRGC claims it mined the strait; US officials deny any ship was hit, main lane clear. Oil fell 2.6% to $84.72.",
  "Reuters","CLAIM","WHY IT MATTERS: A CLAIM, not settled fact \u2014 yet it moved oil and shipping risk."),
 (4,"CHINA \u00b7 NORTH KOREA","Kim ends rare China visit by armored train",
  "Tea with Xi in Tianjin, then home by armored train after the state visit.","Yonhap \u00b7 Reuters","REPORTED",""),
 (5,"MARKETS \u00b7 CRYPTO","Bitcoin plunges 14% in a day",
  "Crypto market under $2tn after NSA warns AI + quantum could break today's encryption.","Reuters \u00b7 BBC","CONFIRMED",""),
 (6,"SOUTH KOREA \u00b7 COURTS","Kim Keon Hee 5-year term upheld",
  "Supreme Court upholds the sentence Thursday; total now 9 years.","Reuters \u00b7 AP","CONFIRMED",""),
 (7,"SPACE \u00b7 SCIENCE","Europa Clipper swings past Earth 20:14 UTC",
  "~3,200 km over the Atlantic west of Africa, stealing speed for Jupiter.","NASA JPL \u00b7 BBC Sky at Night","TODAY",""),
 (8,"GLOBAL \u00b7 CLIMATE","Strongest El Ni\u00f1o since 1950 under way",
  "WMO: it lasts to March, with heat + flood risk worldwide.","Reuters \u00b7 UN","OFFICIAL",""),
 (9,"GAZA \u00b7 AID","Storm floods 20,000+ Gaza tents",
  "4,902 families at 67 sites; five children drowned in Khan Younis; 1.4m live in tents.","UN OCHA \u00b7 CARE","REPORTED",""),
 (10,"INDIA \u00b7 POLITICS","India passes 850-seat delimitation 177\u201365",
  "Package carries a 33% women's quota for the 2029 election.","Hindu BusinessLine \u00b7 ANI","CONFIRMED",""),
 (11,"EUROPE \u00b7 DEFENCE","Denmark joins French nuclear umbrella",
  "Frederiksen + Macron sign in Paris; no French weapons in Denmark, Paris keeps control.","Reuters \u00b7 Elysee","OFFICIAL",""),
 (12,"BRITAIN \u00b7 CYBER","UK bans ransom payments by hospitals, schools",
  "Public bodies + critical infrastructure must not pay; big firms report attacks in 72h.","Reuters \u00b7 BBC","OFFICIAL",""),
 (13,"SAUDI ARABIA \u00b7 SYRIA","Syrian navy chief dies at Saudi base",
  "Damascus + Riyadh: training accident, joint probe; Syrian sources blame Houthi strike, 4 hurt.",
  "AP \u00b7 Reuters","REPORTED",""),
]
ALSO = [
 "El Salvador forces move against gangs \u2014 France 24",
 "Pope condemns West Bank church arson \u2014 AP",
 "Nvidia's Huang faces Senate AI-chip hearing \u2014 AP",
 "Gaza force named: Morocco, Kosovo, Albania join \u2014 Reuters",
 "Vatican report blames Church over abuse victims \u2014 Reuters",
 "Yamal out until 2027, hamstring injury \u2014 Reuters",
 "Nobel Peace chair removed, first in 125 years \u2014 BBC",
 "Sudan: 19m acutely hungry, UN warns \u2014 UN",
 "Japan rejects China East China Sea claim \u2014 SCMP",
 "Eisenkot coalition talks stumble over two rabbis \u2014 AP",
 "Brent settles at $95.53 \u2014 Markets",
 "Sri Lanka flood toll 355 \u2014 Wires",
 "Chess: Gukesh\u2013Sindarov 4.5\u20132.5 \u2014 Chess Wires",
 "Fort Hood execution route cleared \u2014 AP",
 "Mackay quake M5.3, Queensland, 02:21 UTC \u2014 9 News / Geoscience Australia",
 "Haaland 100th home City goal; Leeds 2\u20130, Arsenal 1\u20131, lead 4 pts \u2014 Reuters \u00b7 IANS",
 "Doncic 45-pt triple-double (91st), Lakers 129\u2013123 \u2014 Field Level Media",
 "Hyland 0.6s buzzer-beater, Wolves 24-pt comeback \u2014 Field Level Media",
 "Snooker: Trump 6\u20132 O'Connor; Wu 6\u20135 Ding, York \u2014 Sportradar",
 "Knight Riders chase 155, beat Giants by 4 wkts (ILT20) \u2014 Sportradar",
 "Dow +322, seven straight up days \u2014 Reuters \u00b7 PSG",
 "Gold +1.6% to $3,662/oz \u2014 Reuters \u00b7 Gold",
 "Sensex \u2212263, third session, before RBI call \u2014 Hindu BusinessLine",
 "Safran buys control of Theon for \u20ac3.9bn \u2014 Reuters \u00b7 Morningstar",
 "Hershey buys BUILT Brands for $2.8bn \u2014 Reuters \u00b7 Food Business News",
 "Tech Mahindra puts Gemini AI on 50,000 staff \u2014 PR Newswire \u00b7 ANI",
 "Brain-protein ageing + APOE study \u2014 Mayo Clinic \u00b7 Neuron",
 "Colorado snow warning, 5\u201310 in on I-25 \u2014 NWS \u00b7 Travelers Today",
]
DATECHECK = [
 "Spotify Wrapped / Bad Bunny \u2014 2 Dec",
 "Mauritania migrant boat sank 30 Nov (toll 1\u20132 Dec)",
 "Copernicus Nov heat record +2.05\u00b0C \u2014 2 Dec",
 "Warren Buffett dies aged 96 \u2014 1 Dec",
 "Michael Caine dies aged 93 \u2014 1 Dec",
 "Kim arrives Beijing \u2014 1 Dec (return is 3 Dec)",
 "FAO food-price report \u2014 2 Dec",
]
STATS = [("5,366","Nepal flood dead"),("4","Kyiv mall dead Thu"),("\u221214%","Bitcoin in a day"),
         ("20,000+","Gaza tents flooded"),("20:14 UTC","Clipper Earth swingby"),("177\u201365","India delimitation vote")]

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(d, text, x, y, maxw, font, fill, lh, maxlines=9):
    for ln in wrap(d, text, font, maxw)[:maxlines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def badge(d, text, x, y):
    col = {"CONFIRMED":NAVY2,"OFFICIAL":TEAL,"REPORTED":(90,104,120),
           "CLAIM":RED,"TODAY":(196,96,0)}[text]
    f = SANB(8); w = d.textlength(text, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], 3, fill=col)
    d.text((x + 5, y + 2), text, font=f, fill=WHITE)
    return x + w

def scene(d, n, x, y, w, h):
    """Flat-vector scene strip, one readable motif per card."""
    bg = [(214,232,246),(226,240,232),(250,236,205),(232,228,246),(250,240,205),
          (230,236,244),(16,42,84),(252,238,205),(224,238,246),(250,240,218),
          (222,234,250),(226,242,238),(214,234,246)][n - 1]
    d.rectangle([x, y, x + w, y + h], fill=bg)
    cx, cy, s = x + w / 2, y + h / 2, min(w, h)
    if n == 1:  # mall + smoke + missile trail
        d.rectangle([x+18,y+h-16,x+w-30,y+h-4], fill=NAVY2)
        d.rectangle([cx-46,y+h-34,cx+30,y+h-16], fill=(70,110,150))
        for i in range(4): d.rectangle([cx-38+i*18,y+h-29,cx-28+i*18,y+h-21], fill=GOLD)
        for i in range(5): d.rectangle([x+26+i*(w-70)/5,y+h-13,x+40+i*(w-70)/5,y+h-7], fill=GOLD)
        d.line([x+w-16,y+4,cx+8,y+h-18], fill=RED, width=3)
        for dx,dy,r in [(0,0,9),(13,-5,7),(-13,-4,6)]: d.ellipse([cx+dx-r,y+12+dy-r,cx+dx+r,y+12+dy+r], fill=(120,132,144))
    elif n == 2:  # peaks + flood + tent
        d.polygon([(x+8,y+h-14),(x+w*0.34,y+6),(x+w*0.58,y+h-14)], fill=(96,130,160))
        d.polygon([(x+w*0.34,y+6),(x+w*0.42,y+18),(x+w*0.27,y+18)], fill=WHITE)
        d.rectangle([x,y+h-13,x+w,y+h], fill=(46,140,200))
        d.polygon([(x+w-52,y+h-13),(x+w-32,y+h-32),(x+w-12,y+h-13)], fill=GOLD)
    elif n == 3:  # tanker + mine + waves
        d.polygon([(x+70,y+h-16),(x+w-20,y+h-16),(x+w-38,y+h-5),(x+86,y+h-5)], fill=RED)
        d.rectangle([x+w-56,y+h-32,x+w-36,y+h-16], fill=NAVY)
        d.rectangle([x+96,y+h-24,x+170,y+h-16], fill=(150,60,50))
        d.ellipse([x+30,y+14,x+46,y+30], fill=INK)
        for a in range(0,360,45):
            import math; d.line([x+38,y+22,x+38+12*math.cos(math.radians(a)),y+22+12*math.sin(math.radians(a))], fill=INK, width=2)
        d.text((x+38,y+36),"MINE?",font=SANB(8),fill=RED,anchor="ma")
        for i in range(4): d.arc([x+14+i*w/4,y+h-12,x+44+i*w/4,y+h+2],180,360,fill=NAVY2,width=2)
    elif n == 4:  # armored train
        d.rectangle([x+14,y+h-30,x+w-14,y+h-12], fill=(52,72,52))
        d.rectangle([x+14,y+h-36,x+w-60,y+h-30], fill=(70,92,70))
        for i in range(6): d.rectangle([x+24+i*(w-60)/6,y+h-26,x+38+i*(w-60)/6,y+h-18], fill=GOLD)
        d.line([x+8,y+h-8,x+w-8,y+h-8], fill=INK, width=3)
        for i in range(8): d.line([x+14+i*(w-28)/7,y+h-11,x+14+i*(w-28)/7,y+h-5], fill=INK, width=2)
    elif n == 5:  # coin + falling chart
        r = s*0.34; d.ellipse([cx-r-24,cy-r,cx+r-24,cy+r], fill=GOLD, outline=(176,116,0), width=3)
        d.text((cx-24,cy), "\u20bf", font=SANB(int(r*1.15)), fill=(120,74,0), anchor="mm")
        d.line([cx+16,y+8,cx+44,y+h*0.45,cx+66,y+h*0.38,x+w-12,y+h-8], fill=RED, width=4)
        d.polygon([(x+w-12,y+h-8),(x+w-26,y+h-10),(x+w-14,y+h-22)], fill=RED)
    elif n == 6:  # courthouse + gavel
        d.polygon([(x+22,y+16),(cx-14,y+4),(x+w-70,y+16)], fill=NAVY2)
        for i in range(4): d.rectangle([x+30+i*(w-112)/3,y+18,x+38+i*(w-112)/3,y+h-10], fill=NAVY2)
        d.rectangle([x+18,y+h-10,x+w-66,y+h-4], fill=NAVY)
        d.line([x+w-44,y+h-12,x+w-20,y+16], fill=(120,74,30), width=5)
        d.rectangle([x+w-34,y+6,x+w-12,y+18], fill=(150,96,40))
    elif n == 7:  # spacecraft + Earth + arc
        d.arc([x+8,y-14,x+w-8,y+h+26],200,340,fill=GOLD,width=3)
        d.ellipse([x+w-52,y+h-34,x+w-14,y+h+4], fill=(46,140,200))
        d.ellipse([x+w-44,y+h-28,x+w-30,y+h-16], fill=(70,170,110))
        d.rectangle([cx-34,cy-6,cx-8,cy+6], fill=(90,170,230)); d.rectangle([cx+8,cy-6,cx+34,cy+6], fill=(90,170,230))
        d.ellipse([cx-9,cy-9,cx+9,cy+9], fill=WHITE, outline=GOLD, width=2)
        for dx,dy in [(24,10),(52,22),(w-70,12)]: d.ellipse([x+dx,y+dy,x+dx+3,y+dy+3], fill=WHITE)
    elif n == 8:  # sun + Pacific waves
        r=s*0.26; d.ellipse([cx-r,y+4,cx+r,y+4+2*r], fill=GOLD)
        for i in range(3):
            yy=y+h-18+i*6
            d.line([(x+10+j*14, yy+(4 if j%2 else -2)) for j in range(int((w-20)/14))], fill=(0,120,180), width=3)
    elif n == 9:  # tent row + puddle
        for i in range(4):
            tx=x+12+i*(w-24)/4
            d.polygon([(tx,y+h-14),(tx+(w-24)/8,y+10),(tx+(w-24)/4-4,y+h-14)], fill=[WHITE,GOLD,WHITE,(180,210,230)][i], outline=MUT)
        d.ellipse([x+16,y+h-12,x+w-16,y+h-2], fill=(90,170,220))
    elif n == 10:  # parliament dome
        d.rectangle([x+20,y+h-16,x+w-20,y+h-4], fill=(196,140,80))
        d.pieslice([cx-30,y+2,cx+30,y+44],180,360,fill=(160,96,48))
        d.line([cx,y+2,cx,y-4], fill=INK, width=2); d.polygon([(cx,y-4),(cx+16,y),(cx,y+4)], fill=(240,130,30))
        for i in range(6): d.rectangle([x+30+i*(w-72)/5,y+h-14,x+36+i*(w-72)/5,y+h-6], fill=WHITE)
    elif n == 11:  # umbrella over Europe blob
        d.pieslice([cx-52,y-6,cx+52,y+58],180,360,fill=NAVY2)
        d.line([cx,y+24,cx,y+h-8], fill=INK, width=3); d.arc([cx-10,y+h-20,cx+2,y+h-6],0,180,fill=INK,width=3)
        d.ellipse([cx-26,y+h-24,cx+30,y+h-6], fill=(120,190,140))
        d.text((cx,y+8),"\u2605",font=SANB(13),fill=GOLD,anchor="mm")
    elif n == 12:  # shield + padlock
        d.polygon([(cx-24,y+5),(cx+24,y+5),(cx+24,y+h*0.55),(cx,y+h-4),(cx-24,y+h*0.55)], fill=NAVY2)
        d.rounded_rectangle([cx-11,cy-2,cx+11,cy+16],3,fill=GOLD)
        d.arc([cx-8,cy-16,cx+8,cy+2],180,360,fill=GOLD,width=4)
        d.ellipse([cx-3,cy+4,cx+3,cy+10], fill=INK)
    else:  # warship + anchor
        d.polygon([(x+14,y+h-16),(x+w-30,y+h-16),(x+w-46,y+h-5),(x+28,y+h-5)], fill=(90,110,130))
        d.rectangle([cx-26,y+h-34,cx+8,y+h-16], fill=(70,90,110)); d.line([cx+16,y+h-16,cx+34,y+8], fill=INK, width=3)
        d.text((x+w-34,cy),"\u2693",font=SANB(24),fill=NAVY,anchor="mm")
        for i in range(4): d.arc([x+12+i*w/4,y+h-10,x+42+i*w/4,y+h+2],180,360,fill=NAVY2,width=2)

LAND = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-78,58),(-65,50),(-60,46),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,29),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-79,9),(-83,15),(-92,15),(-97,16),(-102,20),(-105,23),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,55),(-145,60),(-158,58),(-165,60)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-65,-45),(-68,-50),(-69,-54),(-71,-54),(-74,-50),(-73,-44),(-73,-37),(-71,-30),(-70,-20),(-70,-18),(-75,-15),(-77,-12),(-80,-5),(-80,1),(-77,4)],
 [(-17,15),(-10,31),(0,36),(10,37),(11,34),(20,32),(30,31),(33,28),(35,24),(38,22),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(36,-20),(33,-26),(28,-33),(20,-35),(17,-32),(15,-27),(12,-18),(13,-12),(9,-1),(9,4),(4,6),(-2,5),(-8,5),(-13,8),(-17,12)],
 [(-9,43),(-2,44),(0,46),(-5,48),(0,49),(2,51),(5,53),(8,54),(8,57),(10,59),(5,60),(5,62),(10,64),(14,67),(18,69),(25,71),(31,70),(40,67),(48,68),(55,68),(60,69),(45,60),(40,55),(35,50),(30,46),(28,41),(23,40),(22,37),(19,40),(15,38),(16,40),(12,44),(8,44),(3,43),(3,42),(0,39),(-2,37),(-6,36),(-9,37),(-9,43)],
 [(40,67),(60,69),(80,73),(100,77),(120,73),(140,72),(160,70),(178,66),(170,60),(158,52),(142,50),(140,40),(129,33),(122,31),(120,25),(110,20),(108,12),(104,8),(100,6),(98,10),(94,17),(92,22),(88,22),(86,20),(80,13),(77,8),(72,20),(66,25),(61,25),(57,27),(52,28),(48,30),(44,29),(43,12),(40,15),(38,22),(35,28),(36,36),(30,41),(28,41),(35,46),(40,50),(45,55),(50,60)],
 [(95,5),(105,0),(115,-2),(125,-2),(135,-3),(145,-5),(150,-9),(142,-8),(132,-4),(120,-1),(108,2),(98,4)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(150,-22),(146,-19),(142,-11),(142,-15),(136,-12),(135,-15),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20),(114,-22)],
 [(-55,60),(-45,60),(-32,68),(-22,70),(-25,76),(-35,80),(-50,80),(-58,76),(-55,68)],
 [(130,31),(133,34),(137,35),(140,36),(141,40),(142,44),(140,45),(138,40),(135,35),(131,33)],
]
PINS = {1:(30,50),2:(86,30),3:(57,26),4:(116,40),5:(-74,41),6:(128,37),7:(-26,14),
        8:(-155,-2),9:(34,31),10:(74,25),11:(9,57),12:(-3,53),13:(47,23)}
def inpoly(lon, lat, poly):
    inside = False; j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]; xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def draw_map(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=WHITE, outline=LINE, width=2)
    d.rectangle([x, y, x + w, y + 22], fill=NAVY2)
    d.text((x + 10, y + 5), "WHERE IT HAPPENED \u00b7 pins 1\u201313", font=SANB(11), fill=WHITE)
    d.text((x + w - 10, y + 6), "Europe 3 \u00b7 Asia 4 \u00b7 Mideast 3 \u00b7 Global 3",
           font=SAN(10), fill=SKY, anchor="ra")
    px, py, pw, ph = x + 8, y + 26, w - 16, h - 34
    def proj(lon, lat): return (px + (lon + 180) / 360 * pw, py + (78 - lat) / 140 * ph)
    lat = 74.0
    while lat > -58:
        lon = -178.0
        while lon < 180:
            if any(inpoly(lon, lat, p) for p in LAND):
                cx, cy = proj(lon, lat)
                d.ellipse([cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5], fill=(44, 124, 180))
            lon += 2.6
        lat -= 3.1
    for n, (lon, la) in PINS.items():
        cx, cy = proj(lon, la)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE, width=2)
        d.text((cx, cy), str(n), font=SANB(9), fill=WHITE, anchor="mm")

def card(d, c, x, y, w, h, lead=False):
    n, kick, head, body, src, bd, why = c
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=WHITE, outline=LINE, width=2)
    sh = 52 if lead else 32
    scene(d, n, x + 3, y + 3, w - 6, sh)
    d.ellipse([x + 7, y + 7, x + 29, y + 29], fill=NAVY, outline=WHITE, width=2)
    d.text((x + 18, y + 18), str(n), font=SANB(12), fill=WHITE, anchor="mm")
    yy = y + sh + 8
    d.text((x + 9, yy), kick, font=SANB(9 if lead else 8), fill=RED); yy += 13
    yy = para(d, head, x + 9, yy, w - 18, SERB(16 if lead else 13), INK,
              17 if lead else 15, 2)
    yy += 2
    yy = para(d, body, x + 9, yy, w - 18, SAN(10.5 if lead else 9.5), (52, 70, 88),
              12.5 if lead else 11.5, 3 if lead else 4)
    if lead:
        d.rectangle([x + 7, y + h - 52, x + w - 7, y + h - 24], fill=(255, 243, 214))
        para(d, why, x + 11, y + h - 50, w - 22, SANB(9), (110, 72, 0), 11, 2)
    bx = badge(d, bd, x + 9, y + h - 18)
    d.text((bx + 6, y + h - 16), src, font=SAN(8.5), fill=MUT)

def main():
    img = Image.new("RGB", (W, H), SKYBG); d = ImageDraw.Draw(img)
    # navy masthead, white type (sky geometry)
    d.rectangle([0, 0, W, 102], fill=NAVY)
    d.rectangle([0, 102, W, 107], fill=RED)
    d.text((16, 8), "THE WORLD IN ONE PAGE", font=SANB(13), fill=GOLD)
    d.text((W - 16, 8), "41 STORIES \u00b7 13 CARDS + ALSO 14\u201341", font=SANB(13), fill=SKY, anchor="ra")
    d.text((W // 2, 30), "THURSDAY 3 DECEMBER 2026", font=SERB(47), fill=WHITE, anchor="ma")
    # stats strip
    d.rectangle([0, 107, W, 143], fill=WHITE)
    for i, (num, lab) in enumerate(STATS):
        cx = 14 + i * 166
        d.text((cx, 111), num, font=SERB(17), fill=NAVY)
        d.text((cx, 131), lab, font=SAN(8.5), fill=MUT)
        if i: d.line([cx - 8, 113, cx - 8, 139], fill=LINE, width=1)
    # honest timeline: only two verified clock times
    d.rectangle([0, 143, W, 163], fill=NAVY2)
    d.text((16, 148), "TIMELINE UTC   02:21 Mackay M5.3 quake   \u00b7   daytime: Kyiv / Nepal / Hormuz reports   \u00b7   20:14 Europa Clipper Earth swingby",
           font=SANB(10.5), fill=WHITE)
    # 3 leads on top
    lw = (W - 24 - 16) / 3
    for i in range(3): card(d, CARDS[i], 12 + i * (lw + 8), 170, lw, 202, lead=True)
    # 10 cards, 5 + 5
    cw = (W - 24 - 32) / 5
    for r in range(2):
        for i in range(5):
            card(d, CARDS[3 + r * 5 + i], 12 + i * (cw + 8), 380 + r * 148, cw, 142)
    # ALSO above the map, two balanced columns
    ay = 678
    d.rounded_rectangle([12, ay, W - 12, ay + 170], 8, fill=WHITE, outline=LINE, width=2)
    d.rectangle([12, ay, W - 12, ay + 21], fill=NAVY2)
    d.text((22, ay + 5), "ALSO TODAY \u00b7 14\u201341 \u00b7 every line sourced", font=SANB(11), fill=WHITE)
    d.text((W - 22, ay + 5), "28 more verified stories", font=SAN(10), fill=SKY, anchor="ra")
    for i, line in enumerate(ALSO):
        col, row = divmod(i, 14)
        xx = 22 + col * 500; yy = ay + 27 + row * 10.2
        d.text((xx, yy), str(14 + i), font=SANB(9), fill=RED)
        d.text((xx + 24, yy), line, font=SAN(9.5), fill=INK)
    d.line([512, ay + 27, 512, ay + 164], fill=LINE, width=1)
    # map band at the bottom + red DATE CHECK on the right
    draw_map(d, 12, 856, 648, 148)
    dx, dy, dw, dh = 668, 856, 344, 148
    d.rounded_rectangle([dx, dy, dx + dw, dy + dh], 8, fill=(255, 241, 241), outline=RED, width=3)
    d.rectangle([dx, dy, dx + dw, dy + 24], fill=RED)
    d.text((dx + 10, dy + 5), "DATE CHECK \u2014 NOT 3 DEC, LEFT OUT", font=SANB(11.5), fill=WHITE)
    yy = dy + 30
    for line in DATECHECK:
        yy = para(d, "X  " + line, dx + 10, yy, dw - 20, SAN(10), (120, 24, 28), 13.5, 2)
    d.text((16, 1010), "Sources on every card + line \u00b7 CLAIM labelled \u00b7 times UTC only where verified",
           font=SAN(9), fill=MUT)
    d.text((W - 16, 1010), "41 stories \u00b7 Thu 3 Dec 2026", font=SANB(9), fill=NAVY, anchor="ra")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out))

if __name__ == "__main__":
    main()
