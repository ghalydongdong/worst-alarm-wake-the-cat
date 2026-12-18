#!/usr/bin/env python3
"""World worst alarm clock vs sleepy orange cat. NO text/numbers. 1024 PNG via PIL."""

from PIL import Image, ImageDraw, ImageFont
import math, os
S=2
def canvas(bg):
    im=Image.new("RGB",(1024*S,1024*S),bg); return im,ImageDraw.Draw(im,"RGBA")
def save(im):
    os.makedirs("/output",exist_ok=True)
    im.resize((1024,1024),Image.LANCZOS).save("/output/entry.png",optimize=True)
def E(d,box,**k): d.ellipse([x*S for x in box],**k)
def R(d,box,**k): d.rounded_rectangle([x*S for x in box],radius=k.pop("r",20)*S,**k)
def P(d,pts,**k): d.polygon([(x*S,y*S) for x,y in pts],**k)
def L(d,pts,w=8,**k): d.line([(x*S,y*S) for x,y in pts],width=int(w*S),joint="curve",**k)
def font(sz,bold=True):
    paths=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        try: return ImageFont.truetype(p,int(sz*S))
        except Exception: pass
    return ImageFont.load_default()
def txt(d,xy,s,sz,fill,anchor="mm"):
    d.text((xy[0]*S,xy[1]*S),s,font=font(sz),fill=fill,anchor=anchor,stroke_width=int(2*S),stroke_fill=fill)

