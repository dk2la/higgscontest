"""Burn shot labels, dialogue, the white flash and the title card into the rendered frames."""
import sys, os
from PIL import Image, ImageDraw, ImageFont

src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
FONT = "/System/Library/Fonts/Helvetica.ttc"
f_sub, f_sub_s, f_lab = ImageFont.truetype(FONT, 30), ImageFont.truetype(FONT, 24), ImageFont.truetype(FONT, 20)
f_title, f_tag = ImageFont.truetype(FONT, 92), ImageFont.truetype(FONT, 30)
FPS, LAST_RENDERED, END = 24, 1296, 1392

SHOTS = [(1, "01 Opening: floor level, operator in a pool of light"), (97, "02 Caller on the evening street"),
         (169, "01 Opening (same clip continues): rise, office revealed"), (337, "03 Key press"),
         (409, "04 Phone on the asphalt"), (469, "05 Mia's life: bicycle"), (541, "06 Mia's life: rooftop"),
         (601, "07 Mia's life: voice message"), (673, "08 Mia enters the office"), (745, "09 Walk with the boss"),
         (865, "10 At the desk: texting, headset on"), (985, "11 CALL key"), (1033, "12 Briefcase vibrates"),
         (1093, "13 Unknown caller"), (1213, "14 Final close-up: the color drains"), (1297, "Title card (made in the editor)")]
s = lambda sec: round(sec * FPS) + 1
SUBS = [(s(0.3), s(4), 'OPERATOR: "...and one last question. If you could live it all again, would you change anything?"'),
        (s(4.2), s(7), 'CALLER: "I\'d call my mother more often."'),
        (s(7.3), s(10.5), 'OPERATOR: "Noted. Thank you for your feedback."'),
        (s(10.8), s(14), "[office murmur fades in]"),
        (s(14.2), s(16.2), 'OPERATOR: "Good luck in your next life."'),
        (s(16.2), s(17), 'CALLER: "My next wh..."  [click]'),
        (s(17), s(19.5), "[headlights, silence]   phone screen: Call ended"),
        (s(19.5), s(25), "[music: fast bright beat]"),
        (s(25.2), s(28), 'MIA: "I got the internship! I have no idea what they actually do!"'),
        (s(28), s(31), "[the beat is muffled, as if a door closed on it]"),
        (s(31.2), s(34), 'BOSS: "It\'s simple. We call. We ask how their life went. We write it down."'),
        (s(34), s(35), 'MIA: "And then?"'),
        (s(35), s(36), 'BOSS: "Then, the next call."'),
        (s(36.2), s(38.5), 'text on her phone: "day one. everyone here looks like a zombie"'),
        (s(41.8), s(43), "[dial tone in the headset]"),
        (s(43), s(45.5), "[music gone. only the phone vibrating]"),
        (s(46.5), s(49), "phone screen: UNKNOWN"),
        (s(49), s(50.5), "[total silence]"),
        (s(50.8), s(52.3), 'MIA: "Hello?.."'),
        (s(52.5), s(54), 'IN HER HEADSET, HER OWN VOICE: "Hello?.."')]

for n in range(1, END + 1):
    if n <= LAST_RENDERED:
        im = Image.open(f"{src}/f_{n:04d}.png").convert("RGB")
        if 409 <= n <= 424:     # headlights: fade in from white
            a = 1 - (n - 409) / 16
            im = Image.blend(im, Image.new("RGB", im.size, (255, 255, 255)), a)
    else:
        im = Image.new("RGB", (1280, 720), (0, 0, 0))
    d = ImageDraw.Draw(im)
    if n > LAST_RENDERED:
        if n >= 1297 + 10:
            d.text((640, 330), "EXIT INTERVIEW", font=f_title, fill=(245, 245, 240), anchor="mm")
        if n >= 1297 + 36:
            d.text((640, 430), "Your feedback is very important to us.", font=f_tag, fill=(170, 190, 185), anchor="mm")
    label = [t for f, t in SHOTS if f <= n][-1]
    grey = (60, 60, 60) if 409 <= n <= 418 else (205, 225, 222)
    d.text((24, 18), label, font=f_lab, fill=grey, stroke_width=2, stroke_fill=(0, 0, 0) if grey[0] > 100 else (255, 255, 255))
    d.text((1256, 18), f"{(n - 1) / FPS:04.1f} s", font=f_lab, fill=grey, anchor="ra", stroke_width=2,
           stroke_fill=(0, 0, 0) if grey[0] > 100 else (255, 255, 255))
    for a, b, t in SUBS:
        if a <= n < b:
            f = f_sub if d.textlength(t, font=f_sub) < 1220 else f_sub_s
            d.text((640, 672), t, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    im.save(f"{dst}/f_{n:04d}.png", compress_level=1)
print("done")