def main():
    im,d=canvas((255,224,170))
    # sunny room: window with rays, wall, floor, rug
    R(d,[0,0,1024,760],r=0,fill=(255,224,170))
    R(d,[640,60,980,430],r=24,fill=(170,225,255),outline=(90,60,40),width=10*S)
    E(d,[800,95,930,225],fill=(255,210,60),outline=(240,160,30),width=6*S)
    for a in range(0,360,30):
        x1,y1=865+82*math.cos(math.radians(a)),160+82*math.sin(math.radians(a))
        x2,y2=865+112*math.cos(math.radians(a)),160+112*math.sin(math.radians(a))
        L(d,[(x1,y1),(x2,y2)],9,fill=(240,160,30))
    L(d,[(810,60),(810,430)],10,fill=(90,60,40)); L(d,[(640,245),(980,245)],10,fill=(90,60,40))
    R(d,[0,760,1024,1024],r=0,fill=(180,120,80))
    E(d,[90,800,970,1005],fill=(90,170,180),outline=(50,110,120),width=7*S)
    E(d,[180,835,880,970],fill=(120,200,205))
    # ===== ALARM CLOCK (left): exhausted, everything tried =====
    # drooping bells
    P(d,[(150,300),(285,215),(330,320),(205,375)],fill=(255,190,40),outline=(60,40,30))
    P(d,[(470,300),(360,215),(320,320),(440,375)],fill=(255,190,40),outline=(60,40,30))
    L(d,[(310,300),(300,225)],14,fill=(60,40,30)); E(d,[272,195,328,245],fill=(220,70,60),outline=(60,40,30),width=5*S)
    # body
    E(d,[120,300,530,720],fill=(230,60,55),outline=(60,40,30),width=9*S)
    E(d,[165,345,485,675],fill=(255,248,230),outline=(60,40,30),width=6*S)
    # tick marks only, NO numerals
    for a in range(0,360,30):
        x1,y1=325+128*math.cos(math.radians(a)),510+128*math.sin(math.radians(a))
        x2,y2=325+148*math.cos(math.radians(a)),510+148*math.sin(math.radians(a))
        L(d,[(x1,y1),(x2,y2)],9,fill=(60,40,30))
    # hands drooping down like tired arms
    L(d,[(325,510),(250,600)],16,fill=(60,40,30)); L(d,[(325,510),(415,615)],12,fill=(60,40,30))
    E(d,[305,490,345,530],fill=(230,60,55),outline=(60,40,30),width=5*S)
    # face: eyes squeezed shut, mouth open shouting, sweat
    d.arc([215*S,395*S,290*S,460*S],20,160,fill=(60,40,30),width=11*S)
    d.arc([360*S,395*S,435*S,460*S],20,160,fill=(60,40,30),width=11*S)
    E(d,[285,565,365,645],fill=(120,40,40),outline=(60,40,30),width=6*S)
    E(d,[305,600,345,640],fill=(255,130,130))
    for x,y in [(150,380),(505,360),(120,520)]:
        P(d,[(x,y-34),(x+24,y+22),(x-24,y+22)],fill=(120,200,255),outline=(60,90,140))
    # arms: one with broken drumstick, one holding empty bucket + megaphone on floor
    L(d,[(150,600),(70,700)],20,fill=(60,40,30)); L(d,[(70,700),(35,640)],10,fill=(160,110,60))
    E(d,[18,612,58,652],fill=(255,248,230),outline=(60,40,30),width=4*S)
    L(d,[(500,600),(585,665)],20,fill=(60,40,30))
    P(d,[(545,660),(650,660),(630,760),(565,760)],fill=(150,170,190),outline=(60,40,30))  # empty bucket
    L(d,[(560,700),(640,700)],6,fill=(90,110,130))
    # feet, one shoe off
    L(d,[(230,705),(200,800)],18,fill=(60,40,30)); L(d,[(420,705),(460,800)],18,fill=(60,40,30))
    E(d,[140,785,255,835],fill=(60,40,30)); E(d,[520,830,630,880],fill=(60,40,30))
    # sound waves aimed at cat, fading/broken
    for r,a0,a1 in [(70,-50,50),(115,-45,45),(160,-35,20)]:
        d.arc([(545-r)*S,(520-r)*S,(545+r)*S,(520+r)*S],a0,a1,fill=(230,60,55),width=11*S)
    # ===== ORANGE CAT (right): impossibly asleep on pillow =====
    E(d,[560,760,1000,940],fill=(255,255,255),outline=(150,150,180),width=7*S)   # pillow
    E(d,[600,790,960,915],fill=(235,240,255))
    # tail curled
    d.arc([850*S,640*S,1010*S,830*S],-60,190,fill=(245,140,40),width=42*S)
    for a in (0,40,80):
        x,y=930+62*math.cos(math.radians(a)),735+78*math.sin(math.radians(a)); L(d,[(x-18,y),(x+18,y)],10,fill=(200,95,25))
    # body sprawled belly-up-ish
    E(d,[585,600,960,860],fill=(245,140,40),outline=(120,60,20),width=8*S)
    E(d,[665,665,880,845],fill=(255,225,190))                                      # belly
    for x in (640,705,855,905): L(d,[(x,625),(x+18,680)],13,fill=(200,95,25))      # stripes
    # head tilted, paw over face
    E(d,[600,470,845,705],fill=(245,140,40),outline=(120,60,20),width=8*S)
    P(d,[(625,520),(645,415),(720,485)],fill=(245,140,40),outline=(120,60,20))
    P(d,[(820,520),(800,415),(725,485)],fill=(245,140,40),outline=(120,60,20))
    P(d,[(645,500),(655,445),(695,490)],fill=(255,180,180)); P(d,[(800,500),(790,445),(750,490)],fill=(255,180,180))
    # closed happy eyes, nose, smile, whiskers
    d.arc([645*S,545*S,710*S,600*S],15,165,fill=(120,60,20),width=10*S)
    d.arc([735*S,545*S,800*S,600*S],15,165,fill=(120,60,20),width=10*S)
    P(d,[(708,600),(738,600),(723,622)],fill=(230,90,110),outline=(120,60,20))
    d.arc([688*S,605*S,723*S,645*S],0,90,fill=(120,60,20),width=7*S)
    d.arc([723*S,605*S,758*S,645*S],90,180,fill=(120,60,20),width=7*S)
    for dy in (-18,0,18):
        L(d,[(640,605+dy),(545,590+dy*2)],6,fill=(120,60,20)); L(d,[(805,605+dy),(900,590+dy*2)],6,fill=(120,60,20))
    E(d,[625,600,685,645],fill=(255,160,150,170)); E(d,[765,600,825,645],fill=(255,160,150,170))
    # paw draped over one eye + other paws up
    E(d,[640,525,775,600],fill=(245,140,40),outline=(120,60,20),width=7*S)
    for x in (675,710,745): L(d,[(x,540),(x,570)],7,fill=(200,95,25))
    E(d,[860,700,950,790],fill=(245,140,40),outline=(120,60,20),width=7*S)
    E(d,[885,725,925,765],fill=(255,180,180))
    for x,y in [(600,820),(900,845)]:
        E(d,[x-55,y-32,x+55,y+32],fill=(245,140,40),outline=(120,60,20),width=6*S)
    # sleep bubbles (no letters)
    for x,y,r in [(860,430,20),(905,380,28),(960,315,38)]:
        E(d,[x-r,y-r,x+r,y+r],outline=(120,170,220),width=7*S,fill=(200,230,255,120))
    save(im)
if __name__=="__main__": main()
